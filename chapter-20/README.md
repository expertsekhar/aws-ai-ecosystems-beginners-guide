# Chapter 20 — End-to-End Enterprise AI Reference Implementation

## Learning objectives
A governed document assistant combining identity, retrieval, model access, evaluation, human review, and observability.

## Architecture
See [enterprise-ai-reference.mmd](diagrams/enterprise-ai-reference.mmd).

## Practical example
Run the Python example in examples/. It is a local teaching aid and does not provision AWS resources.

## Hands-on lab
Complete [lab-20-reference-implementation.md](labs/lab-20-reference-implementation.md).

## Production note
Validate current AWS service, API, IAM, Region, pricing, and security requirements before deployment. Treat model output as untrusted input; apply least privilege, data minimization, evaluation, monitoring, and human approval where appropriate.
