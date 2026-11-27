---
name: theory/g1_tower/L3752_shifted_character_consumer
desc: Shifted multiplicative orbit graphs have bounded cofinal logarithmic mass exactly for bounded orbits; their block residual keeps every even-step and terminal cost.
tags: []
sources: []
id: L3752
statement: |
  Let a>=3 be odd, c in {-1,1}, and x_t be one positive integer orbit
  of T(x)=x/2 for even x and (a x+c)/2 for odd x. Assume
  y_t=x_t+c/(a-2)>0 for all t. On the product of the time circle and
  all prime circles let chi be the multiplicative character of positive
  rationals. For N>=1 put Z_N=sum_(t<N) s^t chi(y_t), w=s chi(a/2), A=1-w and
  R_N=A Z_N. The orbit is bounded if and only if integral log(1+|Z_N|^2)
  is bounded on a cofinal set of cuts; equivalently integral log(1+|R_N|^2)
  is so bounded. Their masses differ by at most log 4. Partition a prefix
  into B_N=1+#{t<N-1:x_t even} blocks starting at zero and after each
  internal even step, with starts tau_b and represented lengths L_b.
  Then R_N=sum_b s^(tau_b)chi(y_(tau_b))(1-w^(L_b)),
  ||A||_2^2+||R_N||_2^2=2+2B_N. Every analytic polynomial k(w) with
  k(0)=1 satisfies ||A k||_2^2+||k R_N||_2^2>=B_N+1, with no
  restriction on its degree. Boundedness has the complete periodic
  multiplier 1-s^p, of energy at most 2+2K+2p for preperiod K and period p.
status: proved
tier: 0
depends_on: [L3710]
created: 2026-10-28T19:54:03Z
updated: 2026-10-28T19:54:03Z
---

# theory/g1_tower/L3752_shifted_character_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3752_shifted_character_consumer/_proof|_proof]]: Exact block residuals, a countable-parameter integer-Hardy quotient, and even-arrival affine separation prove the boundedness criterion.

***

**Standing.** Author-recorded, tier zero. The proof is complete at this
standing and has not received independent review. It supplies a consumer,
not an H1 logarithmic-mass upper bound.

**Dependency role.**
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|L3710 supplies the integer-Laurent Hardy quotient lemma and its bounded-mass construction]],
including countably many prime parameters. The orbit argument establishing
the present consumer is given in the [proof](_proof.md).

The shifted domain excludes the signed fixed point x=1 for a=3,c=-1;
that point is already bounded. Both signed and quinary positive cycles
retain their periodic multipliers. A time-Hardy multiplier in this chart
is not automatically a polynomial in the original additive bidisk.

## Roadmap

The stated criterion and residual bounds have no remaining proof gap at
author standing. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|source-conditioned upper-bound attempt]]
must control growing full-character corrections under all levels of H1.
The lower bound for k(w) excludes only that scalar class, even though it
allows unbounded degree.
