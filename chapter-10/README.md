# Chapter 10 — Agent orchestration and human-in-the-loop design

Decompose workflows into bounded specialist tasks and coordinate them through an explicit orchestrator.

- Example: [Local workflow orchestrator](examples/workflow_orchestrator.py)
- Lab: [Agent orchestration](labs/lab-10-agent-orchestration.md)
- Diagram: [Orchestration control flow](diagrams/orchestration-control-flow.mmd)

The example uses local mock workers only. It demonstrates task decomposition, result validation, aggregation, and a pending approval gate. It performs no AWS calls or external actions.

For production, add explicit workflow states, bounded retries, timeouts, schemas, idempotency, audit events, cost budgets, and human approval for high-impact actions.
