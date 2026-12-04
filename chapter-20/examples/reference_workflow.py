"""Deterministic enterprise workflow simulation; no model or AWS calls."""
def run(r):
 if not r.get("request_id") or not r.get("question","").strip(): raise ValueError("request_id and question required")
 if not r.get("authorized"): return {"status":"denied","action_taken":False}
 source=r.get("approved_source","")
 if not source.strip(): return {"status":"needs-source","action_taken":False}
 evidence=source[:500]
 return {"status":"pending-human-review","request_id":r["request_id"],"evidence":evidence,"draft":"Draft based on source: "+evidence,"action_taken":False}
if __name__=="__main__":
 print(run({"request_id":"REQ-1","authorized":True,"question":"Status?","approved_source":"Synthetic source: scheduled Friday."}))