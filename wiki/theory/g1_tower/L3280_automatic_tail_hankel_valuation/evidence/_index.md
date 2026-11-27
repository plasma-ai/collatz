---
name: theory/g1_tower/L3280_automatic_tail_hankel_valuation/evidence
desc: |
  Exact finite binary Hankel identities and same-bank tail valuations,
  including multiplier and offset controls.
tags: []
sources: []
created: 2026-10-26T10:39:00Z
updated: 2026-10-26T10:41:20Z
---

# theory/g1_tower/L3280_automatic_tail_hankel_valuation/evidence

[[theory/g1_tower/L3280_automatic_tail_hankel_valuation/_index|..]]

[[theory/g1_tower/L3280_automatic_tail_hankel_valuation/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3280_automatic_tail_hankel_valuation/evidence/main.py
```

The program uses exact integer matrices and modular arithmetic. It compares
the bank obtained from one prefix congruence with direct tail summation,
then checks the raw determinant valuations. For multipliers 3 and 5 it
uses both signs and powers of two n through 64. Multipliers 7, 9 and 17
are checked through n=16, exercising the parameter v2(A-1) and the larger
required shift. The binary transition and signed Hankel determinants
are checked through n=64. The full run takes a few seconds on a typical
development machine; `--quick` limits every order to n<=8.

No saved output is an input. The infinite theorem and formal H1 rest
on the proof, not on these finite checks. No primitive-height claim or
positive-integer realization is checked or asserted.
