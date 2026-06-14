# Paper Figure Composer

English | [中文](#中文)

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

---

# 中文

[English](#paper-figure-composer) | 中文

`paper-figure-composer` 是一个 Codex skill，用于把一个文件夹中的论文子图图片自动整理成 Fig.1、Fig.2 等投稿风格的组图。

它适合这样的场景：你已经有显微图、统计图、机制示意图、Western blot、热图、实验流程图、验证实验图等子图，但还没有决定哪些图应该组成同一张 Figure、每个 panel 如何排序、占多大面积。

## 主要功能

- 扫描图片文件夹，记录图片尺寸、格式和需要转换的文件。
- 生成 contact sheet，方便快速总览所有子图。
- 根据图片内容、文件名、图注、实验备注和论文上下文，辅助判断每张子图在论文证据链中的角色。
- 生成可审阅的 `figure_plan.md`，先规划 Fig.1、Fig.2 等组图逻辑。
- 使用 `layout.json` 控制版式，并自动合成最终组图。
- 输出 `.png`、`.tiff` 和 `.pdf` 格式。

## 安装

把这个文件夹复制到 Codex skills 目录：

```powershell
Copy-Item -Recurse . "$env:USERPROFILE\.codex\skills\paper-figure-composer"
```

然后在 Codex 中调用：

```text
Use $paper-figure-composer to analyze this folder of panel images and assemble Fig.1, Fig.2, and later manuscript figures.
```

也可以中文调用：

```text
用 $paper-figure-composer 读取这个文件夹里的所有论文子图，自动规划并拼成 Fig.1、Fig.2 等组图。
```

## 脚本用法

生成图片清单和 contact sheet：

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" inventory --input "path\to\images" --output "path\to\work"
```

根据确认后的 layout 组图：

```powershell
python "$env:USERPROFILE\.codex\skills\paper-figure-composer\scripts\assemble_figures.py" assemble --layout "path\to\layout.json" --output "path\to\outputs"
```

## 说明

这个 skill 会把自动分组视为“论文叙事草案”，而不是绝对正确的结论。对于只有图片、缺少图注或论文上下文的输入，它会把低置信度判断标出来，方便你审阅和调整。

## 许可证

MIT
