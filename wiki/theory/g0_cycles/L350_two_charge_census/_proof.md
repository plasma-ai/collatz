---
name: theory/g0_cycles/L350_two_charge_census/_proof
title: 'L350: proof'
desc: |
  Proof of L350 (two-charge census identity): the closure algebra of
  two-charge chains and the boundary split of the carry sum, parity
  and nonvanishing, the gcd-normalization lemma, and the explicit
  bijection in both directions between statistic pairs and census
  tuples, with the same-sign positivity corollary.
tags: []
sources: []
created: 2026-07-24T12:50:00Z
updated: 2026-10-07T20:45:47Z
---

# L350: proof

***

## 0. Setup

**Words and carry sums.** A word of the cell (K, A) is a sequence
w = (a_1, ..., a_K) of positive integers with a_1 + ... + a_K = A;
write c_j = a_1 + ... + a_j (c_0 = 0) and

    S(w) = sum_{j=0}^{K-1} 3^{K-1-j} 2^{c_j}

(the carry-sum numerator; the rho of
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] in the letters of the
exact dynamics). The ensemble of the cell has C(A-1, K-1) members.

**The corner cell and its split determinant.** At (K, A) = (13, 21)
the cell determinant is the prime

    p = 2^21 - 3^13 = 502829,

and the doubled cell (26, 42) has determinant

    Delta2 = 2^42 - 3^26 = (2^21 - 3^13)(2^21 + 3^13) = p q,
    q = 2^21 + 3^13 = 3691475 = 5^2 * 149 * 991,

with gcd(p, q) = 1 and gcd(q, 6) = 1.

**The pair statistic.** For c in Z/p,

    T(c) = #{(w1, w2) in ensemble^2 : S(w2) == c S(w1) (mod p)}.

