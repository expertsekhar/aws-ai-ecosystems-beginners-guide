# Lab 20 — Assemble an enterprise AI reference solution

Scenario: an internal assistant answers employee questions using approved policy and project documents while respecting document permissions.

1. Run the local workflow and trace each stage.
2. Define identity and authorization before retrieval.
3. Design ingestion metadata: owner, version, classification, and access controls.
4. Select retrieval and explain document-level permission enforcement.
5. Choose a model access pattern; define timeouts, retries, and fallback behavior.
6. Add grounding checks, refusal behavior, prompt-injection defenses, and human review.
7. Reuse the security, integration, release, and observability patterns from Chapters 16–19.
8. Define a pilot with baseline, target outcomes, user cohort, support model, and rollback criteria.

Deliverables: architecture, data flow, API/event contracts, evaluation set, release gate, dashboard, cost model, and pilot plan. Unauthorized users must not retrieve restricted documents; consequential actions require human approval. The simulation is not secure retrieval software.