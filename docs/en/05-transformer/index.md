# 05 — Transformer

## Learning objectives

Implement the data flow of a decoder-only Transformer, state every tensor shape, explain causal masking, and test attention independently before composing a block.

## Curriculum

1. Tokens, vocabulary, embeddings, and the residual stream.
2. Queries, keys, values, scaled dot-product attention, and masking.
3. Multiple heads, output projection, and shape transformations.
4. Normalization, feed-forward networks, residual connections, and initialization.
5. Positional information: learned positions, sinusoidal encodings, and rotary concepts.
6. Decoder blocks, next-token objectives, parameter counting, and compute accounting.
7. KV caching, context limits, long-context tradeoffs, and attention alternatives.

## Build

Run [`self_attention.py`](../../../examples/04_transformer/self_attention.py). The implementation is deliberately dependency-free and tiny. Verify that every causal row sums to one and that a position assigns zero probability to future positions.

Then replace the toy inputs with token embeddings and stack attention with a feed-forward transformation. Add shape assertions before optimizing.

## Production gap

The reference uses Python loops and one head. It is for semantics, not speed. Production systems require fused accelerator kernels, mixed precision, parallelism, memory planning, checkpoint compatibility, and extensive profiling.

## References

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [RoFormer: Rotary Position Embedding](https://arxiv.org/abs/2104.09864)
- [FlashAttention](https://arxiv.org/abs/2205.14135)

Next: [Dataset](../06-dataset/index.md) · [العربية](../../ar/05-transformer/index.md)
