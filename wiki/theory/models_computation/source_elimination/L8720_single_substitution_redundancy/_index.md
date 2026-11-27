---
name: theory/models_computation/source_elimination/L8720_single_substitution_redundancy
title: Redundancy of a single endpoint-letter substitution
desc: A paying one-letter change between canonical first-even words has an earlier odd-only donor, apart from the elementary EE/EO half-source.
tags: []
sources: []
id: L8720
statement: >-
  Let T(n)=n/2 for positive even n and T(n)=(3n+1)/2 for positive odd n.
  Let R=2^i w with i>=2, w>0 and gcd(w,6)=1, and put U=3^i w.
  For positive odd U' divisible by 3 put Q=kappa(U'), where
  kappa(m)=2^v3(m) m/3^v3(m), and suppose Q<R. Suppose W=A c S and
  V=A c' S are native words from U-1 and U'-1 with equal final states,
  c,c' distinct in {E,O}, and the common prefix A has length j>=1 and
  begins with E. Then either A=E, c=E, c'=O, U'=U/3 and Q=R/2,
  or A=B E and, at the original endpoint clock j-1, the state
  y=B(U-1) has a canonical positive even 3-free rank Q*=kappa(y+1)<R
  whose head Q*-1 reaches y in exactly v3(y+1) native odd steps.
  All rank comparisons are with the unchanged original R.
status: proved
tier: 0
depends_on: []
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T23:39:47Z
---

# Redundancy of a single endpoint-letter substitution

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_proof|_proof]]: Negative integer anchors and exact original-rank comparisons classify both substitution directions and their valuation cases.

[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence/_index|evidence/]]: Exact finite negative-anchor, canonical-source, original-rank and changed-map checks for the one-letter substitution theorem.

***

The [self-contained proof](_proof.md) is author-recorded at tier 0. It
classifies a single letter substitution after the common first even step.
Except for the literal `EE`/`EO` half-source, a paying substitution supplies
an odd-only donor already meeting the original before the changed letter.
Here an odd-only donor means that its canonical head reaches the meeting
state by a word consisting entirely of odd steps; it need not be an ordinary
forward-normalization payment.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|The word-surgery research route uses this result to exclude a local source-repair class]].

## Evidence

The [local evidence](evidence/_index.md) checks the negative-anchor reduction,
two bounded collections of positive originals, every valuation case through
explicit fixtures, and literal changed-map controls. Run
`uv run --no-sync python wiki/theory/models_computation/source_elimination/L8720_single_substitution_redundancy/evidence/main.py`.
The same checks run under `python -O`; all failures use explicit guards.
The unbounded conclusion rests on the written proof, not on the finite scans.
No independent review or formal verification is claimed.

## Roadmap

The stated one-letter classification has no remaining proof obligation.
Multiple substitutions and unequal endpoint clocks lie outside its scope.
The linked research route retains the separate problem of finding a smaller
canonical source for every original; this classification supplies no such
coverage or convergence claim.
