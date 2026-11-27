---
name: theory/g2_divergence/native_remainder/L9141_concave_clock_consumer
title: L9141 Concave zero clocks transport full-future depth
desc: A concave time comparison with bounded error transports bounded-depth pd returns, with a separate weighted-product condition for divergence.
tags: []
sources: []
id: L9141
statement: |
  Let z(t) and Z(t) be shifted shortcut orbits of fixed ordinary integers
  at least two, with zero positions U_k and V_k indexed from k=0. Define
  d(t)=v2(z(t)) and D(t)=sup_(r>=0)(3d(t+r)-2r), and similarly for Z.
  Suppose f:[0,infinity)->R is concave, f(0)=0, and every secant slope
  is in [a,b], where 0<a<=b<infinity. Suppose B>=0 and h in R satisfy
  |V_k-f(U_k)-h|<=B for every k. At any source pd time p of depth at
  most W, if A=ceil(f(p)+h-B)>=0, then D_Z(A)<=3bW+6B+5b.
  Hence cofinal source pd times of bounded depth give cofinal output
  pd times of depth at most floor((3bW+6B+5b+3)/3).
  In addition, put mu_z(t)=3^(O_z(t))/2^t, where O_z counts ones.
  If sup_k mu_z(U_k)*(3/2)^(f(U_k)-U_k)=infinity, then Z(t) tends to
  infinity. This extra condition follows if a>=1 and z diverges; it
  also follows if z has blocks 1101110 or 1110110 and a>=4/5.
status: proved
tier: 0
depends_on: [L9133, L9134]
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9141 Concave zero clocks transport full-future depth

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9141_concave_clock_consumer/_proof|_proof]]: A decreasing secant slope compares later one-runs with the elapsed time from a source pd anchor; exact zero counts give the separate growth identity.

***

**Dependency roles.**
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133 supplies unbounded ordinary record products]]
for the lower-slope-one growth specialization.
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_index|L9134 supplies the discounted-envelope crossing lemma]]
converting cofinal bounded envelopes to bounded-depth pd returns.

The [[theory/g2_divergence/native_remainder/L9141_concave_clock_consumer/_proof|proof]]
controls every output time after each anchor, including return interiors.
Concavity is a substantive condition: two-sided Lipschitz bounds alone
fail on the explicit growing formal words in the
[[research/g2_native_remainder/height_suppliers/controls|controls]].

**Standing.** Author-recorded, tier 0. No independent review or formal
verification. A clock for the actual ordinary remainder is a separate
open supplier, stated as
[[theory/g2_divergence/native_remainder/L9142_concave_height_budget/_index|L9142]].
The [[research/g2_native_remainder/height_suppliers/evidence/_index|finite evidence]]
tests rounding and whole-tail depth bounds on 81 formal words with
explicit infinite continuations. These words are not asserted ordinary.

## Roadmap

The conditional consumer has a complete author proof. Supply its clock
and, when the lower slope is below one, its weighted growth reserve on
one ordinary output. The binary arithmetic input $3^9>2^{14}$ supplies
growth at slope $4/5$, but no unrestricted-H2 clock is constructed here.
