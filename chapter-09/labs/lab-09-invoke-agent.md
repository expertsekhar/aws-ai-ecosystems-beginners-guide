# Lab 09 — Invoke a deployed Bedrock Agent

Prerequisites: an existing prepared agent, a deployed alias, Boto3, and permission to invoke the agent.

1. Review the agent instructions, action groups, Knowledge Base associations, and alias.
2. Set `BEDROCK_AGENT_ID`, `BEDROCK_AGENT_ALIAS_ID`, and `AWS_REGION`.
3. Install Boto3 and run `python chapter-09/examples/invoke_bedrock_agent.py`.
4. Review the streamed response. In a controlled test environment, inspect traces through the console if enabled.
5. Test a knowledge question, a read-only action, and an out-of-scope request.

Do not connect this beginner lab to production write actions. Enforce authorization in the action backend, validate all model-generated arguments, and add a human confirmation step for consequential operations.
