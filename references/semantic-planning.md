# Semantic Planning

Use these rules when turning a folder of images into Fig.1, Fig.2, and later manuscript figures.

## Evidence Roles

- `setup`: study design, cohort map, experimental workflow, intervention schedule.
- `main-claim`: the most important result that establishes the paper's central claim.
- `mechanism`: pathway, molecular mechanism, causal intervention, rescue experiment.
- `validation`: independent assay, repeat cohort, external dataset, orthogonal method.
- `comparison`: benchmark, group comparison, dose response, ablation, method comparison.
- `robustness`: sensitivity analysis, replicate, control, subgroup.
- `clinical-relevance`: patient cohort, survival, ROC, pathology, clinical association.
- `supplementary-candidate`: useful but not needed for the main figure argument.

## Grouping Heuristics

- Fig.1 usually introduces the system and delivers the first decisive result: schematic/workflow plus the primary phenotype or overview.
- A figure should usually answer one question. Split panels when the answer changes from "what happens" to "why it happens" or from "discovery" to "validation".
- Keep representative images with their quantification in the same figure unless the figure would become overloaded.
- Keep blots/gels with loading controls and densitometry together.
- Put methods-only diagrams before data panels only when they are necessary to understand the result.
- Avoid grouping panels only because filenames are adjacent. Use filenames as hints, not evidence.
- If two panels require different biological contexts, disease models, modalities, or experiments, separate them unless the claim explicitly compares them.

## Confidence

Assign confidence per panel and per figure:

- `high`: image content, filename, and captions/notes agree.
- `medium`: two sources agree, or content strongly suggests a role.
- `low`: image-only inference, ambiguous labels, missing captions, or multiple plausible groups.

Low-confidence assignments must be listed in `figure_plan.md` under `needs_user_review`.

## Draft Figure Plan Format

```markdown
# Figure Plan

## Fig.1 - One-sentence claim
Archetype: schematic-led
Confidence: medium

| Panel | Source | Type | Role | Rationale | Confidence |
|---|---|---|---|---|---|
| A | path/to/file.png | schematic | setup | Explains study design before main result. | high |

Layout: A spans the top row; B-D form an evidence row.

## Needs User Review
- path/to/ambiguous.png: could be mechanism or validation.
```
