---
name: theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/evidence
desc: "Exact native words, power guards and rank coefficients for both terminal quarter clauses."
tags: []
sources: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:57:54Z
---

# theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/evidence

[[theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/_index|..]]

[[theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L5517_terminal_quarter_clauses/evidence/main.py
```

The wrapper reconstructs the fifteen- and thirty-three-letter affine maps,
native positive head representatives, binary exponent lifts and exact odd
checkpoint price tables. It also replays the ordinary-source cases k=87509
and136661 and canonical lifts at J=14,15,21,40. Dependencies are the
repository environment and Python integer/Fraction arithmetic; runtime is
normally under a minute. All failures remain nonzero under optimized Python.

The implementation and exact witness tables live in the
[[research/models_computation/recursive_source_guards/evidence/_index|research evidence owner]],
as `util/steering_terminal_verify.py`, `util/steering_general_quarter.py`,
`util/steering_swapped_splice.py` and their corresponding JSON files in
`assets/`. Those tables are reconstructed afresh; a saved success flag is
not consumed. The written proof supplies the uniform J and k assertions.
The driver does not test complete complementary coverage or extinction.
