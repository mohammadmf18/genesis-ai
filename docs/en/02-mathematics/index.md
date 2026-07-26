# 02 — Mathematics

## Learning objectives

Represent model computations with vectors, matrices, probability distributions, derivatives, and information measures; check shapes and assumptions; and connect each expression to executable code.

## Curriculum

1. Scalars, vectors, matrices, tensors, bases, norms, and projections.
2. Matrix multiplication, linear maps, eigen concepts, and singular values.
3. Functions, limits, derivatives, partial derivatives, and the chain rule.
4. Probability, conditional probability, expectation, variance, and sampling.
5. Likelihood, cross-entropy, entropy, and Kullback–Leibler divergence.
6. Optimization, gradients, learning rates, curvature, and constrained tradeoffs.
7. Numerical stability: overflow, underflow, finite precision, and log-sum-exp.

## Build

Use the scalar graph in [`autodiff.py`](../../../src/genesis_ai/autodiff.py) to derive a small expression by hand. Run `backward()`, compare each gradient, and perturb inputs with finite differences.

## Completion evidence

- Every tensor operation has stated shapes.
- A chain-rule derivative matches a numerical check within a declared tolerance.
- Cross-entropy is explained as an objective with assumptions, not as a synonym for intelligence.
- Numerical stability choices are justified.

## Reference

- [Mathematics for Machine Learning](https://mml-book.github.io/)
- [The Matrix Calculus You Need For Deep Learning](https://arxiv.org/abs/1802.01528)
- [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/itila/)

Next: [Programming](../03-programming/index.md) · [العربية](../../ar/02-mathematics/index.md)
