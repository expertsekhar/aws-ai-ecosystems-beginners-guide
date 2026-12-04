# Chapter 14 — Model customization and fine-tuning

Understand when to use prompting, RAG, supervised fine-tuning, reinforcement fine-tuning, or distillation. Customization is not a substitute for current knowledge retrieval or access control.

- Example: [Training dataset validator](examples/training_data_validator.py)
- Lab: [Customization decision lab](labs/lab-14-model-customization.md)
- Diagram: [Customization lifecycle](diagrams/customization-lifecycle.mmd)

The validator checks a simple JSONL structure locally; it does not submit a training job. Model support, Regions, dataset formats, job requirements, and costs vary. Consult [Bedrock model customization](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) and [dataset preparation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-prepare.html).
