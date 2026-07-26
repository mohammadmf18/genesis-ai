# Documentation architecture / بنية التوثيق

## Source layout

```text
docs/
├── en/
│   ├── index.md
│   └── 01-foundations/ ... 11-research/
├── ar/
│   ├── index.md
│   └── 01-foundations/ ... 11-research/
├── ARCHITECTURE.md
├── STYLE_GUIDE.md
└── TERMINOLOGY.md
```

Numeric identifiers are stable. Titles may improve without breaking inbound links. A future documentation site may render these Markdown sources, but plain GitHub reading remains a supported experience.

المعرفات الرقمية ثابتة، ويمكن تحسين العناوين دون كسر الروابط. يمكن لاحقًا عرض ملفات Markdown في موقع توثيق، مع بقاء القراءة المباشرة على GitHub مسارًا مدعومًا.

## Lesson template / قالب الدرس

Every substantial lesson should contain:

1. learning objectives;
2. prerequisites;
3. concept and derivation;
4. minimal executable example;
5. verification or experiment;
6. failure modes and production gap;
7. exercises;
8. primary references;
9. language-pair link.

## Content states / حالات المحتوى

- **Outline** — direction only; not a complete lesson.
- **Draft** — useful but awaiting technical or language review.
- **Reviewed** — checked by at least one technical and one language reviewer.
- **Stable** — lesson ID and learning contract are protected by the compatibility policy.

Version 0.1 pages are outlines unless explicitly marked otherwise.
