"""Deterministic release gate; local only."""
LIMITS={"quality":.90,"safety":.99,"p95_ms":3000,"cost_per_1k":2.0}
def evaluate(c):
 issues=[]
 for k in ("quality","safety"):
  if c[k]<LIMITS[k]: issues.append(k+" below threshold")
 for k in ("p95_ms","cost_per_1k"):
  if c[k]>LIMITS[k]: issues.append(k+" above threshold")
 if not c["rollback"]: issues.append("rollback plan missing")
 return issues
if __name__=="__main__":
 c={"quality":.94,"safety":.995,"p95_ms":2400,"cost_per_1k":1.35,"rollback":True}
 issues=evaluate(c); print("BLOCK" if issues else "PROMOTE")
 for x in issues: print("-",x)