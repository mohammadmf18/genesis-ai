"""Dependency-free scaled dot-product attention for tiny inputs.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
from collections.abc import Sequence

Vector = list[float]
Matrix = list[Vector]


def _as_matrix(values: Sequence[Sequence[float]], name: str) -> Matrix:
    matrix = [[float(value) for value in row] for row in values]
    if not matrix or not matrix[0]:
        raise ValueError(f"{name} must be a non-empty matrix")
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError(f"{name} must be rectangular")
    return matrix


def softmax(values: Sequence[float]) -> Vector:
    """Compute a stable softmax, allowing negative infinity masks."""

    if not values:
        raise ValueError("softmax values must not be empty")
    maximum = max(values)
    if maximum == -math.inf:
        raise ValueError("at least one softmax value must be finite")
    exponentials = [0.0 if value == -math.inf else math.exp(value - maximum) for value in values]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def scaled_dot_product_attention(
    queries: Sequence[Sequence[float]],
    keys: Sequence[Sequence[float]],
    values: Sequence[Sequence[float]],
    *,
    causal: bool = False,
) -> tuple[Matrix, Matrix]:
    """Return attention outputs and row-normalized attention weights.

    Shapes:
      queries: [query_length, key_dimension]
      keys:    [key_length, key_dimension]
      values:  [key_length, value_dimension]
    """

    query_matrix = _as_matrix(queries, "queries")
    key_matrix = _as_matrix(keys, "keys")
    value_matrix = _as_matrix(values, "values")
    key_dimension = len(query_matrix[0])
    if len(key_matrix[0]) != key_dimension:
        raise ValueError("queries and keys must have the same feature width")
    if len(key_matrix) != len(value_matrix):
        raise ValueError("keys and values must have the same sequence length")

    scale = math.sqrt(key_dimension)
    all_weights: Matrix = []
    outputs: Matrix = []

    for query_index, query in enumerate(query_matrix):
        scores = []
        for key_index, key in enumerate(key_matrix):
            score = sum(left * right for left, right in zip(query, key, strict=True))
            if causal and key_index > query_index:
                score = -math.inf
            scores.append(score / scale)
        weights = softmax(scores)
        output = [
            sum(
                weight * value_matrix[key_index][value_index]
                for key_index, weight in enumerate(weights)
            )
            for value_index in range(len(value_matrix[0]))
        ]
        all_weights.append(weights)
        outputs.append(output)

    return outputs, all_weights
