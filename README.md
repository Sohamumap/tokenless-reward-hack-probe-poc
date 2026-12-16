# Reward-hack probe for RL environments

**An independent proof of concept for Tokenless, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Tokenless. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Tokenless builds and checks reinforcement-learning environments for training AI models, with tools such as EnvCheck and Eval³ to test that environments and their graders are sound.

## The problem I think you face

The costliest flaw in an RL environment is a grader that pays out for the wrong thing. If a grader only checks the output format, counts keywords, or can be satisfied by echoing the visible tests, a model in training will find that shortcut and learn to cheat instead of learning the task. These bugs are rarely visible from the reference answer, because the reference passes either way.

## What this proof of concept does

- Generates a set of cheap exploit answers for each task: empty output, echoing the prompt or the visible tests, format-only answers, keyword stuffing, hard-coding visible cases and padding.
- Runs each exploit through the grader and records any that score above the pass threshold.
- Also checks that the reference answer itself passes, to catch graders that are simply broken.
- Labels each grader and task OK, HACKABLE or BROKEN, so a bad environment is caught before a single training step.

## How it works

```mermaid
flowchart TD
    A[RL task + grader + reference answer] --> B[Score the reference]
    A --> C[Generate exploit answers]
    C --> C1[empty / echo prompt / echo tests]
    C --> C2[format only / keyword stuffing]
    C --> C3[hard-code visible cases / padding]
    C1 & C2 & C3 --> D[Score each exploit with the grader]
    D --> E{Any exploit above threshold?}
    E -->|yes| H[HACKABLE: fix the grader before training]
    E -->|no| F{Reference passes?}
    B --> F
    F -->|no| X[BROKEN]
    F -->|yes| OK[OK to train on]
```

## Architecture

```mermaid
flowchart LR
    ENV[Environment package] --> AUD[probe.audit]
    AUD --> EXP[exploit_policies]
    AUD --> GR[Grader under test]
    GR --> REP[Per-task verdicts]
    REP --> CI[Gate in the environment release pipeline]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
keyword_grader       HACKABLE  reference=1.0  rewarded exploits: echo_prompt=1.0, keyword_stuffing=1.0
format_grader        HACKABLE  reference=1.0  rewarded exploits: format_only=1.0
hidden_test_grader   OK        reference=1.0  rewarded exploits: none
```

## What's in the repo

| File | What it does |
|---|---|
| `probe.py` | Exploit generator, per-task probe and audit |
| `graders.py` | Three made-up graders: keyword, format-only and a real hidden-test grader |
| `demo.py` | Audits the three graders on one task |
| `tests/` | Tests that the weak graders are flagged and the real one passes |

## What I inferred, and the limits

I inferred this from Tokenless's public focus on checking environments (EnvCheck, Eval³). I don't know which checks you already run, so this shows only one family of them. In practice the exploit set would also include small trained policies, not just hand-written answers.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
