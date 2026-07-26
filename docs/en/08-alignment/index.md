# 08 — Alignment

## Learning objectives

Treat post-training as measurable behavior shaping under uncertainty, not as a proof that a model is safe, truthful, or value-aligned.

## Curriculum

1. Behavior specifications, instruction data, supervised fine-tuning, and data quality.
2. Preference collection, annotator instructions, disagreement, and representation.
3. Reward models, reinforcement learning from human feedback, and direct preference optimization.
4. Evaluation design: helpfulness, task success, calibration, robustness, refusals, and over-refusals.
5. Red teaming, threat modeling, abuse cases, and system-level mitigations.
6. Distribution shift, reward hacking, sycophancy, bias, and deceptive evaluation artifacts.
7. Model cards, system cards, deployment gates, monitoring, and incident learning.

## Required separation

Model behavior, model capability, and system safety are different claims. A refusal policy is not a security boundary; a preference score is not a universal value function; a benchmark is not a deployment decision.

## First project

Write a behavior specification for a tiny assistant, create an allowed-data evaluation set before training, and document ambiguous cases. Compare two prompt or post-training policies with blind review. Report disagreements and negative results.

## References

- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)
- [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

Next: [Inference](../09-inference/index.md) · [العربية](../../ar/08-alignment/index.md)
