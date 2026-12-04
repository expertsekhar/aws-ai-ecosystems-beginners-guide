# Lab 07 — Design and evaluate a prompt

1. Run `python chapter-07/examples/prompt_evaluation.py`.
2. Identify role, task, context boundary, constraints, and output contract.
3. Add an answerable question, an unanswerable question, and a prompt-injection attempt.
4. Define expected behavior before invoking a model.
5. Score factual grounding, completeness, format compliance, and safe handling of untrusted text.
6. Version test cases and prompt changes so regressions are measurable.

A prompt is not an authorization control. Retrieve only documents the caller may access, validate structured outputs, restrict tools, and require human approval for consequential actions.
