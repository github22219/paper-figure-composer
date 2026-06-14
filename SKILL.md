---
name: paper-figure-composer
description: Use when the user wants to analyze a folder of existing manuscript panel images and automatically decide which panels belong together as Fig.1, Fig.2, etc.; infer each panel's scientific role from image content, filenames, captions, manuscript context, or notes; create a reviewable figure plan; choose multi-panel layouts and relative panel sizes; then assemble publication-style composite figures from PNG/JPG/TIFF/SVG/PDF inputs into high-resolution outputs.
---

# Paper Figure Composer

## Overview

Use this skill to turn a loose folder of existing subfigure images into manuscript figure composites. The skill combines visual triage, evidence-chain planning, and deterministic panel assembly so the output is a reviewable Fig.1/Fig.2/... package rather than a blind image grid.

## Operating Contract

- Treat the first pass as a draft scientific argument. Do not pretend image-only grouping is certain when captions, manuscript text, or filenames are missing.
- Prefer a `figure_plan.md` before final assembly. If the user explicitly asks for fully automatic output, still save the plan and mark low-confidence decisions.
- Keep original image data untouched. Work from copies or read-only source paths.
- Keep labels, scale bars, microscopy contrast, blot bands, and axis text legible. Do not crop scientific evidence unless the user requests it or the crop is only whitespace.
- For journal-ready figure creation beyond image assembly, use this skill with `nature-figure` after the grouping plan is accepted.

## Workflow

1. Inventory the folder.
   - Recursively list image files: `.png`, `.jpg`, `.jpeg`, `.tif`, `.tiff`, `.bmp`, `.webp`, `.svg`, `.pdf`.
   - Record dimensions, aspect ratio, file size, file path, filename tokens, and parent folder names.
   - If there are many files, create contact sheets for visual inspection before reading individual images.

2. Infer panel meaning.
   - Use image content, visible labels, plot titles, axis labels, legends, scale bars, filenames, folder names, captions, notes, and manuscript/abstract context.
   - Classify each image as one of: `schematic`, `workflow`, `representative-image`, `image-plate`, `quantification`, `heatmap`, `omics`, `western-blot`, `table`, `model`, `validation`, `other`.
   - Assign a scientific role: `setup`, `main-claim`, `mechanism`, `validation`, `comparison`, `robustness`, `clinical-relevance`, `supplementary-candidate`.

3. Group into manuscript figures.
   - Build figures around claims, not around file order. A figure should usually defend one main message.
   - Use `references/semantic-planning.md` for grouping heuristics and confidence flags.
   - Put uncertain panels in a `needs_user_review` section instead of forcing them into a figure.

4. Choose layout and panel sizes.
   - Pick a layout archetype: `schematic-led`, `image-plus-quant`, `balanced-grid`, `asymmetric-hero`, or `validation-strip`.
   - Use `references/layout-rules.md` for panel ordering, relative area, and figure sizing.
   - Keep paired evidence adjacent: representative image next to quantification; blot next to densitometry; workflow before result.

5. Save a plan.
   - Write `figure_plan.md` summarizing Fig.1/Fig.2 groups, panel labels, panel roles, layout rationale, and confidence.
   - Write `layout.json` using `references/layout-schema.md`.
   - If the user asked for an interactive checkpoint, stop after the plan and ask for confirmation.

6. Assemble outputs.
   - Prefer `scripts/assemble_figures.py` for deterministic raster/PDF assembly.
   - Outputs should include per-figure `.png`, `.tiff`, `.pdf`, and the saved `layout.json`.
   - If SVG/PDF input conversion is required, use available local converters such as `cairosvg`, `fitz`/PyMuPDF, Inkscape, or ImageMagick. If missing, report the exact unsupported input files and continue with supported files when possible.

## Quick Commands

Create an inventory:

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" inventory --input "path\to\images" --output "path\to\work"
```

Assemble from a reviewed layout:

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" assemble --layout "path\to\layout.json" --output "path\to\outputs"
```

## Deliverables

- `figure_inventory.csv`: source files, dimensions, type hints, and status.
- `contact_sheet_*.png`: visual overview sheets for triage when there are many images.
- `figure_plan.md`: reviewable grouping and layout rationale.
- `layout.json`: machine-readable assembly plan.
- `Fig1.png`, `Fig1.tiff`, `Fig1.pdf`, etc.: assembled figure outputs.

## References

- `references/semantic-planning.md`: how to infer figure groups from content and evidence roles.
- `references/layout-rules.md`: layout archetypes, panel sizing, and ordering rules.
- `references/layout-schema.md`: JSON schema for deterministic assembly.
