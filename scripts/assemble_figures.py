#!/usr/bin/env python3
"""Inventory and assemble manuscript figure panels from a JSON layout."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import Any

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError as exc:
    raise SystemExit("Missing dependency: Pillow. Install with: python -m pip install pillow") from exc


RASTER_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}
OTHER_EXTS = {".svg", ".pdf"}
ALL_EXTS = RASTER_EXTS | OTHER_EXTS


def mm_to_px(mm: float, dpi: int) -> int:
    return max(1, int(round(mm / 25.4 * dpi)))


def image_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in ALL_EXTS)


def read_raster(path: Path) -> Image.Image:
    if path.suffix.lower() not in RASTER_EXTS:
        raise ValueError(f"Unsupported direct image input: {path.name}. Convert SVG/PDF before assembly.")
    im = Image.open(path)
    return ImageOps.exif_transpose(im).convert("RGBA")


def inspect_image(path: Path) -> dict[str, Any]:
    row: dict[str, Any] = {
        "path": str(path),
        "filename": path.name,
        "extension": path.suffix.lower(),
        "width_px": "",
        "height_px": "",
        "aspect_ratio": "",
        "status": "ok",
        "note": "",
    }
    if path.suffix.lower() in RASTER_EXTS:
        try:
            with Image.open(path) as im:
                row["width_px"] = im.width
                row["height_px"] = im.height
                row["aspect_ratio"] = round(im.width / im.height, 4) if im.height else ""
        except Exception as exc:  # pragma: no cover - defensive inventory
            row["status"] = "error"
            row["note"] = str(exc)
    else:
        row["status"] = "needs_conversion"
        row["note"] = "SVG/PDF should be converted before deterministic raster assembly."
    return row


def make_contact_sheets(rows: list[dict[str, Any]], out_dir: Path, thumbs_per_sheet: int = 24) -> None:
    rasters = [Path(r["path"]) for r in rows if r["status"] == "ok" and Path(r["path"]).suffix.lower() in RASTER_EXTS]
    if not rasters:
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    thumb_w, thumb_h = 320, 240
    label_h = 44
    cols = 4
    rows_per_sheet = math.ceil(thumbs_per_sheet / cols)
    font = ImageFont.load_default()
    for sheet_idx in range(math.ceil(len(rasters) / thumbs_per_sheet)):
        subset = rasters[sheet_idx * thumbs_per_sheet : (sheet_idx + 1) * thumbs_per_sheet]
        sheet = Image.new("RGB", (cols * thumb_w, rows_per_sheet * (thumb_h + label_h)), "white")
        draw = ImageDraw.Draw(sheet)
        for i, path in enumerate(subset):
            x = (i % cols) * thumb_w
            y = (i // cols) * (thumb_h + label_h)
            try:
                im = read_raster(path)
                im.thumbnail((thumb_w - 16, thumb_h - 16), Image.Resampling.LANCZOS)
                px = x + (thumb_w - im.width) // 2
                py = y + 8 + (thumb_h - 16 - im.height) // 2
                sheet.paste(im.convert("RGB"), (px, py))
            except Exception as exc:
                draw.text((x + 8, y + 8), f"Error: {exc}", fill="red", font=font)
            draw.text((x + 8, y + thumb_h + 4), path.name[:48], fill="black", font=font)
        sheet.save(out_dir / f"contact_sheet_{sheet_idx + 1:02d}.png")


def inventory(args: argparse.Namespace) -> None:
    in_dir = Path(args.input).expanduser().resolve()
    out_dir = Path(args.output).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = [inspect_image(p) for p in image_files(in_dir)]
    csv_path = out_dir / "figure_inventory.csv"
    fields = ["path", "filename", "extension", "width_px", "height_px", "aspect_ratio", "status", "note"]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    make_contact_sheets(rows, out_dir)
    print(f"Wrote {csv_path}")
    print(f"Found {len(rows)} image-like files")


def resolve_source(source: str, base: Path) -> Path:
    p = Path(source)
    return p if p.is_absolute() else (base / p).resolve()


def fit_image(im: Image.Image, box_w: int, box_h: int, mode: str, bg: str) -> Image.Image:
    if mode == "cover":
        return ImageOps.fit(im, (box_w, box_h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    canvas = Image.new("RGBA", (box_w, box_h), bg)
    copy = im.copy()
    copy.thumbnail((box_w, box_h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(copy, ((box_w - copy.width) // 2, (box_h - copy.height) // 2))
    return canvas


def draw_label(draw: ImageDraw.ImageDraw, label: str, x: int, y: int, font: ImageFont.ImageFont) -> None:
    pad = 6
    draw.text((x + pad, y + pad), label, fill="black", font=font)


def auto_grid_boxes(n: int, columns: int | None) -> list[tuple[float, float, float, float]]:
    cols = columns or math.ceil(math.sqrt(n))
    rows = math.ceil(n / cols)
    boxes = []
    for i in range(n):
        col = i % cols
        row = i // cols
        boxes.append((col / cols, row / rows, 1 / cols, 1 / rows))
    return boxes


def assemble(args: argparse.Namespace) -> None:
    layout_path = Path(args.layout).expanduser().resolve()
    out_dir = Path(args.output).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    spec = json.loads(layout_path.read_text(encoding="utf-8"))
    canvas_spec = spec.get("canvas", {})
    dpi = int(canvas_spec.get("dpi", 600))
    width_mm = float(canvas_spec.get("width_mm", 183))
    height_mm_default = float(canvas_spec.get("height_mm", 120))
    margin = mm_to_px(float(canvas_spec.get("margin_mm", 4)), dpi)
    gutter = mm_to_px(float(canvas_spec.get("gutter_mm", 3)), dpi)
    bg = canvas_spec.get("background", "white")
    label_font = ImageFont.load_default()
    base = layout_path.parent

    for fig in spec.get("figures", []):
        fig_id = fig.get("id", "Figure")
        panels = fig.get("panels", [])
        height_mm = float(fig.get("height_mm", canvas_spec.get("height_mm", height_mm_default)))
        width_px = mm_to_px(width_mm, dpi)
        height_px = mm_to_px(height_mm, dpi)
        canvas = Image.new("RGBA", (width_px, height_px), bg)
        draw = ImageDraw.Draw(canvas)
        inner_x, inner_y = margin, margin
        inner_w = width_px - 2 * margin
        inner_h = height_px - 2 * margin

        if not all(k in p for p in panels for k in ("x", "y", "w", "h")):
            boxes = auto_grid_boxes(len(panels), fig.get("columns"))
            for panel, (x, y, w, h) in zip(panels, boxes):
                panel.update({"x": x, "y": y, "w": w, "h": h})

        for panel in panels:
            src = resolve_source(panel["source"], base)
            im = read_raster(src)
            px = inner_x + int(float(panel["x"]) * inner_w)
            py = inner_y + int(float(panel["y"]) * inner_h)
            pw = int(float(panel["w"]) * inner_w) - gutter
            ph = int(float(panel["h"]) * inner_h) - gutter
            pw, ph = max(1, pw), max(1, ph)
            fitted = fit_image(im, pw, ph, panel.get("fit", "contain"), panel.get("background", bg))
            canvas.alpha_composite(fitted, (px, py))
            if panel.get("label"):
                draw_label(draw, str(panel["label"]), px, py, label_font)

        rgb = canvas.convert("RGB")
        stem = out_dir / fig_id
        rgb.save(stem.with_suffix(".png"), dpi=(dpi, dpi))
        rgb.save(stem.with_suffix(".tiff"), dpi=(dpi, dpi))
        rgb.save(stem.with_suffix(".pdf"), resolution=dpi)
        print(f"Wrote {stem}.png/.tiff/.pdf")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    inv = sub.add_parser("inventory", help="Create an image inventory and contact sheets")
    inv.add_argument("--input", required=True)
    inv.add_argument("--output", required=True)
    inv.set_defaults(func=inventory)
    asm = sub.add_parser("assemble", help="Assemble figures from layout JSON")
    asm.add_argument("--layout", required=True)
    asm.add_argument("--output", required=True)
    asm.set_defaults(func=assemble)
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
