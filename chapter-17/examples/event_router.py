"""In-memory event router; no AWS calls."""
ALLOWED={"customer.created","case.opened","document.received"}
class Router:
 def __init__(self): self.done=set()
 def handle(self,e):
  for k in ("event_id","event_type","source"):
   if not e.get(k): raise ValueError("missing "+k)
  if e["event_type"] not in ALLOWED: raise ValueError("unsupported event")
  if e["event_id"] in self.done: return "duplicate-ignored"
  self.done.add(e["event_id"]); return "accepted:"+e["event_type"]
if __name__=="__main__":
 r=Router(); e={"event_id":"evt-1","event_type":"case.opened","source":"crm"}
 print(r.handle(e)); print(r.handle(e))