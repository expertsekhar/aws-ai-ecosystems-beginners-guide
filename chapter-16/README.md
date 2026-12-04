# Chapter 16 — AWS AI Security Architecture

## Learning objectives
Least-privilege identity, encryption, private connectivity, sensitive-log controls, secrets, and guardrail testing.

## Architecture
See [security-boundaries.mmd](diagrams/security-boundaries.mmd).

## Practical example
Run the Python example in examples/. It is a local teaching aid and does not provision AWS resources.

## Hands-on lab
Complete [lab-16-security-architecture.md](labs/lab-16-security-architecture.md).

## Production note
Validate current AWS service, API, IAM, Region, pricing, and security requirements before deployment. Treat model output as untrusted input; apply least privilege, data minimization, evaluation, monitoring, and human approval where appropriate.
