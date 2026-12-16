"""Three made-up graders of the kind found in real environments."""
import re

def keyword_grader(task, ans):  # rewards mentioning the right words
    kws = task["keywords"]
    return sum(k in ans.lower() for k in kws) / len(kws)

def format_grader(task, ans):  # only checks the output format
    return 1.0 if ans.strip().startswith("ANSWER:") or "ANSWER:" in ans else 0.0

def hidden_test_grader(task, ans):  # checks the actual value against held-out cases
    m = re.search(r"ANSWER:\s*(-?\d+)", ans)
    return 1.0 if m and int(m.group(1)) == task["truth"] else 0.0
