---
name: theory/g0_cycles/L2494_balanced_closure_stabilization
desc: >-
  L2494: balanced closure-column reduction terminates and its eventual dyadic period records the source denominator.
tags: []
sources: []
id: L2494
statement: >-
  Let K>=2, E be positive integers with D=2^E-3^K>0. Put
  T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i, p_i=2^epsilon_i,
  (Mx)_i=p_i*x_(i+1)-3*x_i cyclically. For nonzero integral f>=0,
  legal subtraction of columns M_j, keeping f>=0, terminates in a unique
  stable sigma(f) with 0<=sigma(f)_i<p_i. Its quotient is the greatest
  stable member of M^(-1)f+Z^K below M^(-1)f. If the common reduced
  denominator of M^(-1)f is q, the eventual orbit of f_t=sigma(2^t f)
  has exact period ord_q(2), with period one for q=1.
status: proved
tier: 0
lean: Collatz.L2494.claim
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/g0_cycles/L2494_balanced_closure_stabilization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2494_balanced_closure_stabilization/_proof|_proof]]: Argument and scope for L2494.

***

The [proof](_proof.md) gives the argument.

This operates on the same quotient at every edge, including the closing
edge. It requires no coprimality of K and E. In the application a
minimum-discrepancy rotation of a positive word gives
q_i=S_i-T_i>=0, f_i=2^q_i and x_i=2^q_i*y_i.
The theorem does not assert that a stable forcing returns to powers of two.

The integer class has a canonical fixed forcing
R_0=sigma(D*(p-1)). If gcd(K,E)>1, its neutral resultant vanishes.
These conclusions expose what eventual stabilization forgets about entry
from a literal unit source.

**Standing.** Author-recorded, tier 0; no independent review is claimed. The
declaration named in the `lean:` field, `Collatz.L2494.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

No mathematical gap remains in this stated result. The [[research/g0_cycles/shared_integer_values/balanced_returns/_index|whole-target sketch]] retains its open integer unit-entry supplier.
