# Lab 08 — Query an Amazon Bedrock Knowledge Base

Prerequisites: an existing Knowledge Base with a synchronized data source, a generation model ARN supported by its configuration, Boto3, and least-privilege IAM permissions.

1. Inspect the Knowledge Base and data source sync status in the AWS console.
2. Set `BEDROCK_KNOWLEDGE_BASE_ID`, `BEDROCK_MODEL_ARN`, and `AWS_REGION`.
3. Install Boto3 and run `python chapter-08/examples/knowledge_base_rag.py`.
4. Inspect the answer and citation groups; verify each cited source supports the answer.
5. Test a question covered by the documents, one absent from them, and a rephrased question.

Check Region, IDs, model access, IAM permissions, and data-source status if the request fails. API support can vary by Knowledge Base type; check current API documentation before adapting the sample. Retrieval and inference can incur charges.

Security: use test documents, enforce user/document authorization before retrieval, and treat retrieved content as untrusted.
