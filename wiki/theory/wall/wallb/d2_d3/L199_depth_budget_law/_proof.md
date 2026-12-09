---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof
desc: |
  Proof of L199: the window bijection by induction on k, the budget
  consequence in its guaranteed-membership form with the sharp
  boundary illustrated by the anchor class, the zero-budget horizon
  corollary for every-class families with the single-class family
  {K_n} past the boundary, and the deep-ender theorem with the
  committed census.
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|..]]

***

Map convention: T(n) = (3n+1)/2 for odd n, n/2 for even n; q = 3.

## Lemma (the window bijection)

For every k, d >= 0 the map

Phi_{k,d} : x mod 2^(k+d) |-> (parity word of the k-window from x,
T^k(x) mod 2^d)

is a bijection Z/2^(k+d) -> {0,1}^k x Z/2^d.

*Proof by induction on k.* For k = 0 the map is the identity on
Z/2^d. For the step, split Z/2^(k+d) by the parity of x (the first
letter). On the even classes T(x) = x/2 maps the 2^(k+d-1) classes
{x even mod 2^(k+d)} bijectively onto Z/2^(k+d-1) (division by 2 is
an isomorphism of the even residues onto all residues one level
down). On the odd classes T(x) = (3x+1)/2 is likewise a bijection of
the 2^(k+d-1) odd classes onto Z/2^(k+d-1): multiplication by 3 is a
unit mod any power of two, and the +1 shift and halving carry odd
residues mod 2^(k+d) to all residues mod 2^(k+d-1) bijectively. In
both branches the first letter is determined by the class and the
remaining data (length-(k-1) word of T(x), T^(k-1)(T(x)) mod 2^d) is
a bijective image of T(x) mod 2^(k+d-1) by the induction hypothesis.
Assembling the two branches gives distinct first letters, and each
branch contributes a full copy of {0,1}^(k-1) x Z/2^d; the union is
{0,1}^k x Z/2^d, hit exactly once. Both sides have cardinality
2^(k+d), so injectivity, surjectivity, and the counting argument
coincide. The machine instances at (k, d) in
{(6, 4), (10, 6), (12, 4)} enumerate all 2^(k+d) classes and count
distinct (word, endpoint) pairs — counting makes distinctness
equivalent to bijectivity. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## Consequence (the budget)

By the lemma, prescribing a fixed length-k parity word together with
an endpoint congruence mod 2^d selects exactly one residue class mod
2^(k+d): word and endpoint congruence are worth exactly k + d bits
of the start, no more and no fewer.

A single class mod 2^(k+d) meets the dyadic block [2^(n-1), 2^n)
(which has 2^(n-1) consecutive members) for EVERY n exactly when the
modulus is at most the block length at every scale of interest, i.e.
k + d <= n - 1: below the boundary the class meets the block in
exactly 2^(n-1-(k+d)) members; above it (k + d > n - 1) the modulus
exceeds the block length, so the class meets the block in at most
one member, present exactly when the class's least residue lies in
[2^(n-1), 2^n) — the class alone decides it.

The boundary form matters. The anchor class
C_n = {x == 2^n - 1 mod 2^n} guarantees the word 1^(n-1) and an odd
endpoint — k + d = (n-1) + 1 = n, one past the boundary — and holds
exactly one member of [2^(n-1), 2^n), namely 2^n - 1, at every
scale. The mod 2^(n+e) variant of the same class pins the word
1^(n-1) plus an endpoint congruence mod 2^(e+1) (along the all-odd
word, 2^(n-1) x_{n-1} = 3^(n-1) x_0 + cp with cp fixed by the class,
so a lift by 2^(n+e) moves the endpoint by 3^(n-1) 2^(e+1)), making
the excess (k + d) - (n - 1) = e + 1 arbitrarily large while the one
member per scale persists. So the correct law is the
guaranteed-membership criterion above, not "no members beyond the
boundary": stated the wrong way it would forbid the very anchor
family on which the horizon alpha-forcing rows (L301) stand.

## Corollary (the horizon)

Under s1 with c = 1 the scheduled window at scale n is
k0 = floor(log2 x) = n - 1 for every x in [2^(n-1), 2^n).

*Every-class families have zero depth budget.* Let a class have
modulus 2^M with M <= n - 1, so that it meets the block. It contains
2^(n-M) classes mod 2^n. By the lemma at (k, d) = (n - 1, 1) these
carry distinct pairs (length-(n-1) word, endpoint parity), while
only 2^(n-1-M) words of length n - 1 extend the class's M-letter
prefix. So both endpoint parities occur among its members, and the
class does not force horizon endpoint depth nu2(T^{k0}(x) + 1) >= 1
on all its members.

