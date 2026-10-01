---
name: theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_proof
title: Proof of L439 (within-stratum anti-collision and the linear conductor)
desc: |
  Proof of L439: the halo-law specialization at a branch fixed
  point gives v2(C(V) - C(W)) = ell(V^inf, W^inf) within a
  stratum; a weight argument caps it at A - 2; a two-letter swap
  attains the cap; hence the conductor t*(A) = A - 1. Cross-stratum
  witness closes the scope.
tags: []
sources: []
created: 2026-07-23T22:51:00Z
updated: 2026-07-23T22:51:00Z
---

# Proof of L439 (within-stratum anti-collision and the linear conductor)

***

**Frame.** For d in {+1, -1} let T_d(n) = n/2 (n even),
(3n + d)/2 (n odd) on the 2-adic integers Z_2; W(y) is the parity
itinerary of y. For a branch word V in {0,1}^A with k ones:

    C(V) = SUM_i v_i 3^{sigma_i} 2^i   (sigma_i = #ones of V at indices > i),
    Delta(V) = 2^A - 3^k               (odd, hence a 2-adic unit),
    x_d(V) = d C(V) / Delta(V) in Z_2  (the depth-A branch fixed point).

Two facts are consumed from the proof of
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]] (its
_proof.md, self-contained there): the fixed-point itinerary
W(x_d(V)) = V^infinity, and the halo law (Lemma P2')

    v2( Delta(V) y - d C(V) ) = ell( W(y), V^infinity )   for all y in Z_2.

Note C(V) does not involve d; the sign below is a proof device and
cancels.

## 1. The valuation-agreement equality

**Claim.** For V != W in the same (A, k)-stratum:
v2(C(V) - C(W)) = ell(V^infinity, W^infinity).

*Proof.* Equal length and equal weight give
Delta(V) = Delta(W) =: Dl. Fix d = +1 and evaluate the halo law at
the branch fixed point y = x_d(W), whose defining property is
Dl x_d(W) = d C(W):

    v2( Dl x_d(W) - d C(V) ) = v2( d (C(W) - C(V)) ) = v2( C(V) - C(W) ),

since d is a unit; and the right side of the halo law is
ell(W(x_d(W)), V^infinity) = ell(W^infinity, V^infinity) by the
fixed-point itinerary. QED

For distinct equal-length words, ell(V^infinity, W^infinity) is the
first index at which the words V and W differ: both sequences have
period A, so they agree forever iff they agree on their first A
letters, and the first disagreement of the periodizations is the
first disagreement of the words.

## 2. The bound A - 2, and its attainment

**Bound.** If ell(V^infinity, W^infinity) >= A - 1 for same-stratum
V, W, then V and W agree in their first A - 1 letters; equal weight
k then forces the last letters to agree too (each equals k minus
the shared prefix weight), so V = W. Hence distinct same-stratum
words have ell <= A - 2.

**Attainment.** Fix any (A, k) with A >= 2 and 1 <= k <= A - 1.
Choose a prefix P of length A - 2 with k - 1 ones (possible:
0 <= k - 1 <= A - 2). Set V = P|01 and W = P|10 (letters at
positions A - 2 and A - 1). Both words have weight k; they agree
through position A - 3 and differ first at position A - 2, so
ell(V^infinity, W^infinity) = A - 2, and by section 1,
v2(C(V) - C(W)) = A - 2. QED

## 3. The conductor t*(A) = A - 1

By sections 1-2, distinct same-stratum words satisfy
v2(C(V) - C(W)) <= A - 2 < A - 1, so C(V) != C(W) mod 2^{A-1}:
C is injective modulo 2^{A-1} on every stratum. By the attainment
pair, C(V) == C(W) mod 2^{A-2} with V != W in every stratum with
1 <= k <= A - 1, so injectivity fails modulo 2^{A-2}. The least
uniformly separating modulus exponent is therefore exactly
t*(A) = A - 1 -- linear in A with constant 1, proved rather than
fitted.

(The degenerate strata k = 0 and k = A are singletons, where
injectivity is vacuous at every modulus; the conductor statement
quantifies over the non-degenerate strata.)

## 4. Cross-stratum scope fence

For equal-length words of *different* weights, Delta(V) != Delta(W)
and section 1's cancellation is unavailable; the equality itself
fails. Witness at A = 2: V = 10 (letters v_0 = 1, v_1 = 0) has
C(V) = 3^0 2^0 = 1; W = 11 has C(W) = 3^1 2^0 + 3^0 2^1 = 5. Then
v2(C(V) - C(W)) = v2(-4) = 2, while V and W first differ at index
1, so ell(V^infinity, W^infinity) = 1. Also the ceiling changes
character: ell = A - 1 is attained by unequal-weight pairs (the
same witness), which is why the A - 2 bound is a strictly
same-stratum fact. Nothing in this claim transports across strata.
