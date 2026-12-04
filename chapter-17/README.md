# Chapter 17 — Enterprise AI Integration

## Learning objectives
Stable APIs, event envelopes, schema validation, idempotency, retries, dead-letter handling, and human approval.

## Architecture
See [enterprise-ai-integration.mmd](diagrams/enterprise-ai-integration.mmd).

## Practical example
Run the Python example in examples/. It is a local teaching aid and does not provision AWS resources.

## Hands-on lab
Complete [lab-17-enterprise-integration.md](labs/lab-17-enterprise-integration.md).

## Production note
Validate current AWS service, API, IAM, Region, pricing, and security requirements before deployment. Treat model output as untrusted input; apply least privilege, data minimization, evaluation, monitoring, and human approval where appropriate.
