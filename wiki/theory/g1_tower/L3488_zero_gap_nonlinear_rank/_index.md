---
name: theory/g1_tower/L3488_zero_gap_nonlinear_rank
title: Zero gaps certify nonlinear finite-jet rank
desc: |
  A finite zero gap gives an explicit quadratic rank certificate; unbounded word gaps supply every fixed-degree weighted Smith stop.
tags: []
sources: []
id: L3488
statement: |
  Let f=sum c_n q^n in the formal power series ring over Q, L>=1, s>3L, c_s!=0, and
  c_(s-3L)=...=c_(s-1)=0. If A1,A2,B in Q[q] have degree<=L and
  A2 f^2+A1 f-B=O(q^(2s+L+1)), then A1=A2=B=0.
  Thus the quadratic residual matrix has full column rank 2L+2 through
  J=2s+L. For any odd integer p>=3, its restriction A2=(p q-2)C,
  deg C<L, has rank 2L+1.
  For integral f, its weighted rows reach a complete finite dyadic row
  module by extending that jet to max(J,kappa-1), with kappa its largest
  dyadic Smith exponent. Every parity word with unbounded finite odd runs
  ending in even steps supplies these jets at every fixed L; in particular
  so does H1 with finite checkpoint depths. More generally a formal series
  with infinitely many nonzero coefficients and arbitrarily long zero
  intervals is not D-finite and is transcendental over Q(q). For fixed
  D,L, the residual columns of q^i f^j, 0<=i<=L and 1<=j<=D, therefore
  reach full column rank at a finite jet.
  These are formal-series statements, not arithmetic-value exclusions.
status: proved
tier: 0
depends_on:
  - L3485
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Zero gaps certify nonlinear finite-jet rank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_proof|_proof]]: Complete author-recorded argument with its hypotheses and scope.

***

The [[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_proof|proof establishes the stated clauses]] at author-recorded tier 0. No independent review or Lean proof is claimed.

This supplies the finite-rank hypothesis of L3485 on H1, including the signed optimizer. It does not assert a canonical image at every exact-window cutoff. The explicit non-word control in the proof has positive coefficients, long gaps, bounded real partial sums and 2-adic seed 2; the parity-word prefix rule remains essential.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|signed-value research argument locates this result in the whole-target sketch]]. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/_index|re-runnable exact evidence checks the declared finite domains and controls]]. Finite computations do not replace the general proof or establish a cofinal H1 gain.

**Verification record.** The statement and proof are author-recorded. The linked checker reconstructs the finite examples with integer and rational arithmetic; it confers no independent verification tier.

## Roadmap

The stated quadratic rank certificate and fixed-degree weighted Smith stop on H1 are closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a cofinal H1 primitive-height gain in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|the signed-values sketch]] remains open.