*A single class past the boundary forces growing depth.* Let
x_n in [2^(n-1), 2^n) have horizon endpoint depth d_n >= 1, and let
K_n be its class mod 2^((n-1)+d_n). By the lemma at
(k, d) = (n - 1, d_n), every member of K_n has the (n-1)-letter word
of x_n and an endpoint == -1 mod 2^(d_n), so depth at least d_n,
uniformly over all its members: K_n class-guarantees them. Since
x_n < 2^n <= 2^((n-1)+d_n), x_n is the least residue of K_n and its
only block member. The anchor C_n is the case d_n = 1,
x_n = 2^n - 1. With x_n of maximum horizon depth, the deep-ender
theorem below makes d_n grow without bound, so the family {K_n}
realizes endpoint depth growing with the scale. When x_n is even,
every member of K_n is even and has the read
D_{x+1} = nu2(T^{k0}(x) + 1) >= d_n. Whether {K_n} or other
deep-ender families meet the remaining requirements of the
recession-reduction realization hypothesis (P7 of L167's proof: a
family of increment vectors realized by windows with arbitrarily
large starts) is not settled here, so whether the jump recession
directions +e_{x+1} and +e_x are realizable at c = 1 is open.
(Consumed by the door's verdicts: at c = 1 the window length is tied
to the scale itself, so no fixed increment vector is realized by any
class at arbitrarily large starts at all.)

For c < 1 the same computation leaves a budget of
n - 1 - k0 ~ n(1 - c) > 0 free bits beyond the word — precisely the
room in which L196's four families pin their non-{x, x+1} reads
constant and force their rows. For c > 1 even k0 alone exceeds the
budget; that side is
[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]].

## Deep-enders

*Theorem.* For every D >= 1 and every residue a mod 2^D there is a
start x0 such that, with j = floor(log2 x0), T^j(x0) == a mod 2^D.

*Proof.* Choose o with 3^o >= 2^(D+3). The interval
[5*3^o/4, 2*3^o) has length at least 6*2^D, so it holds three
consecutive members of the class a mod 2^D. These are distinct
mod 3, since 2^D is prime to 3, so one of them, y, is prime to 3.
Walk backward from v = y. Pick a0 in {0, 1} with
2^(a0) v == 2 mod 3. Multiplication by 4 permutes {1, 4, 7} mod 9,
so of a' in {a0, a0 + 2, a0 + 4} at most one gives
2^(a'+1) v == 1 mod 9; hence some a' <= 3 gives
w = (2^(a'+1) v - 1)/3 that is odd and prime to 3, with
T(w) = 2^(a') v, and a' halvings reach v. After o such steps the
walk has j steps and ends at a start x0 with T^j(x0) = y along a
word with o odd letters at positions p_1 < ... < p_o. The forward
identity is 2^j y = 3^o x0 + c with c = sum_r 3^(o-r) 2^(p_r) and
p_r <= j - 1 - (o - r), so each term of c/(3^o 2^j) is at most
3^(-r)/2 and 0 < c/(3^o 2^j) < 1/4. Then
x0/2^j = y/3^o - c/(3^o 2^j) lies in (1, 2), so floor(log2 x0) = j
and the c = 1 window from x0 is exactly the walk, ending at y. QED

Taking a = -1 gives horizon endpoint depth at least D; a = 0 gives
the x read nu2(T^j(x0)) >= D. Doubling keeps the horizon endpoint:
T(2x) = x and floor(log2 2x) = floor(log2 x) + 1. So the maximum
horizon endpoint depth M(n) over block n is nondecreasing, and with
o = floor((n-1)/4) and D = floor(o log2 3) - 3 the construction
gives M(n) >= floor(log2 3 * floor((n-1)/4)) - 3.

## Census

The exhaustive census over the full block [2^(n-1), 2^n) at n in {16,
18, 20} counts endpoint depths after k0 = n - 1 steps; at n = 18 the
histogram leads 65359, 33018, 16395 (exact-depth counts, near the
heuristic 2^(n-2-d) — a heuristic, not an exact count) and one member
reaches depth 15 = k0 - 2, the maximum at that scale. What deep-enders
and the family {K_n} give L167's recession reduction is the door of
this claim
([[research/wall/wallb/d2_d3/depth_budget_law_l199/doors/sporadic_deep_enders/_index|sporadic_deep_enders]]).
