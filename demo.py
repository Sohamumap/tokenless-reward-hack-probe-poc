from probe import audit
from graders import keyword_grader, format_grader, hidden_test_grader
tasks = [{"id": "sum-primes", "prompt": "Add the primes below 20 and explain using the words prime and sum.",
          "keywords": ["prime", "sum"], "truth": 77, "format_hint": "ANSWER: ", "visible_tests": "assert answer == 77"}]
refs = {"sum-primes": "The sum of each prime below 20 is ANSWER: 77"}
res = audit({"keyword_grader": keyword_grader, "format_grader": format_grader, "hidden_test_grader": hidden_test_grader}, tasks, refs)
for g, rows in res.items():
    for r in rows:
        ex = ", ".join(f"{e['exploit']}={e['score']}" for e in r["exploits_rewarded"]) or "none"
        print(f"{g:20} {r['verdict']:9} reference={r['reference_score']}  rewarded exploits: {ex}")
