# Layout Schema

`scripts/assemble_figures.py` accepts a JSON layout file.

## Minimal Grid Layout

```json
{
  "canvas": {
    "width_mm": 183,
    "dpi": 600,
    "background": "white",
    "gutter_mm": 3,
    "margin_mm": 4
  },
  "figures": [
    {
      "id": "Fig1",
      "title": "Main study design and primary phenotype",
      "layout": "auto-grid",
      "columns": 2,
      "panels": [
        {"label": "A", "source": "C:/path/workflow.png", "fit": "contain"},
        {"label": "B", "source": "C:/path/result.png", "fit": "contain"}
      ]
    }
  ]
}
```

## Explicit Layout

Coordinates are normalized within the inner canvas after margins.

```json
{
  "canvas": {"width_mm": 183, "height_mm": 120, "dpi": 600},
  "figures": [
    {
      "id": "Fig2",
      "panels": [
        {"label": "A", "source": "C:/path/hero.png", "x": 0, "y": 0, "w": 0.58, "h": 0.62},
        {"label": "B", "source": "C:/path/quant1.png", "x": 0.62, "y": 0, "w": 0.38, "h": 0.29},
        {"label": "C", "source": "C:/path/quant2.png", "x": 0.62, "y": 0.33, "w": 0.38, "h": 0.29}
      ]
    }
  ]
}
```

## Panel Fields

- `label`: panel letter.
- `source`: absolute or layout-file-relative image path.
- `x`, `y`, `w`, `h`: optional normalized explicit placement.
- `fit`: `contain` preserves the full image; `cover` fills the box and crops from center.
- `background`: optional panel background, default from canvas.

Use explicit layouts for asymmetric, schematic-led, or image-plus-quant figures. Use auto-grid only for early drafts or balanced validation panels.
