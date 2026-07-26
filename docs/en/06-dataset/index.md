# 06 — Dataset

## Learning objectives

Design an auditable data pipeline that treats rights, provenance, privacy, quality, representation, and contamination as first-class requirements.

## Required pipeline

1. Define the intended use and prohibited uses before collection.
2. Record source, owner, retrieval date, license or permission, jurisdictional constraints, and content hash.
3. Quarantine sources until a rights review permits use.
4. Extract and normalize without erasing meaningful language distinctions.
5. Detect duplicates across train, validation, test, and benchmarks.
6. Identify personal, sensitive, malicious, and low-quality content with documented review paths.
7. Sample every filtering stage; measure false positives and language-specific harm.
8. Version manifests, transformations, removals, and takedown procedures.
9. Publish a dataset card describing composition, gaps, risks, and maintenance.

## Build

Run [`build_corpus.py`](../../../examples/05_dataset/build_corpus.py). It normalizes a tiny project-authored bilingual sample, removes exact duplicates, and produces a provenance manifest. It does **not** demonstrate lawful web collection or sufficient privacy filtering.

## Gate

No data enters training without documented permission or a reviewed legal basis. “Publicly accessible” is not the same as “free to train on.”

## References

- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [Data Statements for NLP](https://aclanthology.org/Q18-1041/)
- [Data Provenance Initiative](https://www.dataprovenance.org/)

Next: [Training](../07-training/index.md) · [العربية](../../ar/06-dataset/index.md)
