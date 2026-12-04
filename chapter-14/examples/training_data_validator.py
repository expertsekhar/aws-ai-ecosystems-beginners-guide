"""Validate a basic JSONL prompt/completion dataset locally."""
import json,sys
from pathlib import Path

def validate(path):
    errors=[]; count=0
    with Path(path).open(encoding="utf-8") as handle:
        for line_no,line in enumerate(handle,1):
            if not line.strip(): continue
            count+=1
            try: row=json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"Line {line_no}: invalid JSON ({exc.msg})"); continue
            if not isinstance(row,dict): errors.append(f"Line {line_no}: expected JSON object"); continue
            if not isinstance(row.get("prompt"),str) or not row["prompt"].strip():
                errors.append(f"Line {line_no}: missing non-empty prompt")
            if not isinstance(row.get("completion"),str) or not row["completion"].strip():
                errors.append(f"Line {line_no}: missing non-empty completion")
    return count,errors
def main():
    if len(sys.argv)!=2:
        print("Usage: python training_data_validator.py dataset.jsonl"); return 2
    try: count,errors=validate(sys.argv[1])
    except OSError as exc: print(exc); return 1
    print("Records:",count)
    for error in errors: print("ERROR:",error)
    if not errors: print("Basic structure looks valid; check the selected model's exact dataset schema.")
    return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
