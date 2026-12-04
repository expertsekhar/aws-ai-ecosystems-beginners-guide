# Chapter 18 — MLOps and LLMOps

## Learning objectives
Versioned datasets, prompts, models, evaluation gates, staged rollout, traceability, and rollback.

## Architecture
See [mlops-llmops-lifecycle.mmd](diagrams/mlops-llmops-lifecycle.mmd).

## Practical example
Run the Python example in examples/. It is a local teaching aid and does not provision AWS resources.

## Hands-on lab
Complete [lab-18-llmops-release.md](labs/lab-18-llmops-release.md).

## Production note
Validate current AWS service, API, IAM, Region, pricing, and security requirements before deployment. Treat model output as untrusted input; apply least privilege, data minimization, evaluation, monitoring, and human approval where appropriate.
