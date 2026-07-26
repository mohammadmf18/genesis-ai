# Contributing to Genesis AI / المساهمة في Genesis AI

Thank you for helping make first-principles AI education accurate and accessible. Contributions may be in English, Arabic, or both. Maintainers will prioritize paired lessons and can label a useful single-language contribution as needing translation.

شكرًا لمساهمتك في جعل تعليم الذكاء الاصطناعي من المبادئ الأولى دقيقًا ومتاحًا. يمكن أن تكون المساهمة بالعربية أو الإنجليزية أو كلتيهما. تُعطى الأولوية للدروس المتطابقة، ويمكن وسم المساهمة أحادية اللغة بأنها تحتاج إلى ترجمة.

## Before you begin / قبل البدء

1. Read the [Code of Conduct](CODE_OF_CONDUCT.md) and [license map](LICENSE.md).
2. Search existing issues and pull requests.
3. For a large curriculum or architecture change, open a proposal issue before implementation.
4. Never submit secrets, personal data, restricted datasets, model weights without documented rights, or material copied without permission.

## Contribution types / أنواع المساهمات

- Correct a factual, mathematical, translation, or accessibility issue.
- Add a focused lesson with learning objectives and primary references.
- Add a runnable example or a test that explains one concept.
- Improve Arabic terminology while preserving the shared section ID.
- Add an experiment report that includes configuration, seed, hardware, data provenance, metrics, and limitations.

## Local workflow / العمل محليًا

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
make examples
```

Keep examples dependency-free during the 0.1 series unless an accepted proposal explains why a dependency is educationally necessary.

## Documentation contract / عقد التوثيق

Each paired lesson uses the same numeric path and should preserve:

- equivalent learning objectives, prerequisites, safety notes, and factual claims;
- code identifiers in English, with Arabic explanations where helpful;
- primary sources for research claims and official documentation for tools;
- explicit labels for **established result**, **project decision**, **estimate**, and **open question**;
- meaningful alt text and readable tables.

Arabic is a first-class source, not a secondary summary. A translation may adapt sentence structure and terminology while preserving meaning.

العربية مصدر أساسي وليست ملخصًا ثانويًا. يجوز للترجمة تكييف الأسلوب والمصطلحات مع الحفاظ على المعنى والأهداف والمراجع والتحذيرات.

See [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) and [docs/TERMINOLOGY.md](docs/TERMINOLOGY.md).

## Code contract / عقد الكود

- Target Python 3.11+ and use type hints for public functions.
- Prefer small, inspectable implementations over clever abstractions.
- Use deterministic seeds in examples.
- Validate arguments and fail with helpful errors.
- Add tests for success, edge, and failure cases.
- Mark educational simplifications that would be unsafe or inefficient in production.
- Add `SPDX-License-Identifier: MIT` to new source files.

## Pull request checklist / قائمة طلب الدمج

- The change has one clear purpose.
- Tests and relevant examples pass.
- New factual claims cite primary sources.
- English and Arabic pages are paired, or the missing translation is called out.
- Dataset licenses and provenance are documented.
- No generated output is presented as independently verified research.
- The correct MIT/CC BY 4.0 boundary is preserved.

## Licensing contributions / ترخيص المساهمات

By submitting a contribution, you agree that:

- code is licensed under MIT;
- prose, lessons, and original diagrams are licensed under CC BY 4.0;
- embedded documentation snippets are MIT unless marked otherwise;
- you have the right to submit the material and have disclosed third-party content.

بإرسال مساهمتك توافق على ترخيص الكود تحت MIT، والمحتوى والرسوم الأصلية تحت CC BY 4.0، وتؤكد امتلاكك الحق في تقديمها والإفصاح عن أي مواد لطرف ثالث.
