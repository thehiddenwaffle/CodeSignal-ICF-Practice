# Slop Warning: CURRENTLY SLOP
Most of this repo is untested, AI generated slop. Give me another week before using it to manually take the tests and fix any issues.
I would have built all this manually but the ability to have AI generate new tests from vague requirements is critical because of the NDA involved in testing, therefore I had AI build it all and just delt with highlighting all the mistakes it made in hopes that at some point it can get to 

# CodeSignal ICF Practice

Practice coding tests modeled on the CodeSignal Industry Coding Assessment
(ICA) framework (see the whitepaper PDF in this repo). Each test is a
"topic" with 4 progressive levels, where each level builds on the methods
and state of the previous ones.

## Layout

```
<test>/
  __init__.py
  solution.py        # single Solution class, all 4 levels' methods
  run_level.py        # uv run <topic>/run_level.py <n> runs levels 1..n
  level_1/
    README.md          # problem statement and exact method signatures
    test_solution.py    # unittest tests for this level
  level_2/  ...
  level_3/  ...
  level_4/  ...
```

`stocks/` is the current example topic.

## Running tests

```
uv run stocks/run_level.py 1   # level 1 only
uv run stocks/run_level.py 4   # levels 1-4, full regression
```

## Generating a new test with AI

Point LLM at `ai_generated/coding_test_design_playbook.md` for instructions to follow when creating a new topic.
