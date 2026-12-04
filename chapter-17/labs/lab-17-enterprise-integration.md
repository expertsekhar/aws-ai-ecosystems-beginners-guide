# Lab 17 — Integrate an enterprise event with AI

Scenario: a CRM publishes a case-opened event. AI may draft a summary, but the CRM remains the system of record.

1. Define an event envelope: ID, source, type, timestamp, schema version, and correlation ID.
2. Run the local router and inspect duplicate handling.
3. Add validation for required business fields.
4. Sketch an EventBridge route into a workflow orchestrator.
5. Put authorization, data minimization, and size limits before model invocation.
6. Store model output as a proposed summary, not an authoritative update.
7. Require human approval before external communication or status changes.
8. Define retry limits, timeouts, and a dead-letter destination.

Deliverables: event schema, sequence diagram, failure-handling table, and approval criteria. The example is in-memory, not a durable processor.