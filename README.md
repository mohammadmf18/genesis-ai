# Genesis AI

**The open, bilingual guide to building foundation AI from first principles.**<br>
**الدليل المفتوح ثنائي اللغة لبناء الذكاء الاصطناعي التأسيسي من المبادئ الأولى.**

[English documentation](docs/en/index.md) · [التوثيق العربي](docs/ar/index.md) · [Roadmap / خارطة الطريق](ROADMAP.md)

Genesis AI is an educational, reproducible path from mathematics and programming to tokenization, neural networks, Transformers, data engineering, training, alignment, inference, and deployment. It teaches how systems work by building small, inspectable versions before scaling them.

Genesis AI مسار تعليمي قابل لإعادة التنفيذ يبدأ من الرياضيات والبرمجة، ثم ينتقل إلى الترميز والشبكات العصبية والمحولات وهندسة البيانات والتدريب والمواءمة والاستدلال والنشر. يشرح النظام عبر بناء نسخ صغيرة وواضحة قبل الانتقال إلى التوسع.

> [!IMPORTANT]
> The repository starts from first principles, but “from scratch” does not mean rebuilding compilers, operating systems, or every production kernel. The learning path first uses the Python standard library, then introduces optimized tools only when they clarify or enable scale.
>
> يبدأ المستودع من المبادئ الأولى، لكن «من الصفر» لا يعني إعادة بناء المترجمات وأنظمة التشغيل وكل نواة إنتاجية. يبدأ المسار بمكتبة بايثون القياسية ثم يقدم الأدوات المحسنة عندما تصبح ضرورية للفهم أو التوسع.

## What is included / ماذا يتضمن؟

- Paired English and Arabic learning tracks with matching section IDs.
- A dependency-free educational Python package.
- Runnable examples for automatic differentiation, a neural network, byte tokenization, self-attention, corpus preparation, and bigram training.
- Tests and continuous integration.
- A research-first documentation policy and a staged public roadmap.
- Separate licenses: MIT for code and CC BY 4.0 for educational content.

## Quick start / البدء السريع

Requires Python 3.11 or newer. No API keys, GPUs, or external datasets are required.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python examples/02_neural_network/xor_autodiff.py
python examples/04_transformer/self_attention.py
python examples/06_training/train_bigram.py
```

يتطلب Python 3.11 أو أحدث، ولا يحتاج إلى مفاتيح API أو بطاقات GPU أو مجموعات بيانات خارجية.

## Learning path / مسار التعلم

| ID | English | العربية | First outcome |
|---|---|---|---|
| 01 | [Foundations](docs/en/01-foundations/index.md) | [الأساسيات](docs/ar/01-foundations/index.md) | Reproducible development environment |
| 02 | [Mathematics](docs/en/02-mathematics/index.md) | [الرياضيات](docs/ar/02-mathematics/index.md) | Gradients and probability intuition |
| 03 | [Programming](docs/en/03-programming/index.md) | [البرمجة](docs/ar/03-programming/index.md) | Tested numerical components |
| 04 | [Neural Networks](docs/en/04-neural-networks/index.md) | [الشبكات العصبية](docs/ar/04-neural-networks/index.md) | Train a tiny network |
| 05 | [Transformer](docs/en/05-transformer/index.md) | [المحوّل](docs/ar/05-transformer/index.md) | Implement causal self-attention |
| 06 | [Dataset](docs/en/06-dataset/index.md) | [البيانات](docs/ar/06-dataset/index.md) | Auditable corpus pipeline |
| 07 | [Training](docs/en/07-training/index.md) | [التدريب](docs/ar/07-training/index.md) | Reproducible training run |
| 08 | [Alignment](docs/en/08-alignment/index.md) | [المواءمة](docs/ar/08-alignment/index.md) | Evaluation-driven post-training plan |
| 09 | [Inference](docs/en/09-inference/index.md) | [الاستدلال](docs/ar/09-inference/index.md) | Measured generation loop |
| 10 | [Deployment](docs/en/10-deployment/index.md) | [النشر](docs/ar/10-deployment/index.md) | Safe service boundary |
| 11 | [Research](docs/en/11-research/index.md) | [البحث](docs/ar/11-research/index.md) | Reproducible experiment report |

## Project boundaries / حدود المشروع

Version 0.1.0 is a trustworthy scaffold, not a claim that a frontier model can be trained cheaply or by one person. Large-scale pre-training requires legally usable data, substantial compute, specialist teams, safety work, and ongoing operations. The project will label estimates, experiments, and established results separately.

الإصدار 0.1.0 هو أساس موثوق للمشروع، وليس ادعاءً بأن تدريب نموذج متقدم رخيص أو ممكن لشخص واحد. التدريب واسع النطاق يحتاج إلى بيانات قابلة للاستخدام قانونيًا، وقدرات حوسبة كبيرة، وفريق متخصص، وعمل أمان وتشغيل مستمر. يميز المشروع بوضوح بين التقديرات والتجارب والنتائج المثبتة.

## Contributing and community / المساهمة والمجتمع

Start with [CONTRIBUTING.md](CONTRIBUTING.md), follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and report vulnerabilities through [SECURITY.md](SECURITY.md). Good first contributions include correcting a derivation, adding a test, improving Arabic terminology, or pairing an untranslated lesson.

## Licensing / الترخيص

- **Code** — `src/`, `examples/`, `tests/`, and executable configuration: [MIT](LICENSES/MIT.txt).
- **Content** — prose, lessons, diagrams, and documentation: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- **Embedded code in content** — MIT unless a nearby notice says otherwise.
- Third-party material must keep its own attribution and license.

See [LICENSE.md](LICENSE.md) for the exact boundary. No trademark rights are granted by either license.

Copyright © 2026 Genesis AI contributors.
