# 11 — Research

## Learning objectives

Form a falsifiable question, design a controlled experiment, preserve enough evidence for independent reproduction, and report negative or ambiguous results.

## Workflow

1. Read primary work and map claims, assumptions, datasets, compute, and limitations.
2. State one question and a falsifiable hypothesis.
3. Predefine baselines, metrics, seeds, budget, exclusions, and stop conditions.
4. Change one major factor at a time or use an explicit factorial design.
5. Record code, configuration, environment, data provenance, raw metrics, and failed runs.
6. Analyze uncertainty and practical significance, not only the best score.
7. Separate observation, interpretation, speculation, and project decision.
8. Release an experiment report and the smallest lawful reproduction package.

## Build

Copy [`experiment-template.md`](../../research/experiment-template.md) for each experiment. Reproduce one tiny result from an earlier track—such as the effect of learning rate on XOR convergence—using at least three declared seeds. Report the full distribution and a failed configuration.

## Research integrity

Do not remove inconvenient runs, tune on a hidden test set, use a benchmark without checking contamination, or describe generated citations as verified. Disclose conflicts, automation, and material limitations.

## References

- [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)
- [The ML Reproducibility Checklist](https://www.cs.mcgill.ca/~jpineau/ReproducibilityChecklist.pdf)
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

Back to [English index](../index.md) · [العربية](../../ar/11-research/index.md)
