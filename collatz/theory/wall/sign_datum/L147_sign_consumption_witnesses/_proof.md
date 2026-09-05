---
name: theory/wall/sign_datum/L147_sign_consumption_witnesses/_proof
desc: |
  Proof of L147 (first consumption witnesses): (a) the window from
  the chain cocycle's side of 1; (b) the general-q failure chain
  with the root-parity refinement landscape; (c) the cycle side law
  from the orbit-affine form read around a cycle; (d) the
  consumption corollaries against L146's criterion, with the q = 7
  existence fence; (e) the padded footprint bounds with the
  exactness of the 3/2 pad.
tags: []
sources: []
created: 2026-07-23T20:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/sign_datum/L147_sign_consumption_witnesses/_proof

[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|..]]

***

Notation as on the claim page and in
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]: F = M_{q,c}, backward
chains (v_0, ..., v_r) with q v_{j+1} + c = 2^{sigma_j} v_j and
E = sum sigma_j; P_F = prod_{j=1..r} (1 + c/(q v_j)) the chain
cocycle; rho the orbit-affine channel magnitude.

**(a) Window.** L146 (P2) in cleared form: q^r v_r P_F = 2^E v_0.
For c = +1 every cocycle factor is 1 + 1/(q v_j) > 1 (v_j >= 1), so
P_F > 1, and v_r >= 1, whence

    2^E v_0 = q^r v_r P_F > q^r * 1 * 1 = q^r.

Taking log2 -- as the definitional restatement of the integer
inequality, per the alpha discipline -- gives E + log2 v_0 >
r alpha_q. No hypothesis on v_0's parity, on value distinctness, or
on floors entered. QED (a)

**(b) Window failure at every odd q >= 3.** Write q - 1 =
2^k m with k = v2(q-1) >= 1 (q - 1 is even) and m = oddpart(q-1)
odd. The pair (v_0, v_1) = (m, 1) is a backward M_{q,-1}-chain:
v_1 = 1 is odd and q*1 - 1 = q - 1 = 2^k m, so sigma_0 = k, E = k,
r = 1. The window fails on it: 2^E v_0 = 2^k m = q - 1 < q = q^r.
Instances: q = 3 gives (1, 1) with E = 1 (2 < 3); q = 5 gives (1, 1)
with E = 2 (4 < 5); q = 7 gives (3, 1) with E = 1 (6 < 7).

*Refinement landscape.* Any-root reading: (q - 1, 1) with
sigma_0 = 0 is also a backward chain (the root q - 1 is even; the
chain condition q*1 - 1 = 2^0 (q - 1) holds), its two values are
distinct (q - 1 != 1 for q >= 3), and 2^0 (q - 1) < q: a
distinct-valued violation at every odd q, so the distinct-value
refinement is dead family-wide when even roots are admitted.
Odd-root reading: all values odd forces every sigma_j >= 1 (for odd
v, qv + c is even). The family witness (m, 1) is distinct-valued iff
m != 1 iff q - 1 is not a 2-power; where it degenerates
(q = 2^k + 1: q = 3, 5, 9, 17, 33, ...) it is the cycle-riding pair
(1, 1) and witnesses nothing about distinct chains, and no odd-root
distinct-valued violation is known at any such q -- that openness is
the odd_root_refinement door, and the q = 7 instance (3, 1) settles
exactly the non-degenerate side. QED (b)

**(c) Cycle side law.** Let x_0 lie on an integral cycle of M_{q,c}
of length n. The cycle has r >= 1 odd steps (a cycle of pure
halvings would give x_0 = x_0 / 2^n < x_0) and E >= r halvings (for
odd x, qx + c is even, so each of the r odd steps is immediately
followed by a halving step, and distinct odd steps are followed by
distinct halvings; in particular E >= 1). Apply L146 (P3)
around the cycle from x_0: after the n steps,

    x_n = (q^r x_0 + c rho) / 2^E

with rho word-determined, c-free, and rho > 0 because r >= 1 (P3
positivity). x_n = x_0 clears to

    x_0 (2^E - q^r) = c rho.

