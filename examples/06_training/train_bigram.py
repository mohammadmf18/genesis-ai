#!/usr/bin/env python3
"""Fit and sample a tiny character bigram language model.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import json

from genesis_ai.bigram import BigramLanguageModel

CORPUS = """build small models and measure them
repeat the experiment and record failures
ابن نماذج صغيرة وقس نتائجها
كرر التجربة وسجل الإخفاقات
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=80)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--temperature", type=float, default=0.8)
    args = parser.parse_args()

    model = BigramLanguageModel(smoothing=0.25).fit(CORPUS)
    generated = model.generate(
        "build ",
        length=args.length,
        seed=args.seed,
        temperature=args.temperature,
    )
    summary = {
        "model_type": model.to_dict()["model_type"],
        "vocabulary_size": len(model.vocabulary),
        "training_characters": len(CORPUS),
        "training_nll": round(model.average_negative_log_likelihood(CORPUS), 6),
        "seed": args.seed,
        "temperature": args.temperature,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    print(generated)


if __name__ == "__main__":
    main()
