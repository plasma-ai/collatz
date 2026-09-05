---
name: theory/wall/foundations/L110_deep_arrival_dictionary/_proof
desc: |
  Proof of L110 (deep-arrival dictionary): (i) by clearing the odd
  denominator; (ii) by induction along the segment with the exact
  carry bookkeeping; (iii) by combining (i) and (ii) with integer
  certificates for the wedge rates; (iv) deferred to L155, where the
  corrected sequence-level clause lives.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L110_deep_arrival_dictionary/_proof

[[theory/wall/foundations/L110_deep_arrival_dictionary/_index|..]]

***

Throughout, C is the charter map, n a positive integer, and
x = r/q a germ as fixed in the statement.

## (i) Depth-value lock

Clearing the denominator, n - x = (qn - r)/q with q odd, so
v_2(n - x) = v_2(qn - r). Since n != x, the integer qn - r is
nonzero and divisible by 2^d, hence |qn - r| >= 2^d.

(a) |qn - r| <= qn + |r| <= (q + |r|) n since n >= 1.

(b) With r = -P, P > 0: qn - r = qn + P > 0 is a positive multiple
of 2^d, so qn + P >= 2^d, i.e. n >= (2^d - P)/q.

(c) With r > 0 and n < r/q: 0 < r - qn = |qn - r| < r (as
qn >= q >= 1), so 2^d < r and d < log2 r. With n > r/q the arrival
is from above and 0 < qn - r < qn, so (a) applies. In every case a
FIXED germ admits no unbounded depth at bounded values: from below a
positive germ the depth is capped by the germ outright, and in the
remaining cases the cap (a) forces n >= 2^d/(q + |r|). QED (i).

## (ii) Exact transport

Induct along the segment, maintaining 2^E n_cur = 3^A n_t + R with
the running odd/even counts (A, E). Initially (A, E, R) = (0, 0, 0).
An even step halves the current value, multiplying the relation by 2
on the left: (A, E, R) -> (A, E + 1, R). An odd step maps m to
3m + 1; multiplying the relation by 3 and adding 2^E gives
2^E n_new = 3^{A+1} n_t + (3R + 2^E), i.e. the +1 enters carrying
the 2-power of the halvings already performed and is subsequently
tripled by each later odd step. Reading off the final R gives
exactly rho = sum over odd steps of 3^{(odds after)} 2^{(evens
before)}, and rho = 0 iff a = 0.

Bound: the i-th odd step (i = 1..a) contributes
3^{a - i} 2^{(evens before it)} <= 3^{a - i} 2^e, so rho <=
2^e (3^{a-1} + ... + 3 + 1) = 2^e (3^a - 1)/2, an integer. The
bound is attained at the all-evens-first extreme as a FORMAL
(a, e)-word; realized C-segments attain it only at a <= 1, since
an odd step lands on the even value 3m + 1, so realized words
never carry adjacent odd letters and cannot end in a block of
a >= 2 odds. Either way the cap stands over every C-path.

Read-off: dividing by 3^a 2^{-e} n_t, the ratio
n_{t'} / (3^a 2^{-e} n_t) = 1 + rho/(3^a n_t) lies in
[1, 1 + 2^{e-1}/n_t], using rho <= 2^{e-1} 3^a (weakening 3^a - 1
to 3^a); take log2. When n_t >= 2^{e-1} the error term is at most
log2 2 = 1. QED (ii).

## (iii) Ceilings and the wedge price

(a) By (i)(a) at t', 2^{d'} <= (q' + |r'|) n_{t'}; multiply by 2^e
and substitute the transport identity with its rho bound:
2^{d' + e} <= (q' + |r'|)(3^a n_t + 2^e (3^a - 1)/2).

(b) Apply (ii) on (0, t): 2^e n_t = 3^a n_0 + rho <= 3^a n_0 +
2^e 3^a / 2, so n_t <= 3^a n_0 (2^{-e} + 1/(2 n_0)) <=
3^a n_0 (1/2^e + 1/2) <= (3/2) 3^a n_0 for any e >= 0, n_0 >= 1.
Then (i)(a): 2^d <= (q + |r|) n_t <= (3/2) 3^{a(t)} (q + |r|) n_0,
i.e. 2^{d+1} <= 3^{a(t)+1} (q + |r|) n_0.

(c) Divide (a) by 2^e and take log2 under n_t >= 2^{e-1} as in
(ii)'s read-off; for the increment form substitute the saturation
hypothesis n_t <= s 2^d / q. The hypothesis cannot be dropped: the
one-sidedness witness in the evidence (a depth-1 arrival at value
2^50 + 1) has ~49 bits of cap slack, so no unsaturated increment
bound exists.

(d) The rate identity is algebra: a log2 3 - e =
(a + e)(beta log2 3 - (1 - beta)) at beta = a/(a + e), and at
beta = 1/3 the bracket is (log2 3 - 2)/3. Certificates:
3^8 = 6561 < 8192 = 2^13 gives log2 3 < 13/8, so
(log2 3 - 2)/3 < (13/8 - 2)/3 = -1/8. On the 5-side,
5^16 = 152587890625 > 34359738368 = 2^35 gives log2 5 > 35/16, so
(log2 5 - 2)/3 > (35/16 - 2)/3 = +1/16. The multiplicative form is
immediate: density <= 1/3 is e >= 2a, and then 3^a/2^e <=
3^a/4^a = (3/4)^a. The budget reading combines (c) with the rate:
along an inter-arrival span, stretches at density <= 1/3 contribute
drift <= -1/8 bit per step to the ceiling, so any realized depth
increment beyond the saturation and germ-constant terms must be
funded by above-threshold time inside the span. The
non-connector-forcing caveat is part of the claim: an episode at an
expanding germ is itself above-threshold time and self-funds the
ceiling, so the budget constrains the SPAN, never the connectors
individually. QED (iii).

## (iv) Deferred

The per-arrival read-out d = v_2(q n_t - r) and the per-germ floor
are (i) verbatim. The sequence-level collapse requires the
bounded-inventory hypothesis and is proved -- with the witness
family showing the hypothesis necessary -- as
[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]].
