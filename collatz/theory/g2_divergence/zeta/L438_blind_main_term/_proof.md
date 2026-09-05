---
name: theory/g2_divergence/zeta/L438_blind_main_term/_proof
desc: |
  Proof of L438: the depth-A composite law, the itinerary isometry
  (Lemma I), the halo law (Lemma P2'), and the prefix count that
  makes the main term 2^{A-j}, blind to y and to the sign d.
tags: []
sources: []
created: 2026-07-23T22:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/zeta/L438_blind_main_term/_proof

***

Conventions as in the claim statement: d in {+1, -1},
T_d(n) = n/2 (n even), (3n + d)/2 (n odd) on Z_2; W(y) is the parity
itinerary; for V in {0,1}^A with k ones, sigma_i = #ones of V at
indices > i, C(V) = SUM_i v_i 3^{sigma_i} 2^i, Delta(V) = 2^A - 3^k,
and x_d(V) = d C(V)/Delta(V) in Z_2 (Delta is odd, hence a unit).
ell(., .) is the agreement length of two parity sequences.

## 1. The composite law

**Lemma 0.** If x in Z_2 follows the branch word V for its first A
steps (the parity of T_d^i(x) is v_i for i < A), then

    T_d^A(x) = ( 3^k x + d C(V) ) / 2^A.

*Proof.* Induction on A. For A = 1: the even branch is x/2 with
k = 0, C = 0; the odd branch is (3x + d)/2 with k = 1,
C = v_0 3^{sigma_0} 2^0 = 1. For the step, write V = (v_0, V') with
V' of length A - 1 and k' = k - v_0 ones. Reindexing shows
sigma_i(V) for i >= 1 equals sigma_{i-1}(V'), whence
C(V) = 2 C(V') if v_0 = 0, and C(V) = 3^{k-1} + 2 C(V') if
v_0 = 1 (the i = 0 term is 3^{sigma_0} = 3^{k-1}). If v_0 = 0:
T_d^A(x) = (3^k (x/2) + d C(V'))/2^{A-1} = (3^k x + 2 d C(V'))/2^A.
If v_0 = 1:
T_d^A(x) = (3^{k-1} (3x + d)/2 + d C(V'))/2^{A-1}
= (3^k x + d (3^{k-1} + 2 C(V')))/2^A. Both match. QED.

## 2. The itinerary isometry

**Lemma I.** For all y, z in Z_2:
v2(y - z) = ell(W(y), W(z)), both sides infinite iff y = z.

*Proof.* If v2(y - z) = 0, then y and z have opposite parities and
the itineraries differ at letter 0: both sides are 0. If
v2(y - z) = s >= 1, then y and z have the same parity, take the same
branch, and

    T_d(y) - T_d(z) = (y - z)/2      (even branch)
    T_d(y) - T_d(z) = 3 (y - z)/2    (odd branch),

so v2 of the difference drops by exactly 1 either way (3 is a
unit). By induction the first s letters agree and
v2(T_d^s(y) - T_d^s(z)) = 0, so letter s differs:
ell(W(y), W(z)) = s. If y = z both sides are infinite; conversely
finite v2 forces a differing letter. QED.

## 3. The halo law

**Lemma P2'.** For every d, every V in {0,1}^A, every y in Z_2:

    v2( Delta(V) y - d C(V) ) = ell( W(y), V^infinity ).

*Proof.* By Lemma 0 the depth-A composite along V is the affine map
x -> (3^k x + d C(V))/2^A; its unique fixed point in Q_2 is
x_d(V) = d C(V)/(2^A - 3^k) = d C(V)/Delta(V), which lies in Z_2
because Delta is a 2-adic unit. Its parity: mod 2, C(V) == v_0 (the
i = 0 term v_0 3^{sigma_0} is the only possibly-odd term; every
i >= 1 term carries 2^i), and d, Delta are odd, so
x_d(V) == v_0 (mod 2): x_d(V) takes branch v_0. Then T_d(x_d(V)) is
the unique fixed point of the composite along the rotated word
sigma V = (v_1, ..., v_{A-1}, v_0), i.e. x_d(sigma V) -- applying
T_d commutes with following the rotated branch schedule. By
induction on the letters, W(x_d(V)) = V^infinity. Finally

    Delta(V) y - d C(V) = Delta(V) ( y - x_d(V) )

and v2(Delta) = 0, so the left side's valuation is
v2(y - x_d(V)) = ell(W(y), W(x_d(V))) = ell(W(y), V^infinity) by
Lemma I. QED.

## 4. The count

**Theorem (the claim).** For every d, y, A >= 1, 0 <= j <= A:

    #{ V in {0,1}^A : v2( Delta(V) y - d C(V) ) >= j } = 2^{A-j}.

*Proof.* By Lemma P2' the condition reads
ell(W(y), V^infinity) >= j, and since j <= A this says exactly: the
first j letters of V equal the first j letters of W(y). The
remaining A - j letters are free: exactly 2^{A-j} words. QED.

Every trace of y and of d has cancelled: y enters only through
which j-prefix is selected, never how many words carry it, and d
enters only through which itinerary W(y) is walked. The count is
blind. Where the sign *does* enter the lane's objects -- the
positivity bit of the atom side -- is the business of the sibling
claim L440 (the truncated explicit formula).
