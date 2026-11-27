---
name: theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy
title: Redundancy of a single endpoint-clock edit
desc: A paying insertion or deletion of one endpoint letter between canonical first-even words already has an odd-only donor at the common-prefix clock.
tags: []
sources: []
id: L8721
statement: >-
  Let T(n)=n/2 for positive even n and T(n)=(3n+1)/2 for positive odd n.
  Let R=2^i w with i>=2, w>0 and gcd(w,6)=1, put U=3^i w, and
  define kappa(m)=2^v3(m) m/3^v3(m). Let U' be positive odd and
  divisible by 3, with canonical incoming rank Q=kappa(U')<R.
  Suppose either W=A c S and V=A S, or W=A S and V=A c S, are
  native from U-1 and U'-1 respectively and have equal final states,
  where c is E or O, A and S are finite words, and a nonempty A
  begins with E. Then A is nonempty and c=O. At the original endpoint
  clock j=length(A), the state y=A(U-1) has a canonical positive even
  3-free rank Q*=kappa(y+1)<R whose head Q*-1 reaches y in exactly
  v3(y+1) native odd steps. For W=A S, this donor may meet at the same
  original clock as the edited incoming word when S is empty.
  All rank comparisons are with the unchanged original R.
status: proved
tier: 0
depends_on: []
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T23:39:47Z
---

# Redundancy of a single endpoint-clock edit

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_proof|_proof]]: Integer negative anchors exclude even edits and give an exact odd-only donor price for every paying odd insertion or deletion.

[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence/_index|evidence/]]: Exact finite canonical clock-edit checks, valuation fixtures and literal changed-map controls for insertion/deletion redundancy.

***

The [self-contained proof](_proof.md) is author-recorded at tier 0.
An insertion or deletion of a single endpoint letter cannot supply a paying
source beyond the stated odd-only donors. The donor meets at the original
common-prefix clock. For an incoming insertion, this can be the original
merger clock itself; no strictly earlier-clock conclusion is asserted there.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|The word-surgery research route uses this result to delimit unequal-clock repairs by one letter]].

## Evidence

The [local evidence](evidence/_index.md) checks a bounded collection of
positive originals, both paying directions, the remaining valuation algebra,
and literal changed-map controls. Run
`uv run --no-sync python wiki/theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/evidence/main.py`.
The same checks run under `python -O`; all failures use explicit guards.
The unbounded conclusion uses the written proof. No independent review or
formal verification is claimed.

## Roadmap

The stated single-letter insertion/deletion result has no remaining proof
obligation. Multiple clock edits, replacement of a whole block, and sources
with arbitrary unrelated words remain outside its scope. The linked research
route retains those broader source questions. This claim gives no universal
supplier or convergence assertion.
