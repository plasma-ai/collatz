---
name: theory/g1_tower/L12070_positive_polynomial_affine_ceiling
desc: "Every positive-coefficient polynomial certificate is within two bits per degree of the optimal positive affine source-class certificate."
tags: []
sources: []
id: L12070
statement: |
  Let q=2^K with K>=1 and rho odd, 0<rho<q. Define h=min(a+b) over positive integers a,b with a*rho+b=0 modulo q, and t=min max(p,s) over positive integers p,s with p=rho*s modulo q, without a coprimality restriction. Then q<=h*t<2q, and the supremum B1 of nu-log2 H over primitive positive affine integer polynomials on rho+qZ equals log2(q/h), where nu is the exact binary fixed-divisor exponent and H is coefficient L1 height. For every nonzero integer polynomial P of degree e>=1 with nonnegative coefficients, height H and binary fixed-divisor exponent nu on that class, (nu-log2 H)/e <= log2 t+v2(e!)/e < B1+2. These statements include fully primitive positive compressed-pencil determinants and impose no dimension or degree bound. [map: binary source-class polynomial certificates]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T02:20:51Z
---

# theory/g1_tower/L12070_positive_polynomial_affine_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_proof|_proof]]: Author proof of L12070.

***

The argument is author-recorded at tier 0. No independent verification, K classification, or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/_index|The research sketch]] states the application and exact remaining gap. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/evidence/_index|The portable evidence]] checks the finite controls and does not replace the universal argument.

## Roadmap

The stated result is complete at author standing. The remaining L527 supplier is an actual-word cofinal height estimate; this result supplies no such estimate.

**The two prices are minima over prefixes.** This remark is reported
from a working text. Its argument is given here in full, and no second
reader has checked it. In the statement, h and t are minima over pairs
of positive integers with no coprimality condition. For `1 <= r <= K`
let `H_-(r)` be the least `a + b` over the reduced negative rationals
`-b/a`, a odd, with `a rho + b = 0` modulo `2^r`, and `H_+(r)` the
least `max(p, s)` over the reduced positive rationals `p/s`, s odd,
with `p = rho s` modulo `2^r`. Then

    h = min over 0 <= d < K of 2^d H_-(K - d),        t = min over 0 <= d < K of 2^d H_+(K - d).

At a minimizing pair the gcd is a power `2^d` of 2, since an odd
common factor can be divided out. Here `d < K`, because the pairs
`(a, b) = (1, q - rho)` and `(p, s) = (rho, 1)` cost at most q. The
pair divided by `2^d` is reduced, both of its entries are odd, and it
satisfies the congruence modulo `2^(K-d)`. Conversely a reduced pair
at the precision `K - d`, times `2^d`, is a pair at the precision K.
So a small h gives a negative rational of small height that agrees
with the class on a prefix, and not on all K letters.

Example: `rho = 2^(K-1) - 1`, the class of the integers whose parity
word begins with `1^(K-1) 0`, for `K >= 3`. The pair `a = b = 2` gives
`h = 4`; its rational -1 agrees with the class modulo `2^(K-1)` only.
A reduced `-b/a` with a odd in the class has `b - a = 2^(K-1)` modulo
`2^K`, so `a + b >= 2^(K-1) + 2`. So there is no `delta > 0` such that
every word of K letters with at most `K/100` letters 0 has a reduced
negative rational follower of height at most `2^((1 - delta) K)`. The
working text has a second family of words, with exactly
`floor(K/100)` letters 0, for which it states the same; that family
is not rederived here.

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) defines its heights `h_+` and `h_-` by the same pairs, with no coprimality condition]].
Its clause (d) bounds an integer follower by any pair, reduced or not,
so the remark does not touch it. Its clause (e) has
`h_-(1^m 0 1^q) > 2^(q+1)`; at `q = 0` the value is 4, by the pair
above. The floor for a reduced follower of the whole word is its
clause (c): -1 and a second follower of `1^(K-1) 0` share exactly
`K - 1` first letters.
