# 10 — Deployment

## Learning objectives

Design a service boundary around a model, identify its threats and failure modes, ship changes reversibly, and operate with privacy-aware observability.

## Curriculum

1. API schemas, validation, idempotency, streaming, errors, and versioning.
2. Authentication, authorization, quotas, abuse prevention, and tenant isolation.
3. Containers, accelerator scheduling, health checks, graceful shutdown, and autoscaling.
4. Configuration, secrets, artifact signing, software supply chain, and least privilege.
5. Logs, metrics, traces, service-level objectives, cost controls, and privacy.
6. Canary releases, rollback, incident response, disaster recovery, and capacity tests.
7. Model/system cards, user disclosures, feedback, appeals, and decommissioning.

## Architecture gate

Before deployment, create a data-flow diagram and threat model. Separate untrusted input, model execution, tools, storage, and external services. A model must never convert natural-language output directly into privileged action without schema validation, authorization, and policy checks.

## Initial project

Specify—but do not yet expose publicly—a `/v1/generate` endpoint for the tiny bigram model. Define size limits, timeouts, cancellation, version fields, rate limits, and safe logs. Test invalid inputs and rollback.

## References

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [SLSA supply-chain framework](https://slsa.dev/)
- [OWASP API Security](https://owasp.org/www-project-api-security/)

Next: [Research](../11-research/index.md) · [العربية](../../ar/10-deployment/index.md)
