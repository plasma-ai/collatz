---
name: theory/wall/format/L175_windowed_format_infeasibility/_proof
title: L175 -- proof
desc: |
  Proof of L175: the strict-DAG potential and its depth perturbation
  (slot slack >= 1 everywhere), the conjugate tail-domination
  certificate covering all q >= 21/20, negation conjugacy for the
  mirror gauge, the 4-subinterval worst-corner certificate chain
  covering [100663/10^5, 21/20], and the consequences (two-sided
  gamma(C1=0), unconditional (B), separation from the published K-L
  value).
tags: []
sources: []
created: 2026-07-23T23:08:07Z
updated: 2026-10-07T19:28:35Z
---

# L175 -- proof

***

**Theorem.** Let T_q be the C1 = 0 windowed level-3 operator of
[[theory/wall/format/L160_windowed_format_recomputation/_index|L160]] on
nonnegative vectors over U27 = (Z/27)^x, in either sign gauge:
(T_q u)(a) = sum over p < 40 with 2^p a live of q^-(64p - 37) times
min of u over the lift trio of the child class of 2^p a. For every
q >= 100663/10^5 there is no nonzero nonnegative u with T_q u >= u
componentwise, in both gauges.

The proof splits the range at Q0 = 21/20: a potential argument kills
all q >= Q0 at once (Lemmas 1-2), a finite chain of worst-corner
certificates kills the compact remainder [100663/10^5, 21/20]
(Lemma 4), and negation conjugacy (Lemma 3) transports everything to
the mirror gauge.

## Lemma 1 (strict-DAG potential perturbation)

Define the integer potential beta on U27 at eps = +1 by beta = 0
except beta(2) = beta(8) = beta(11) = beta(20) = -37,
beta(13) = beta(22) = -10, beta(17) = beta(26) = -74; at eps = -1
take the mirror beta_-(a) = beta_+(-a). Call (a, p) a *slot* when
2^p a is live (p < 40), with *trio* the child's lift set, and say
beta satisfies the slot inequality at (a, p) when beta(a) <= max
over the trio minus a of beta(t) + (64p - 37). (Excluding a itself
from the max is what breaks the self-lift loops; it is sound in
Lemma 2 because a minimum over the full trio is at most the minimum
over the trio minus a.)

Direct enumeration of all 240 slots per gauge gives: zero
violations, and exactly 8 tight slots per gauge -- the six live
rows' p = 0 slots plus (13, 1) and (22, 1) at +1, their negation
mirrors at -1. Every maximizer of a tight slot drops strictly in the
depth grading d (d = 0 on the twelve zero-potential classes, 1 on
{2, 8, 11, 20}, 2 on {13, 22, 17, 26}; at +1: 17 and 26 feed
{2, 8, 11, 20}, which feed depth-0 classes; 13 feeds 8; 22 feeds
{2, 11, 20}), so the tight graph is acyclic.

Perturb by depth: beta' = beta - d, with values -38 on
{2, 8, 11, 20}, -12 on {13, 22}, -76 on {17, 26}, 0 elsewhere
(mirrored at -1). Then **every slot has slack >= 1 for beta'**. On a
formerly tight slot the left side drops by d(a) while the right side
drops by the depth of some maximizer, which is <= d(a) - 1, so the
slack becomes >= 1; on a formerly slack slot the perturbation moves
the inequality by at most max d = 2, below the minimum nonzero
original slack. Concretely, by enumeration: on the 24 slots per
gauge with p <= 3 the minimum slack is exactly 1, attained exactly
at the 8 formerly tight slots; for p >= 4 the slack is at least
min beta' + 64p - 37 - max beta' >= -76 + 256 - 37 = 143.

## Lemma 2 (tail domination: all q >= 21/20)

