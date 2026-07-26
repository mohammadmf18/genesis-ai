# Security Policy / سياسة الأمان

## Supported versions / الإصدارات المدعومة

| Version | Supported |
|---|---|
| Latest `main` | Yes |
| Latest tagged release | Yes |
| Older releases | Best effort |

Because Genesis AI is pre-1.0 educational software, interfaces may change. Security fixes target `main` first.

لأن Genesis AI برنامج تعليمي قبل الإصدار 1.0، فقد تتغير الواجهات. تطبق إصلاحات الأمان على `main` أولًا.

## Report a vulnerability / الإبلاغ عن ثغرة

Use GitHub's **Private vulnerability reporting** feature in the repository Security tab. If it is unavailable, open a public issue containing only a request for private contact; do not include vulnerability details.

استخدم ميزة **Private vulnerability reporting** من تبويب Security في المستودع. إذا لم تكن متاحة، افتح تذكرة عامة تطلب وسيلة تواصل خاصة فقط، ولا تضع تفاصيل الثغرة.

Include:

- affected commit or version;
- minimal reproduction;
- impact and realistic threat scenario;
- suggested mitigation, if known;
- whether the issue is already public.

Do not include real credentials, personal data, or data you are not authorized to share. Use synthetic examples.

## Response targets / أهداف الاستجابة

These are goals, not a service-level agreement:

- acknowledgement within 7 days;
- initial triage within 14 days;
- coordinated remediation and disclosure timeline based on severity.

Maintainers will credit reporters who want attribution, unless the report is not made in good faith.

## Security boundaries / حدود الأمان

The examples are intentionally small and educational. They are not hardened model-serving, sandboxing, privacy, or content-safety systems. Production deployments must add authentication, authorization, rate limits, audit logging, input/output controls, dependency scanning, isolation, privacy review, and incident response.

الأمثلة صغيرة وتعليمية عمدًا، وليست أنظمة إنتاجية محصنة لخدمة النماذج أو العزل أو الخصوصية أو سلامة المحتوى. يجب إضافة ضوابط إنتاجية مستقلة قبل أي استخدام فعلي.
