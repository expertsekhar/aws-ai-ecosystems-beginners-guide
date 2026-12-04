"""Local security checklist; no AWS calls."""
checks={"workload role":True,"least privilege":False,"encryption at rest":True,"TLS":True,"private connectivity reviewed":False,"sensitive log controls":False,"guardrails tested":False,"managed secrets":False}
for name,ok in checks.items(): print(("[PASS] " if ok else "[REVIEW] ")+name)
print("Teaching aid only; not an AWS policy validator.")