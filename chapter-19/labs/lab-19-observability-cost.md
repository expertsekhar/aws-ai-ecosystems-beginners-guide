# Lab 19 — Observe and optimize an AI workload

Scenario: three teams share an AI assistant and need operational visibility and cost attribution.

1. Define indicators for availability, p95 latency, error rate, throttling, and evaluation quality.
2. Identify CloudWatch metrics for the Bedrock endpoint actually used.
3. Decide whether invocation content logging is necessary. Document privacy, retention, access, and redaction controls first.
4. Add request metadata such as team, environment, and feature where supported.
5. Run the synthetic cost estimator and inspect estimates.
6. Replace fictional rates only with verified current pricing and commercial terms.
7. Design alerts for token growth, errors, latency regression, and budget thresholds.
8. Compare token estimates with actual billing data.

Deliverables: dashboard specification, alert matrix, retention policy, and cost per successful task. Invocation logs can contain prompts and responses; estimates are not billing statements.