Since rho > 0 and x_0 > 0, the left side is nonzero with
sign(2^E - q^r) = sign(c). (That 2^E = q^r is impossible is also
unique factorization, q odd >= 3; the CONTENT is the side
selection, which is exactly c.) Rotation note: rho depends on the
chosen starting point -- rotating the cycle word permutes the
summands of rho -- but its positivity, and therefore the sign
conclusion, do not. QED (c)

**(d) Consumption corollaries.** (1) and (2) are immediate readings
of (a)-(c) against L146's criterion (truth-value flip under the swap
at fixed q): W is true over M_{q,+1} by (a) and false over M_{q,-1}
by (b), at every odd q >= 3; S_cyc is true over M_{q,+1} by (c)
(every existing cycle sits on the plus side) and false over M_{3,-1}
and M_{5,-1} by exhibited cycles -- under M_{3,-1} the cycle (1, 2)
has r = 1, E = 1, 2 < 3; under M_{5,-1} the cycle (1, 4, 2) has
r = 1, E = 2, 4 < 5. The existence fence: S_cyc's falsity at a
given q requires an M_{q,-1}-cycle to exist; (c) constrains the side
of any cycle that exists but produces none. At q = 7 the r = 1 case
is provably empty: read (c)'s identity from the cycle's odd element
x_0 -- the word is one odd step followed by the E halvings, so the
P3 recursion gives rho = 2^0 = 1, and the identity is
x_0 (2^E - 7) = -1, i.e. x_0 (7 - 2^E) = 1, forcing x_0 = 1 and
2^E = 6 -- impossible. No M_{7,-1}-cycle is known at all
(bounded scans in the evidence find none), so the q = 7 flip is
UNWITNESSED and S_cyc's certified set stays {3, 5}. One witnessed q
suffices for "S_cyc consumes the datum"; general-q variance is
carried by W. (3) The located-consumer correspondences on the claim
page (cycle-equation admissibility deriving S_cyc's plus side; the
level-k engine keeping the window as un-consumed complement) are
recorded readings of committed texts, checkable against those pages;
they assert nothing beyond the location of the consuming steps.
QED (d)

**(e) Footprint bounds.** All v_j > w >= 1, so
x_j := 1/(q v_j) < 1/(qw) <= 1/3.

For c = +1: log2 P_F = sum_{j=1}^{r} log2(1 + x_j), each summand
positive and < log2(1 + 1/(qw)); sum over r factors.

For c = -1: |log2 P_F| = -log2 P_F = sum_{j=1}^{r} -log2(1 - x_j).
The per-factor bound is -log2(1 - x) <= (3/2) log2(1 + x) on
[0, 1/3], equivalently (1 + x)^3 (1 - x)^2 >= 1 there: the function
f(x) = (1 + x)^3 (1 - x)^2 has f(0) = 1, f(1/3) = 256/243 > 1, and
f'(x) = (1 + x)^2 (1 - x) (1 - 5x), so f increases on [0, 1/5] and
decreases on [1/5, 1/3], staying >= min(f(0), f(1/3)) = 1. Hence
each summand is <= (3/2) log2(1 + x_j) <= (3/2) log2(1 + 1/(qw)).
The cleared per-factor form the evidence checks is
(1 - x)^{-1} <= 1 + (3/2) x, which after multiplying by
(1 - x) > 0 reads x/2 >= (3/2) x^2, i.e. x <= 1/3 -- the pad
constant is exactly tied to the floor inventory qw >= 3. The filed
log form follows from the cleared form per factor:
log2(1/(1 - x)) <= log2(1 + (3/2) x) <= (3/2) log2(1 + x), the
second step because (1 + x)^3 - (1 + (3/2) x)^2 = x^3 + (3/4) x^2
>= 0. The pad is
necessary: at q = 3, v = 3, w = 3 - 10^{-4} (a real floor just
below the integer value), x = 1/9 and y = 1/(3w) give
(1 - x)(1 + y) < 1, so the unpadded per-factor bound
-log2(1 - x) <= log2(1 + y) fails, while (1 - x)(1 + (3/2) y) > 1.
Both displayed bounds -> 0 as w -> infinity at fixed r: r factors,
each O(1/(qw)). Remark grade, not load-bearing. QED (e)
