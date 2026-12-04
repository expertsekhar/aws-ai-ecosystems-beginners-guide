"""Print a starter AI risk register; tailor owners and controls to your organization."""
RISKS = [
 ("Data exposure","Sensitive prompt, retrieval, or log content is disclosed","Data owner","Classification, minimization, encryption, retention controls"),
 ("Prompt injection","Untrusted content changes model or tool behavior","Application owner","Separate trusted instructions; validate tool calls and authorize server-side"),
 ("Unsupported answer","Model returns inaccurate or ungrounded content","Product owner","Retrieval evidence, evaluation set, human escalation"),
 ("Unsafe output","Output violates policy or harms users","Responsible AI lead","Content policy, guardrails, testing, incident process"),
 ("Excessive autonomy","Agent performs an unintended high-impact action","Process owner","Least privilege, approval gates, idempotency, audit trail"),
 ("Cost or availability","Usage spikes or service throttling disrupts service","Operations owner","Budgets, quotas, alerts, backoff, fallback plan"),
]
def main():
    for name,threat,owner,control in RISKS:
        print(f"\n{name}\n  Threat: {threat}\n  Suggested owner: {owner}\n  Starter controls: {control}")
    print("\nAssign accountable owners, residual-risk ratings, evidence, and review dates.")
if __name__=="__main__": main()
