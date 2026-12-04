"""Estimate synthetic token costs; sample rates are fictional."""
import json
from pathlib import Path
RATE={"example-small-model":{"input":.001,"output":.002}}
def estimate(row):
 r=RATE[row["model"]]
 return row.get("input_tokens",0)/1000*r["input"]+row.get("output_tokens",0)/1000*r["output"]
if __name__=="__main__":
 total=0
 for line in Path("chapter-19/examples/sample_usage.jsonl").read_text().splitlines():
  row=json.loads(line); cost=estimate(row); total+=cost
  print(row.get("feature","unknown"),format(cost,".6f"),"estimated")
 print("Total estimated:",format(total,".6f"),"not an invoice")