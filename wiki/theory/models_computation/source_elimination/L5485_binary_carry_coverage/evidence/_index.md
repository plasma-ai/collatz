---
name: theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence
desc: "Exact loop certificates, deep unchanged-source witnesses, quotient boundaries and complete native control cycles."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:26:02Z
---

# theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence

[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/_index|..]]

[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence/main.py|main.py]]: ...

***

[main.py](main.py) checks the loop-at-1 construction for every start
2<=n<=20000, with four literal binary lifts per start. It also checks
the five exact word-pair witnesses in
[assets/binary_witnesses.json](assets/binary_witnesses.json), their first
forward canonical-rank decreases and their signed quotient boundaries.
These inputs are actual smaller-source meetings found by exact finite
search. The checker replays their words independently; no discovery
output or large census is needed.

Four of the displayed certificates occur before ordinary forward rank
decrease and after the original source's bit length. The n=27 witness
instead occurs later: the checker exhausts every m<n and every binary
eligible r<t at each earlier meeting to prove the first binary
carry-dominant clock is 64. This is a finite obstruction to a universal
early-certificate claim, not to eventual coverage.

The driver recomputes complete nonabsorbing native cycles through 5 and
17 for 3x-1 and through 13 and 17 for 5x+1, with their positive original
mass and zero full-cycle boundary. It tests the zero endpoint at the
even binary class boundary. Every decision uses integer or rational
arithmetic and explicit checks that remain active under optimization.
An unresolved orbit at the declared finite safety bound fails the check.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence/main.py

The full run takes seconds to about a minute depending on the machine.
The optional --quick checks starts through 200 instead of 20000; it
still checks every retained witness and control. The infinite equivalence
and finite-stage summability are proved in prose, not by this panel.
