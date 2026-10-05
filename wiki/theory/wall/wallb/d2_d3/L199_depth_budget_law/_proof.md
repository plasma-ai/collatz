---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof
desc: |
  Proof of L199: the window bijection by induction on k, the budget
  consequence in its guaranteed-membership form with the sharp
  boundary illustrated by the anchor class, the zero-budget horizon
  corollary killing class realization of the jump directions at
  c = 1, and the sporadic fence with the committed census.
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-07-24T21:55:27Z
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
equivalent to bijectivity.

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
one member — a sporadic member, present or absent according to where
the class representative happens to fall, never class-forced.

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
k0 = floor(log2 x) = n - 1 for every x in [2^(n-1), 2^n). A family
of the kind L167's realization step consumes — one residue class per
scale, members guaranteed at every scale, endpoint nu2-depth at
least d — needs its class to guarantee the full length-k0 word plus
d bits of endpoint congruence: k0 + d = (n - 1) + d <= n - 1 forces
d = 0. Class-guaranteed families have zero depth budget at the
horizon. In particular the jump recession directions +e_{x+1} and
+e_x — which acquire their growing D-read exactly from endpoint
depth growing with scale — are class-unrealizable at c = 1: the
recession-reduction realization hypothesis (P7 of L167's proof: a
family of increment vectors realized by windows with arbitrarily
large starts) provably fails for the class-family method at the
horizon schedule. (Stronger, and consumed by the door's
verdicts: at c = 1 the window length is tied to the scale itself, so
no fixed increment vector is realized by any class at arbitrarily
large starts at all.)

For c < 1 the same computation leaves a budget of
n - 1 - k0 ~ n(1 - c) > 0 free bits beyond the word — precisely the
room in which L196's four families pin their non-{x, x+1} reads
constant and force their rows. For c > 1 even k0 alone exceeds the
budget; that side is
[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]].

## Fence (what the law does not say)

The law kills class-GUARANTEED realization only. Sporadic deep-ending windows
exist: the exhaustive census over the full block [2^(n-1), 2^n) at n in {16, 18,
20} counts endpoint depths after k0 = n - 1 steps; at n = 18 the histogram leads
65359, 33018, 16395 (consistent with the 2^(n-1-d) heuristic — a heuristic, not
an exact count) and one member reaches depth 15 = k0 - 2. Whether deep-ending
horizon windows exist at unbounded scale is open, and a proof (for instance by
backward-tree counting in the Krasikov-Lagarias style) would re-arm the jump
directions sporadically — not as class families — against c = 1. That front, and
what re-arming would further require, is the door of this claim
([[research/wall/wallb/d2_d3/depth_budget_law_l199/doors/sporadic_deep_enders/_index|sporadic_deep_enders]]).
