# Paper Figure Composer

`paper-figure-composer` is a Codex skill for turning a folder of existing manuscript panel images into planned, publication-style composite figures such as Fig.1, Fig.2, and later figures.

It is designed for workflows where panels already exist but the figure story is still messy: microscopy images, plots, schematics, blots, heatmaps, workflows, validation panels, and other paper subfigures.

## What It Does

- Inventories image folders and records dimensions, formats, and conversion needs.
- Creates contact sheets for visual triage.
- Guides semantic grouping of panels into manuscript figures based on visual content, filenames, captions, notes, and manuscript context.
- Produces a reviewable `figure_plan.md`.
- Uses a `layout.json` plan to assemble composite figures.
- Exports assembled figures as `.png`, `.tiff`, and `.pdf`.

## Install

Copy this folder into your Codex skills directory:

```powershell
Copy-Item -Recurse . "$env:USERPROFILE\.codex\skills\paper-figure-composer"
```

Then invoke it in Codex:

```text
Use $paper-figure-composer to analyze this folder of panel images and assemble Fig.1, Fig.2, and later manuscript figures.
```

## Script Usage

Create an inventory and contact sheets:

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" inventory --input "path\to\images" --output "path\to\work"
```

Assemble figures from a reviewed layout:

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" assemble --layout "path\to\layout.json" --output "path\to\outputs"
```

## Notes

The skill treats automatic grouping as a draft scientific interpretation. For image-only input, it should save low-confidence decisions for review instead of silently forcing every panel into a figure.

## License

MIT
