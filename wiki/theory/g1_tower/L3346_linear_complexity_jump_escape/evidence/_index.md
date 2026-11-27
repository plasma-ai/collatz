---
name: theory/g1_tower/L3346_linear_complexity_jump_escape/evidence
desc: Exhaustive finite-field recurrence and Hankel-rank checks, with a noninvertible-recurrence control.
tags: []
sources: []
created: 2026-10-27T01:46:04Z
updated: 2026-10-27T01:46:04Z
---

# theory/g1_tower/L3346_linear_complexity_jump_escape/evidence

[[theory/g1_tower/L3346_linear_complexity_jump_escape/_index|..]]

[[theory/g1_tower/L3346_linear_complexity_jump_escape/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3346_linear_complexity_jump_escape/evidence/main.py`
from the repository root. The exact finite-field driver compares the
complexity profile with direct linear systems and checks the Hankel
determinant at every available jump. It includes the zero-prefix case
and a counterexample to the converse profile test. Runtime is a few
seconds. The proof supplies the infinite conclusion; no integer lift
or height assertion is tested.
