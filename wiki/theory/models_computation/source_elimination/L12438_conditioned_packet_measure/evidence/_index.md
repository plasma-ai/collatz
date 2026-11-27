---
name: theory/models_computation/source_elimination/L12438_conditioned_packet_measure/evidence
title: "A source-conditioned low-cut measure bound: evidence"
desc: "Exact arithmetic and reproducible witnesses for the stated mathematical scope."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# A source-conditioned low-cut measure bound: evidence

[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_index|..]]

[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/evidence/main.py|main.py]]: ...

***

`main.py` reconstructs both forced-digit dynamic programs from the
fixed packet constants, checks their entire nonexpanding candidate lists,
and recomputes both exact rational remainders. No stored count or cached
success substitutes for the computation. The proof justifies the bound
for the infinite omitted tails and the finite-bank ordinary consequence.

The full run uses exact integer state multiplicities and `Fraction` weights;
floating-point profile fields are diagnostic only and never checked as
evidence. The shared implementation is `util/mass.py` in the declared
numerical-completion evidence home. Expected runtime is under a minute;
allow 2 GiB. Run from the repository root as on the claim card. The
evidence neither establishes natural density for arbitrary word lengths
nor excludes a particular ordinary parameter.
