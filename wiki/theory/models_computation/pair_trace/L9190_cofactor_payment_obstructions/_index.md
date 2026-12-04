---
name: theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions
desc: "Actual guarded families refute determinant-only funding, linear prime escrow and a two-run descent payment."
tags: []
sources: []
id: L9190
statement: |
  On positive integer odd-shortcut paths use M=(3-2^a)x+1!=0 at a
  current valuation a, evaluating old and new centers at the same switch
  endpoint. No fixed nonnegative coefficients
  alpha,beta,gamma define V(M)=alpha*v2(M)+beta*v3(M)*log2(3)
  +gamma*log2(|M|/(2^v2(M)*3^v3(M))) that strictly decreases on
  every repeated valuation-1 step and has a uniformly bounded upward center
  switch cost depending only on the ordered valuation pair.
  Determinant-only incremental growth bounds by a fixed constant, initial
  word fuel, sum of log2 absolute nonzero switch determinants and reciprocal
  carry also fail on the actual U V^r family U=(2,1), V=(1,2).
  An actual growing valuation-1 run followed by the next full contracting
  valuation-2 run need not return below its financing source: the family
  y=(2^(h+2)-5)/3, h=8m+3, m>=0, ends at (3^h-1)/2 with unbounded ratio.
  These are failures of the stated payment classes, not refutations of
  arbitrary source-dependent or nonlinear history-sensitive potentials.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:16:18Z
---

# theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9190_cofactor_payment_obstructions/_proof|_proof]]: Complete argument and scope for L9190.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

The proof derives the affine identities and every witness directly.
The [[theory/models_computation/pair_trace/L9183_changing_center_resonance/_index|general changing-center interface in L9183 explains the related open cumulative payment]], but is not an additional premise of these explicit counterfamilies.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the full guards, exact identities and stated finite witnesses]].
Run its documented `main.py` from the repository root. Finite checks support
the algebraic interfaces; the proof supplies the infinite statements.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/_index|source-bank construction retains the unpaid cumulative cofactor term and the actual aggregate excursion alternative]].
No bound proving L529 is asserted.