**Two-charge chains.** Fix odd coprime charges (alpha, beta) with
p not dividing alpha beta, and a denominator d' | q. A **closed
balanced two-charge chain at the doubled cell**, presented at phase
0, is a sequence z_1, z_2, ..., z_{2K+1} = z_1 of odd nonzero
integers with

    z_{i+1} = (3 z_i + gamma_i d') / 2^{a_i},
    a_i = v_2(3 z_i + gamma_i d'),

charge word gamma = alpha^K beta^K read from z_1, halving word
u = (a_1, ..., a_{2K}) in the doubled cell (sum a_i = 2A), and the
**balanced cut** c_K = A: the halving splits evenly at the charge
boundary. The census counts (z_1, d') tuples with gcd(z_1, d') = 1.
(The balanced cut is part of the definition and is load-bearing:
dropping it strictly enlarges the count — realized in the evidence.
An underlying cyclic orbit with alpha = beta contributes one tuple
per balanced cut; with alpha != beta the charge boundary at z_1 is
unique.)

**Theorem (two-charge census identity).** With the riders above,

    T(-alpha/beta mod p) = #{census tuples (z_1, d')},

via the explicit bijection of secs. 3–4. Every T-multiplier of the
form -alpha/beta (all odd multipliers prime to p arise this way) is
therefore an enumerable cycle census. Positive-charge censuses are
all-positive and negative-charge censuses all-negative (sec. 5).

## 1. Closure algebra and the boundary split

Unroll the chain over its 2K steps: multiplying the step relations
through by the cofactor powers of 2 and 3 and summing telescopes to

    2^{sum a_i} z_1 = 3^{2K} z_1 + d' C(u, gamma),
    C(u, gamma) = sum_{j=0}^{2K-1} gamma_{j+1} 3^{2K-1-j} 2^{c_j},

so a closed chain at the doubled cell satisfies

    z_1 Delta2 = d' C(u, gamma).                                (1)

Split the sum at the charge boundary j = K. With the balanced cut
c_K = A, the two halves w1 = (a_1..a_K) and w2 = (a_{K+1}..a_{2K})
both lie in the cell (K, A), and factoring 3^K from the first block
and 2^{c_K} = 2^A from the second,

    C(u, gamma) = alpha 3^K S(w1) + beta 2^A S(w2).             (2)

Reduce mod p using 2^A == 3^K (mod p):

    C == 3^K (alpha S(w1) + beta S(w2)) (mod p),

and since p does not divide 3 or beta,

    p | C  <=>  S(w2) == (-alpha/beta) S(w1) (mod p).           (3)

Both riders are load-bearing here: p !| beta is what lets beta be
inverted, and p !| alpha keeps the multiplier -alpha/beta nonzero,
so the degenerate statistic T(0) never enters.

## 2. Parity and nonvanishing

In C(u, gamma) the j = 0 term is gamma_1 3^{2K-1} 2^0 — odd; every
j >= 1 term carries 2^{c_j} with c_j >= 1 — even. So C(u, gamma) is
odd, in particular nonzero, and the same holds for every cyclic
rotation of the pair (u, gamma). Along a chain, 3 z_i + gamma_i d'
is even (odd plus odd) and nonzero, since it equals
2^{a_i} z_{i+1} with z_{i+1} odd and nonzero (the chain's
definition; in sec. 3, where the chain is built, it equals
2^{a_1} zeta_2 with zeta_2 odd by the oddness of the rotated carry
sum), so a_i >= 1 is automatic and every element is odd.

## 3. Pair to chain

Let (w1, w2) be a statistic pair: S(w2) == (-alpha/beta) S(w1)
(mod p). Set u = w1 w2 — a word of the doubled cell with balanced
cut by construction — and C = C(u, gamma) per (2); p | C by (3).

**Normalization.** Put g = gcd(q, C), d' = q / g,
z_1 = C / (p g). Since p | C, g | C, and gcd(p, g) = 1, the integer
z_1 is well defined, and it is odd because C is odd and p, g are
odd. Moreover gcd(z_1, d') = 1: if a prime r divided both, then
r | q and r !| p, so v_r(C) >= v_r(g) + 1, which forces
v_r(g) = min(v_r(q), v_r(C)) = v_r(q) — contradicting
r | d' = q / g. By construction z_1 p q = C d', i.e. (1) holds.

**The dynamics regenerate the word.** The carry sum obeys the
rotation identity

    2^{a_1} C(sigma(u, gamma)) = 3 C(u, gamma) + gamma_1 Delta2,  (4)

(re-index the rotated sum; the boundary term j = 2K - 1 turns into
gamma_1 2^{2A} and the identity assembles from 2^{2A} - 3^{2K} =
Delta2). Define zeta_2 = d' C(sigma(u, gamma)) / Delta2. From (4),
p | C(sigma(u, gamma)) and g | C(sigma(u, gamma)) (both p and g
divide C and Delta2, and 2 is invertible mod each), so zeta_2 =
C(sigma(u, gamma))/(p g) is an integer, odd by sec. 2. Dividing (4)
by Delta2 and multiplying by d':

    2^{a_1} zeta_2 = 3 z_1 + gamma_1 d',

and since zeta_2 is odd, a_1 = v_2(3 z_1 + gamma_1 d') exactly: the
actual chain dynamics from (z_1, d') take the step prescribed by the
word and land on z_2 = zeta_2. Induction around the cycle
regenerates all of u and closes the chain (after 2K steps the carry
sum returns to C(u, gamma), hence the trajectory to z_1). So
(z_1, d') is a census tuple.

**Injectivity.** The dynamics from (z_1, d') are deterministic, so
the tuple determines its halving word u, and the pair is recovered
by cutting u at the (fixed) boundary K. Distinct pairs give distinct
concatenations, hence distinct tuples.

## 4. Chain to pair

Let (z_1, d') be a census tuple with word u. By secs. 1–2 it
satisfies (1), its letters are positive, and the balanced cut puts
both halves w1, w2 in the cell (K, A) with (2). Since
p | d' C(u, gamma) and p !| d' (as d' | q, gcd(p, q) = 1), (3)
makes (w1, w2) a statistic pair.

**Roundtrip.** It remains to check the normalization of sec. 3
recovers (z_1, d'). Write g = q/d'; from (1),
C = C(u, gamma) = z_1 p g. For a prime r | q (so r !| p): if
r | d', then r !| z_1, so v_r(C) = v_r(g) <= v_r(q); if r !| d',
then v_r(g) = v_r(q) <= v_r(C). Either way
min(v_r(q), v_r(C)) = v_r(g), so gcd(q, C) = g and the
normalization returns d' = q/g and z_1 = C/(p g). The two maps are
mutually inverse. QED.

*Remark (chain-uniform lowest terms).* For a prime r | d' (so
r != 2, 3), the step relation gives r | z_i iff r | z_{i+1}, so
gcd(z_i, d') = 1 at one element propagates to all: the phase-0
normalization is a property of the chain, not of the cut.

## 5. Same-sign positivity

For alpha, beta > 0 every term of C(sigma^i(u, gamma)) is positive,
so every rotated carry sum is positive, and by the rotated (1) every
element z_i = d' C(sigma^{i-1}(u, gamma))/Delta2 > 0 (Delta2 > 0).
Positive-charge censuses therefore consist of all-positive chains —
a +1-side statement. For alpha, beta < 0 every term is negative and
the same argument gives every z_i < 0: negative-charge censuses
consist of all-negative chains. Mixed-sign censuses genuinely
realize elements of both signs (exhibited in the evidence).

## 6. The realized census at the corner cell

Over the full ensemble (125970 words), the seven statistic values of
record; the evidence realizes T(-1), T(3) and T(-13/3) as chain
censuses through the bijection (the independent window scan runs
only at the toy cells below):

    T(-1)  = 34264    (charges (1,1); all-positive)
    T(1)   = 152482   (charges (1,-1))
    T(-3)  = 30101
    T(3)   = 30618    (charges (3,-1); both signs realized)
    T(-9)  = 27900
    T(9)   = 26952
    T(-13/3 mod p) = 35461   (charges (13,3); all-positive)

with the (1,1) census holding, at three of the twelve divisors of
q, 8 tuples at d' = 149 (one cyclic orbit cut at its 8 balanced
phases), 32 at d' = 991, and 27102 at d' = q; the other 7122
tuples lie at the remaining divisors. At the toy cells (5,8) and (5,9) the
census equals the bijection image as a set, exhaustively, at all 44
menu charge pairs; at (5,9) with charges (13,3) the census is 23
with per-d' breakdown {5: 1, 151: 5, 755: 17}.
