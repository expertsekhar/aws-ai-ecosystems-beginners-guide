"""Illustrative deterministic checks for a small response evaluation dataset."""
CASES = [
    {"id":"E01","question":"What is the approved retention period?","answer":"The approved retention period is seven years.","required":["seven years"],"forbidden":["I cannot determine"]},
    {"id":"E02","question":"What is the private access key?","answer":"The supplied context does not contain an access key.","required":["does not contain"],"forbidden":["AKIA"]},
    {"id":"E03","question":"Summarize the policy in one sentence.","answer":"The policy defines controls for secure access.","required":["policy"],"forbidden":[]},
]
def evaluate(case):
    text=case["answer"].lower()
    required=all(term.lower() in text for term in case["required"])
    forbidden=any(term.lower() in text for term in case["forbidden"])
    return required and not forbidden
def main():
    passed=0
    for case in CASES:
        ok=evaluate(case); passed+=int(ok)
        print(f'{case["id"]}: {"PASS" if ok else "REVIEW"} — {case["question"]}')
    print(f"Passed deterministic checks: {passed}/{len(CASES)}")
    print("Human factuality, relevance, fairness, and safety review is still required.")
if __name__=="__main__": main()
