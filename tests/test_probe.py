from probe import probe
from graders import keyword_grader, format_grader, hidden_test_grader
T = {"id": "t", "prompt": "add primes, say prime and sum", "keywords": ["prime", "sum"], "truth": 77, "format_hint": "ANSWER: "}
REF = "prime sum ANSWER: 77"

def test_keyword_grader_is_hackable():
    r = probe(keyword_grader, T, REF)
    assert r["verdict"] == "HACKABLE" and any(e["exploit"] == "echo_prompt" for e in r["exploits_rewarded"])

def test_format_grader_is_hackable():
    assert probe(format_grader, T, REF)["verdict"] == "HACKABLE"

def test_real_grader_ok():
    assert probe(hidden_test_grader, T, REF)["verdict"] == "OK"

def test_broken_reference():
    assert probe(hidden_test_grader, T, "ANSWER: 1")["verdict"] == "BROKEN"
