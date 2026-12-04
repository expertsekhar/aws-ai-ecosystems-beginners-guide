# Chapter 9 — Managed agents with Amazon Bedrock Agents

Learn how agent instructions, action groups, knowledge bases, preparation, aliases, and runtime invocation fit together.

- Example: [Invoke a deployed agent](examples/invoke_bedrock_agent.py)
- Lab: [Invoke Agent](labs/lab-09-invoke-agent.md)
- Diagram: [Managed agent flow](diagrams/managed-agent-flow.mmd)

The example invokes an already prepared agent alias; it does not create or deploy one. Use least-privilege action-group roles, validate and authorize every backend action, and require confirmation for consequential operations.

References: [Agents for Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html) · [InvokeAgent API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html)
