# 09 — Inference

## Learning objectives

Turn model logits into controlled generation, measure latency and throughput, manage memory, and define an observable runtime contract.

## Curriculum

1. Logits, temperature, greedy decoding, top-k, top-p, seeds, and stopping.
2. Prefill versus decode, KV caching, batching, and padding.
3. Time to first token, inter-token latency, throughput, utilization, and tail latency.
4. Precision, quantization error, memory bandwidth, and quality regression.
5. Continuous batching, scheduling, admission control, cancellation, and fairness.
6. Checkpoint loading, tokenizer compatibility, versioned generation settings, and reproducibility.
7. Output limits, structured decoding, tool-call validation, and failure behavior.

## Build

Use the bigram model's deterministic `generate()` method to compare greedy decoding and sampled decoding. Record the seed and parameters. Then profile generation length and describe why this toy model does not need a KV cache.

## Runtime contract

An inference service must return a version identifier, enforce input/output bounds, expose useful errors, support cancellation, and emit privacy-aware operational metrics. Never log prompts by default without an explicit retention and consent policy.

## References

- [FlashAttention](https://arxiv.org/abs/2205.14135)
- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)

Next: [Deployment](../10-deployment/index.md) · [العربية](../../ar/09-inference/index.md)
