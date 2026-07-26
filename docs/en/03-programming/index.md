# 03 — Programming

## Learning objectives

Translate mathematical specifications into readable, tested software; reason about complexity and memory; and measure before optimizing.

## Curriculum

1. Python data models, functions, modules, typing, exceptions, and context managers.
2. Tests: examples, boundary cases, invariants, gradient checks, and deterministic fixtures.
3. Data structures and asymptotic time/space reasoning.
4. Arrays, strides, shapes, broadcasting, layouts, and copies versus views.
5. Profiling CPU time, wall time, allocation, throughput, and peak memory.
6. Interfaces between Python, compiled kernels, accelerators, and distributed runtimes.
7. Configuration, logging, checkpoints, serialization, and backward compatibility.

## Project decision

The 0.1 executable core uses only the Python standard library. This keeps the first algorithms inspectable and makes tests runnable offline. Later tracks may introduce NumPy, PyTorch, JAX, C++, Rust, and CUDA as explicit engineering layers—not unexplained magic.

## Build

Read one module in `src/genesis_ai`, write its contract in plain language, then add an edge-case test. Measure first; do not optimize an unmeasured path.

## Completion evidence

- Tests fail for an intentional bug and pass after the fix.
- Errors identify invalid inputs clearly.
- Complexity and production limitations are documented.

## References

- [Python language reference](https://docs.python.org/3/reference/)
- [Python `unittest`](https://docs.python.org/3/library/unittest.html)

Next: [Neural Networks](../04-neural-networks/index.md) · [العربية](../../ar/03-programming/index.md)