Fix a gauge and let v_q(a) = q^-beta'(a). For a slot (a, p) write
s(a, p) = max over the trio minus a of beta'(t) + 64p - 37 -
beta'(a); Lemma 1 gives s(a, p) >= 1. Since the minimum of v_q over
the full trio is at most its minimum over the trio minus a, which is
q^-(max over trio minus a of beta'),

(T_q v_q)(a) <= v_q(a) * R_a(q), where R_a(q) = sum over live slots
p < 8 of q^-s(a, p) + q^-399 / (1 - q^-64).

The tail term dominates the p >= 8 slots because s(a, p) >=
-76 + 64p - 37 - 0 = 64p - 113 >= 399 there, and the geometric sum
over p >= 8 of q^-(64p - 113) is exactly q^-399 / (1 - q^-64). Every
exponent in R_a is >= 1, so each R_a is strictly decreasing in
q > 1. Exact rational evaluation at Q0 = 21/20 gives R_a(21/20) < 1
on all 18 rows in both gauges (worst ratio in (0.9641, 0.9642));
hence R_a(q) < 1 for ALL q >= 21/20.

Now suppose 0 <= u with T_q u >= u, u not zero, for some q >= 21/20.
Since v_q > 0, the ratio M = max over a of u(a)/v_q(a) is finite and
positive, and with c = max over a of R_a(q) < 1, iterating u <= T_q u
<= T_q (M v_q) <= c M v_q and again u <= T_q^n u <= c^n M v_q -> 0
forces u = 0 -- contradiction. (T_q is monotone and positively
homogeneous, which is all the iteration uses.) The conjugation by
v_q is the step that defeats the two-scale obstruction: it restores
a q-monotone certificate where raw weight monotonicity fails.

## Lemma 3 (negation conjugacy: the mirror gauge)

Four table facts, each by direct enumeration on U27: the live sets
negate (live(-1) = -live(+1) mod 27); the child classes negate
(child9(-a, -1) = -child9(a, +1) mod 9); the lift trios negate mod
27 (the trio of -b is the negation of the trio of b); and doubling
commutes with negation. Consequently (T_q^-eps u)(a) =
(T_q^eps (u o neg))(-a): every slot of one gauge is a slot of the
other with the same weight, and minima transport because trios map
onto trios. So u is feasible at (q, -eps) iff u o neg is feasible at
(q, eps), and every certificate above transfers verbatim under
beta_- = beta_+ o neg, w_- = w_+ o neg, sigma_-(a) =
-sigma_+(-a) mod 27. The theorem is sign-blind -- the ceiling is a
wall datum, not a sign datum.

## Lemma 4 (worst-corner certificates: [100663/10^5, 21/20])

Partition [100663/10^5, 21/20] into 4 consecutive exact-rational
subintervals with endpoints 100663/10^5, 25167/25000 (= 1.00668),
3149/3125 (= 1.00768), 12721/12500 (= 1.01768), 21/20 (adjacency and
nondegeneracy checked exactly). On a subinterval [ql, qh] define the
*corner operator* T-hat from T_q by three dominations, each valid
for every q in [ql, qh]: the p = 0 weight q^37 (exponent -37, the
only negative exponent in the window, hence increasing in q) is
evaluated at qh; the p >= 1 weights q^-(64p - 37) (positive
exponents, decreasing in q) are evaluated at ql; the truncated
p >= 40 tail is dominated by the exact geometric closed form at ql
applied to the vector maximum; and the trio minimum is replaced by a
frozen one-lift selection sigma, whose value dominates the minimum
from above. Thus T-hat dominates T_q entrywise on the subinterval.

For each subinterval a frozen positive integer vector w (found by
float power iteration offline; committed as integer literals)
satisfies the STRICT reverse inequality (T-hat w)(a) < w(a) on all
18 rows, verified in exact rational arithmetic. If some nonzero
u >= 0 had T_q u >= u for q in [ql, qh], the same ratio iteration as
in Lemma 2 with v = w and c = max over a of (T-hat w)(a)/w(a) < 1
would force u = 0. The mirror gauge is verified with the transported
w_-, sigma_- of Lemma 3. The union of the four subintervals covers
[100663/10^5, 21/20]; with Lemma 2 covering [21/20, infinity), the
theorem follows. (The certificate chain is one construction among
many; any partition whose corner certificates verify strictly proves
the same statement.)

## Consequences

**(i) Two-sided gamma(C1=0).** L160 exhibits exact feasibility at
q = 100662/10^5 in both gauges, so sup{feasible q} is in
[100662, 100663]/10^5 and gamma(C1=0) = 64 log2(sup q) lies in
[64 log2(100662/10^5), 64 log2(100663/10^5)] which is contained in
[0.6092, 0.6102]: the bigint certificates are 100662^640000 >=
2^6092 (10^5)^640000 for the floor and 2^6101 (10^5)^640000 <=
100663^640000 <= 2^6102 (10^5)^640000 for the ceiling (the digit
0.6102 is four-place exact).

**(ii) Unconditional additive-budget price.** L160's price
inequality (B) >= 64 log2(100662/100488) >= 0.1597 was proved
pin-to-pin; the upper endpoint 64 log2(100663/100477) lies in
(0.1707, 0.1708), and this theorem makes the ceiling side
unconditional: (B) is two-sided in [0.1597, 0.1708].

**(iii) Separation from the published K-L value.** The published
Krasikov-Lagarias untruncated level-3 value gamma_3 = 0.6112620 is
literature data (the k = 3 entry of Krasikov-Lagarias Table 2,
quoted as printed to seven decimal places; nothing about it is
certified here). Against it, the certified
ceiling gives a separation of at least 0.6112620 - 0.6102 =
0.0010620 >= 0.001062, by pure arithmetic on the quoted constant:
the C1 = 0 control does not reach the untruncated level-3 value. A
tree-internal certified version of this separation is the dormant
door of this claim.

## What would kill this proof

A feasible vector at any q >= 100663/10^5 in either gauge kills the
theorem outright. A negative-slack slot for beta' (in particular any
slot with p >= 4 violating the constant-143 floor), a corner
certificate row failing its strict inequality on re-verification, or
a gap in the subinterval chain would each kill the proof while
leaving the statement open. A feasible vector strictly between
100662/10^5 and 100663/10^5 would move L160's bracket, not this
theorem.
