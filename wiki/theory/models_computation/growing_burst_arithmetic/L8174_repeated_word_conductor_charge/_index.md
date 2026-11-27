---
name: theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge
title: "L8174: A fixed source pays for repetitions of a parity word"
desc: "A fixed source pays for repetitions of a parity word."
tags: []
sources: []
id: "L8174"
statement: "Let q>=3 be odd and c be odd. For a nonempty literal parity word W of\nlength s with a>=1 odd letters, write its native affine map as\nT_W(x)=(p x+cB)/Q, where p=q^a, Q=2^s and\nB=sum_{j:W_j odd}2^j q^{number of later odd letters}. If W actually\nrepeats t times from an integer x with every parity correct, then\nQ^t divides M=(p-Q)x+cB. If M is nonzero, ts<=log2|M|. In particular,\nfor positive x, c=1 and p>Q the word cannot repeat indefinitely.\nThis does not force repetitions on a nonperiodic trajectory."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# L8174: A fixed source pays for repetitions of a parity word

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_proof|_proof]]: A fixed source pays for repetitions of a parity word; complete author proof and scope.

***

Let q>=3 be odd and c be odd. For a nonempty literal parity word W of
length s with a>=1 odd letters, write its native affine map as
T_W(x)=(p x+cB)/Q, where p=q^a, Q=2^s and
B=sum_{j:W_j odd}2^j q^{number of later odd letters}. If W actually
repeats t times from an integer x with every parity correct, then
Q^t divides M=(p-Q)x+cB. If M is nonzero, ts<=log2|M|. In particular,
for positive x, c=1 and p>Q the word cannot repeat indefinitely.
This does not force repetitions on a nonperiodic trajectory.

## Standing and verification

The [proof](_proof.md) is complete at author standing, tier 0. No independent
review or formal verification is claimed. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|shared research evidence]] checks exact finite
instances and control cases, not the universal theorem by enumeration.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py
```

## Roadmap

The statement is proved at the stated standing. Its use and limits in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|one-source divergence sketch]] are explicit.
No exclusion of every divergent Collatz orbit follows from this claim alone.

The related [[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179]] charges equal factors at two positions in a specific guarded return system. The present elementary identity concerns consecutive repetitions of an arbitrary native literal word, including its full affine constant; it makes no factor-occurrence assertion.
