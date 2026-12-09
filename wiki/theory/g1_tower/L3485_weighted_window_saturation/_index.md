---
name: theory/g1_tower/L3485_weighted_window_saturation
title: Finite-jet saturation of valuation-weighted quadratic windows
desc: |
  Coefficientwise dyadic congruences give an integral quadratic auxiliary
  image. A full-rank finite jet can certify its optimum over all precisions
  at a fixed degree. The remaining bound is an explicit directional cone
  quantity, not a consequence of precision growth.
tags: []
sources: []
id: L3485
statement: |
  Fix an odd p>=3, e in {1,-1}, an integer formal series f(q), q_0=2/p,
  and alpha=-e f(q_0).
  For L>=1 and T>=0 let Gamma_T be the image (e p^L A(q_0),p^L B(q_0))
  of all integer triples deg A,deg B<=L, deg C<=L-1 satisfying
  v2([q^n](A f+(p q-2)C f^2-B))+n>=T for every n.
  If 2^s is the dyadic gcd of its first-coordinate projection, then
  0<=s<=T and Gamma_T^odd=2^s Lambda_(T-s)(alpha). Its primitive
  positive-cone optimum is B_(T-s)(alpha), in the notation of L3483.
  For n>L let R_n=2^n times the row of coefficients at q^n of
  (q^i f)_(i=0..L), ((p q-2)q^i f^2)_(i=0..L-1).
  If the Z_2 row module through n=J has rank 2L+1 and largest Smith
  exponent kappa<=J+1, it is the entire infinite row module. For T>=kappa
  the odd-saturated images scale by 2^(T-kappa), so the cone optimum
  reaches its global maximum over T at kappa. Effective precision T-s
  is nondecreasing and stabilizes; the optimized bound is nondecreasing
  in L. These statements concern coefficientwise congruences, not all
  possible cancellations after evaluation or all auxiliary constructions.
status: proved
tier: 0
depends_on:
  - L3483
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Finite-jet saturation of valuation-weighted quadratic windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3485_weighted_window_saturation/_proof|_proof]]: An integral slack-variable kernel realizes every admissible triple.
The vertical freedom in B determines the canonical image, and a
finite Smith bound absorbs every future coefficient row.

***

The [proof](_proof.md) is author-recorded, tier 0. The
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|odd-saturation and cone theorem supplies the exact primitive interpretation of the image]].
No independent review or Lean proof is claimed.

The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/weighted_windows|weighted-window research note locates the missing H1 value estimate and records the certified finite optima]].
The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|re-runnable evidence reconstructs the congruence modules and the complete finite-jet certificates]].

The [[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_index|zero-gap theorem supplies the full-rank jet and finite Smith stop at every fixed degree on H1]].
The general theorem here remains conditional for arbitrary integral series;
rank-deficient series may have exact functional relations. Even unbounded
effective precision does not force the primitive bounds to grow: for a
fixed positive integer N, B_v(N)<=N and B_v(N) tends to N.

The stated conditional finite-jet theorem is complete. A cofinal estimate
using the tending-pd condition is open; this card claims no keystone standing.

**Verification record.** The complete conditional statement and proof are
author-recorded, using L3483 for the primitive cone interpretation and no
external value theorem. The exact finite jets and weighted modules are
reconstructed by the linked checker. Its finite domains do not independently
review the proof. The separate zero-gap proof, rather than those finite
tests, supplies availability on H1.

## Roadmap

The stated conditional finite-jet saturation theorem is closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal directional-cone value estimate under the tending-pd condition in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/weighted_windows|the weighted-window note]] remains open.
