# Lab 14 — Decide whether model customization is justified

1. List the task failures that remain after improving instructions and examples.
2. Determine whether the gap is missing knowledge (consider RAG) or consistent task behavior/style (consider fine-tuning).
3. Prepare a small, consented, de-identified dataset and a separate validation set.
4. Run the local JSONL validator against your sample.
5. Check supported model, Region, dataset schema, IAM role, S3 access, encryption, and pricing in current AWS documentation.
6. Define baseline metrics and a rollback plan before any training job.

Customization can take hours and incurs training and model-storage costs. Never use sensitive or unauthorized training data. This lab does not create a customization job or AWS resources.
