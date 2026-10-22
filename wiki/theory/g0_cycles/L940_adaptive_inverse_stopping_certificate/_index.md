---
name: theory/g0_cycles/L940_adaptive_inverse_stopping_certificate
desc: |
  Bounded inverse stopping policies have a complete conditional
  cycle consumer. A full finite-height certificate at 86093441 has
  cost below 691/1000 and depth at most 106. Existence at every
  required positive integer remains open.
tags: []
sources: []
id: L940
statement: |
  Let T(x)=x/2 for even positive x and (3x+1)/2 for odd positive x,
  F={1,3,...,199999}, R_a(n)=(2^a n-1)/3 for a>=1 on its actual
  positive odd integral branches, and T_s f(n)=sum_a (3/2^a)^s f(R_a(n)).
  For s>1 and c>exp(s/600000), set J_0=0 on F and 1 elsewhere;
  set J_(k+1)=0 on F and min(1,c T_s J_k) elsewhere. For an integer
  H>=199999 define J^H by the same iteration, keeping its value 1
  at every positive odd n>H at every depth. (a) If every positive
  odd n outside F has some finite k with J_k(n)<1, then every
  positive periodic point of shortcut Collatz T is 1 or 2.
  (b) For each fixed n and k, J_k(n)<=J^H_k(n) and J^H_k(n)
  tends to J_k(n) as H tends to infinity. Thus a strict bounded
  stopping certificate at a fixed n exists if and only if one
  exists at some finite height H and depth k. (c) For s=3/2 and
  c=200001/200000, the price exceeds exp(s/600000) and
  J^(86093441000)_106(86093441)<691/1000.
status: proved
tier: 0
depends_on: [L933]
created: 2026-10-21T15:52:51Z
updated: 2026-10-21T15:52:51Z
---

# theory/g0_cycles/L940_adaptive_inverse_stopping_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_proof|_proof]]: A normalized positive vector on a hypothetical cycle prevents a
strict stopping certificate. Geometric tails make finite-height
approximation complete, and integer intervals certify the stated
positive root without a convergence assumption.

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence/_index|evidence/]]: Complete actual inverse enumeration below the stated height,
exact dyadic enclosures, full geometric boundary tails, and
small boundary tests for the finite stopping certificate.

***

**Standing.** Plasma AI author work at tier 0, without independent
verification. The bounded sums and conditional cycle consumer are
analytic. Part (c) uses the complete finite computation in this
claim's evidence, with integer enclosures and the full boundary tail.
The hypothesis of (a) is not proved.

**Dependency role.**
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933(f)
supplies finite entry of every member of F into one]]. It ensures
that a hypothetical nontrivial positive cycle is disjoint from $F$.
No arbitrary forward entry is assumed, and no Green-tail bound is
used in constructing these bounded policies.

**Significance.** A certificate may stop at different depths on
different branches, retaining every resulting leaf payment. The
criterion does not assert an all-time inverse rate. At matching
parameters, a sufficiently strong all-time rate implies it; the
converse does not hold for general positive kernels, as the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping|finite-arm
example]] shows. This makes the construction a separate sufficient
route to the cycle target, with its all-integer step still open.
It does not supply L908's particular fixed-geometric premise.

The hypothesis of (a) is at least as strong as L526. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping argument]] prices each edge by its size ratio, needs no
margin over the cycle condition, and gives stopping values at most
these. It proves certificates at every nonperiodic root, so its own
supplier is equivalent to L526; the hypothesis of (a) implies that
supplier and adds control of elapsed time.

The integer $86093441$ is also the expansion witness for the
different potential in
[[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_index|L938]].
Part (c) shows that this finite stopping construction passes that
specific positive-root test. It provides no uniform height, depth,
root-constant or strict-rate estimate.

**How to verify.** Read the [proof](_proof.md), then run
`uv run --no-sync python wiki/theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence/main.py`.
The computation has no input asset or cached result. It rebuilds
every reachable state below the specified height and includes all
larger children through the exact geometric tail. A cycle or an
exhausted cap causes failure, not a successful partial certificate.

## Roadmap

The conditional consumer and stated finite certificate are proved
at author standing. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|live
sketch]] still owes a certificate for every positive odd root
outside $F$. A fixed height factor is insufficient by the actual
spine argument in the linked stopping page. By the exact-price
comparison, that obligation contains L526 itself, and a positive
rational cycle with all values above $200000$ shows that it must use
integrality of the root.
