---
name: theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/evidence
desc: "Negative grammar classification, two all-offset rational obstructions and actual first-exit tests."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/evidence

[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_index|..]]

[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/evidence/main.py

The negative grammar is exhaustively replayed through length 16; the
induction in the proof gives the unbounded assertion. Membership of the odd
constant 109 is tested through its proved complete cutoff. Both rational
native sources are replayed for 40 letters. The additional first-exit panel
tests exit indices 15 through 160 for each zero-tail prefix and every offset
that could meet at that exit; it records 15 and 12 immediate captures out of
146, respectively. These finite counts concern precisely this panel.
Expected runtime is under one minute. No external assets are needed.

The default runs the full stated finite check. All mathematical comparisons
are exact integer or rational operations. The Checker records remain active
under `python -O`; failure exits nonzero. These are author checks, not an
independent examination or proof of any unbounded search assertion.
Dependencies are the Python standard library and the repository tools package.
No cached success output is used as evidence.
