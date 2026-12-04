# Lab 10 — Orchestrate bounded specialist workers

1. Run `python chapter-10/examples/workflow_orchestrator.py`.
2. Identify the orchestrator, workers, result contract, and approval gate.
3. Add a third mock worker that checks data quality.
4. Add a failure status and decide how the orchestrator should respond.
5. Define a structured schema for worker results.
6. Draw states for pending, running, completed, failed, and awaiting approval.

Discuss which tasks can run in parallel, what context each worker needs, how outputs are independently verified, and what should happen on timeout.

Production extension: replace a mock worker with a Bedrock Agent or Converse adapter only after adding authentication, authorization, observability, cost limits, idempotency, and durable workflow state.
