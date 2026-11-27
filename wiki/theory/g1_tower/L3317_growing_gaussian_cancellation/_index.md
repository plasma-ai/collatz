---
name: theory/g1_tower/L3317_growing_gaussian_cancellation
desc: |
  Growing Gaussian-binomial cancellation pays quadratic support with
  constant even gaps, including every fixed nonnegative original prefix.
tags: []
sources: []
id: L3317
statement: |
  Fix integers a,g>=1 and b>=0. Put p_j=a*j*(j+1)/2+b*j,
  s_j=a*j+b, c_j=(2^g-1)2^(g*j), and Phi=sum_(j>=0)c_j Z^p_j.
  Fix e,k>=0 and F in Z_{>=0}[Z] of degree at most k. Let
  f=F+2^e Z^k Phi and xi=2/3. For j>=2 set r=floor(5j/8),
  D=p_(j-1)+a*r*(r+1)/2, N=p_j+r*s_j, and
  B=sum_(h=0..r)(-2^g)^h Z^(h*s_j) [r choose h]_(Z^a),
  A=[B Phi]_(<=D), C=BF+2^e Z^k A. Then A,B are integral,
  deg B<=D, ord_Z(B Phi-A)=N, and the exact dyadic order of
  2^e xi^k(B Phi-A)(xi) is V=N+g*(j+r)+e+k.
  For the full coefficient price P at degree D+k of the graph
  (B,C), the limit of (V-log_2 P)/j^2 is
  a*(144-89*log_2(3))/128>a/80. Eventually B(xi),C(xi)>0.
  Consequently f_2(xi) is not a negative ordinary integer.
  This is a quadratic-support supplier, not an arbitrary-H1 theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:11:00Z
updated: 2026-10-28T02:22:23Z
---

# theory/g1_tower/L3317_growing_gaussian_cancellation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3317_growing_gaussian_cancellation/_proof|_proof]]: An exact Gaussian identity cancels a growing block of source groups,
while weighted norm convergence pays the original integer form.

[[theory/g1_tower/L3317_growing_gaussian_cancellation/evidence/_index|evidence/]]: Exact polynomial products, full prices, dyadic orders, perturbation
countertests and cyclic controls for growing Gaussian cancellation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
derives the cancellation identity, pays the entire coefficient graph,
and proves the infinite exclusion. The [evidence](evidence/_index.md)
checks exact finite instances and the boundary of the construction;
it is not independent verification.

The coefficients obey the literal identity
1+sum_(i<j)c_i=2^(gj). The reset depths s_j tend to infinity,
so these are specified literal formal H1 sources. The real radius
of Phi is one. The proof uses no implication from an arbitrary
actual H1 orbit to these much stronger support and clock hypotheses.

The [paid-row argument](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/row_repairs/_index.md)
uses this construction where a fixed number of cancellations loses
quadratically. Here r grows proportionally to j, and N/D tends to
144/89, exceeding log_2(3). The weighted coefficient norm stays
bounded. This is a contact of order D; it does not use the
exceptional-contact hypothesis of
[[theory/g1_tower/L3313_exceptional_contact_exclusion/_index|L3313]].

The theorem complements
[[theory/g1_tower/L3316_binary_perturbed_clock/_index|L3316's critical-clock construction]]:
it treats a constant even gap and exact quadratic support. Direct
Gaussian substitution on binary-perturbed support fails to cancel
the required terms. A reduced determinant repair also has negative
paid margins at the larger tested Thue instances. These are exact
failures of those constructions, not of the full integral source.

**Controls and integrality.** All forms are evaluated at the one
fixed positive integer Y with its complete prefix. Ordinary integer
divisibility and positivity supply the contradiction. At multiplier
five the analogous optimized leading saving is negative. With the
minus sign, positivity of both coordinates is lost. Exact cyclic
roots, including the seed-seven root, remain in the evidence; they
do not satisfy the theorem's source hypotheses. L527, L3002 and
L1467 remain open.

**How to verify.** Read the grouping by l=i+h in the proof, its
degree bounds for l<r, and the exact order of the first surviving
tail group. Run `uv run --no-sync python` followed by
`wiki/theory/g1_tower/L3317_growing_gaussian_cancellation/evidence/main.py`.

## Roadmap

The quadratic family is excluded at author standing. A growing-order
supplier for nonperiodic support perturbations or unrestricted
literal clocks still needs a paid construction and nonvanishing.
