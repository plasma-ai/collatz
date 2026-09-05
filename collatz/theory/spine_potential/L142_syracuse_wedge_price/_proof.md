---
name: theory/spine_potential/L142_syracuse_wedge_price/_proof
desc: |
  Proof of L142 (Syracuse wedge price): (i) by multiplying the
  block relations and clearing denominators from the L92 identity,
  (ii) and (iii) by one per-factor bound plus one strict integer
  certificate each, (iv) by composing the L112 charge inequality
  with the (ii) cap.
tags: []
sources: []
created: 2026-07-23T13:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L142_syracuse_wedge_price/_proof

[[theory/spine_potential/L142_syracuse_wedge_price/_index|..]]

***

Notation as on the claim page: a span has values x_0, ..., x_p
(relabeled), valuations v_0, ..., v_{p-1}, total halvings
e = sum v_j; off-base means x_j >= 3 for j < p; non-descending means
x_p >= x_0.

**(i) Cleared span identity.** One block is the integer relation
2^{v_j} x_{j+1} = a x_j + b. Multiply over j < p: the left side is
prod_{j<p} (2^{v_j} x_{j+1}) = 2^e prod_{1<=j<=p} x_j and the right
side is prod_{j<p} (a x_j + b). Multiply both sides by x_0; on the
left, x_0 prod_{1<=j<=p} x_j = x_p prod_{0<=j<p} x_j, giving

    2^e x_p prod_{j<p} x_j = x_0 prod_{j<p} (a x_j + b).

Every term is a positive integer and nothing is cancelled: this is
the renormalized product identity (i') of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] with
denominators cleared. QED (i).

**(ii) Quarter-bit deficit on (3, 1).** Each off-base factor obeys

    3 x_j + 1 <= 3 x_j (1 + 1/(3*3)) = (10/3) x_j,

with equality exactly at x_j = 3; the bound uses exactly x_j >= 3 for
j < p and nothing about x_p. Substituting into (i) and dividing by
the positive prod_{j<p} x_j:

    2^e x_p <= (10/3)^p x_0,

so 2^e <= (x_0 / x_p) (10/3)^p <= (10/3)^p by non-descent
(x_p >= x_0 > 0). Raise to the 4th power and clear denominators:
2^{4e} 3^{4p} <= 10^{4p}. The certificate

    10^4 = 10000 < 10368 = 3^4 * 2^7

gives 10^{4p} < (3^4 2^7)^p for every p >= 1 (p-th powers preserve
strict inequality of positive integers), so 2^{4e} 3^{4p} <
3^{4p} 2^{7p}; cancel 3^{4p}: 2^{4e} < 2^{7p}. Between powers of two
the exponents compare: 4e < 7p, i.e. 4e <= 7p - 1 in integers. The
deficit form: 2p - e >= 2p - (7p - 1)/4 = (p + 1)/4. Contrapositive:
if e >= 2p then 4e >= 8p > 7p - 1, incompatible with the display, so
an off-base span with e >= 2p cannot be non-descending: x_p < x_0
strictly. QED (ii).

**(iii) 5x+1 reversal.** Growth: from (i) with (a, b) = (5, 1), each
factor obeys 5 x_j + 1 > 5 x_j, so 2^e x_p prod x_j >
5^p x_0 prod x_j, i.e. 2^e x_p > 5^p x_0 -- no floor hypothesis is
needed. If e <= 2p then 4^p x_p >= 2^e x_p > 5^p x_0, the geometric
growth display; in particular x_p > x_0 since 4^p < 5^p. Ceiling:
off-base factors obey 5 x_j + 1 <= (16/3) x_j for x_j >= 3, so as in
(ii): 2^e <= (16/3)^p; square and clear: 2^{2e} 3^{2p} <= 16^{2p} <
(3^2 2^5)^p by the certificate 16^2 = 256 < 288 = 3^2 * 2^5; cancel
3^{2p}: 2e < 5p, i.e. 2e <= 5p - 1 between powers of two. The
evidence exhibits the realizing data on the 5x+1 orbit of 7: in its
first 400 blocks the orbit never returns below 7 (all spans
off-base), every up-to-natural span grows as displayed, and tens of
thousands of at/above-natural non-descending spans realize the
flipped regime -- non-descent at natural rate, forbidden on (3, 1) by
(ii), is inhabited on (5, 1). QED (iii).

**(iv) Composition with the episode budget.** The charge inequality
sum_i (d_i - r_i) <= e is
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] (iv)
verbatim: the episodes are block-disjoint inside the span, and the
halvings they consume are span halvings, so the episode-local
bookkeeping reads unchanged on the window (the charge leg is
window-safe; only the 2^e <= 4^p n_0 cap of L112 (iv) is
prefix-bound, and it is not used here). The cap side is (ii):
e <= (7p - 1)/4 on off-base non-descending spans. Chaining the two
gives sum_i (d_i - r_i) <= e <= (7p - 1)/4. The auto-kill sentence is
(iii) restated: a family shape satisfiable without (ii) or an
equivalent 6-specific input is satisfied by the (5, 1) data exhibited
in (iii), and divergence of the 5x+1 orbit of 7 is the believed
behavior such a family was meant to exclude. QED (iv).

**Why off-base is necessary.** At x = 1 the (3, 1) per-step factor is
(3*1 + 1)/1 = 4 = 2^2 exactly: the base block halves at exactly the
natural rate with no deficit (it is the trivial cycle), and
1 -> 1 -> ... is a non-descending span with e = 2p. The floor-3
hypothesis excludes exactly this; no positive odd value other than 1
lies below 3. The evidence carries the exhibit: the span (1, 1) with
v = 2 satisfies the identity, is non-descending at e = 2p, and fails
the (ii) display.
