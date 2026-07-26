#!/usr/bin/env python3
"""Run one-head causal self-attention over three tiny vectors.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from genesis_ai.attention import scaled_dot_product_attention


def main() -> None:
    # In a full Transformer these would be projected token embeddings.
    inputs = [
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0],
    ]
    outputs, weights = scaled_dot_product_attention(
        inputs,
        inputs,
        inputs,
        causal=True,
    )

    print("Causal attention weights")
    for row_index, row in enumerate(weights):
        print(f"position={row_index} weights={[round(value, 4) for value in row]}")
        assert abs(sum(row) - 1.0) < 1e-9
        assert all(value == 0.0 for value in row[row_index + 1 :])

    print("Attention outputs")
    for row_index, row in enumerate(outputs):
        print(f"position={row_index} output={[round(value, 4) for value in row]}")


if __name__ == "__main__":
    main()
