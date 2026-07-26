# Genesis AI Roadmap / خارطة طريق Genesis AI

The roadmap favors verifiable learning outcomes over page counts. Dates are intentionally not promised until maintainers and compute budgets exist.

تفضل الخارطة مخرجات تعلم قابلة للتحقق على عدد الصفحات. لا توجد وعود زمنية قبل توفر المشرفين وميزانيات الحوسبة.

## Principles / المبادئ

- Bilingual parity is measured by concepts, not literal sentence matching.
- Every implementation begins small, tested, and reproducible.
- Scaling is introduced only after correctness and measurement.
- Data rights, safety, and environmental cost are architecture inputs.
- Research claims link to primary sources and distinguish evidence from opinion.

## v0.1 — Foundation scaffold / الهيكل التأسيسي

Status: **included in the initial release**

- Governance and dual licensing.
- Paired English/Arabic architecture for eleven tracks.
- Standard-library educational components and tests.
- First examples: autodiff, XOR network, byte tokenizer, self-attention, corpus preparation, and bigram model.
- CI and an initial research reproducibility template.

Exit criterion: a new contributor can install the package, run every example, understand the license boundary, and find both language tracks.

## v0.2 — Mathematical and ML core / جوهر الرياضيات وتعلم الآلة

- Vector, matrix, probability, information theory, and optimization labs.
- Tensor shapes and broadcasting with property-based test concepts.
- Linear regression, classification, losses, regularization, and optimizers.
- Numerical gradient checks and experiment logging.

Exit criterion: learners implement and verify a small multilayer network without a deep-learning framework.

## v0.3 — Language and Transformer core / اللغة والمحوّل

- Unicode, bytes, BPE/unigram tokenization, and tokenizer evaluation.
- Embeddings, normalization, positional methods, causal attention, MLP blocks, and residual streams.
- A decoder-only Transformer with forward/backward tests.
- Model configuration and checkpoint format.

Exit criterion: a tiny Transformer over a licensed sample corpus can overfit a small batch and generate text deterministically.

## v0.4 — Data and pre-training / البيانات والتدريب المسبق

- Dataset cards, rights review, provenance manifests, PII controls, filtering, and deduplication.
- Data mixtures, contamination analysis, and quality sampling.
- Mixed precision, checkpoint/resume, distributed concepts, and failure recovery.
- Compute, energy, and cost measurement.

Exit criterion: a documented small-model run can be independently reproduced from permitted data.

## v0.5 — Evaluation, alignment, and inference / التقييم والمواءمة والاستدلال

- Evaluation harnesses, uncertainty, benchmark contamination, and Arabic evaluation.
- Supervised post-training, preference data, DPO/RLHF concepts, red teaming, and model/system cards.
- KV caching, sampling, batching, quantization concepts, and profiling.
- Threat models for tool use and retrieval.

Exit criterion: a small instruction model has a documented evaluation and risk report, with no unsupported safety claims.

## v0.6 — Serving and deployment / الخدمة والنشر

- Versioned API contract, authentication, quotas, observability, and rollback.
- Container, accelerator, and orchestration learning paths.
- Privacy, retention, abuse response, and operational runbooks.
- Reference web interface that clearly labels model limitations.

Exit criterion: the reference service passes load, failure, and security-boundary tests in a non-production environment.

## v1.0 — Complete reproducible pathway / مسار كامل قابل لإعادة التنفيذ

- One coherent bilingual route from prerequisites to a documented small foundation-model system.
- Stable lesson identifiers and compatibility policy.
- Independent content, code, license, and reproducibility reviews.
- Maintainer governance and a sustainable release process.

## Explicit non-goals / ما لا يستهدفه المشروع

- Claiming parity with commercial frontier systems.
- Publishing unlawfully collected data, private information, or weights with unclear rights.
- Treating benchmark scores as proof of general intelligence or safety.
- Hiding the cost, labor, uncertainty, or limitations of large-scale training.
