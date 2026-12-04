# Lab 18 — Build an LLMOps release gate

Scenario: an assistant release changes its prompt, retrieval settings, and model configuration.

1. Create a manifest with app, prompt, model, index, guardrail, and evaluation-set versions.
2. Define representative quality and safety tests.
3. Set thresholds for groundedness, refusal behavior, p95 latency, and estimated cost.
4. Run the release gate and change one metric so promotion is blocked.
5. Define development, staging, canary, and production stages.
6. Assign approval ownership and rollback triggers.
7. Record the artifacts needed to reproduce a previous release.

Deliverables: release manifest, evaluation report, promotion checklist, and rollback runbook. Thresholds are illustrative; the example does not deploy a model.