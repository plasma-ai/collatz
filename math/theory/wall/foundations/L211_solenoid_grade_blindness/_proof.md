---
name: theory/wall/foundations/L211_solenoid_grade_blindness/_proof
title: Proof of L211 (solenoid-grade blindness)
desc: |
  Proof of L211 (solenoid-grade blindness): the telescoping orbit
  identity by induction on the word; the lattice membership and
  c-linearity of the additive term; the one-line blindness theorem
  in every diagonal-annihilated Z[1/6]-recipient with its two
  quantifiers (sign, realizedness); the degeneracy reading on
  integral orbits; and the sharp edge -- the mod-5^4 contrast and
  the congruence faces locating the sign in the annihilated
  coordinate c*rho_k/2^E.
tags: []
sources: []
created: 2026-07-23T21:55:00Z
updated: 2026-07-23T21:55:00Z
---

# Proof of L211 (solenoid-grade blindness)

***

Conventions as in the statement: Syracuse block form n_{t+1} =
(3 n_t + c)/2^(e_t), e_t = v_2(3 n_t + c), sign c in {+1, -1}; word
w = (e_0, ..., e_{k-1}), prefix sums E_0 = 0, E_i = e_0 + ... +
e_{i-1}, E = E_k; rho_k(w) = sum_{i=0}^{k-1} 3^(k-1-i) 2^(E_i);
q_k = 3^k/2^E. A free trajectory runs the affine steps
x -> (3x + c)/2^(e) along a prescribed word with no integrality or
realization hypothesis -- the letters need not be the 2-adic
valuations of anything.

## Lemma 1 (telescoping identity; both signs, every word)

For every k-step trajectory of the recursion -- realized integer
orbit or free rational trajectory, either sign --

n_k = q_k n_0 + c rho_k(w) / 2^E.

*Proof.* Induction on k. For k = 1: n_1 = (3 n_0 + c)/2^(e_0) =
(3/2^(e_0)) n_0 + c/2^(e_0), and rho_1 = 3^0 2^(E_0) = 1, E = e_0.
For the step, apply n_{k+1} = (3 n_k + c)/2^(e_k) to the induction
hypothesis. The multiplicative part becomes 3 q_k / 2^(e_k) =
3^(k+1)/2^(E_(k+1)) = q_(k+1). The additive part becomes
(3 c rho_k / 2^(E_k) + c)/2^(e_k) = c (3 rho_k + 2^(E_k)) /
2^(E_(k+1)), and

3 rho_k + 2^(E_k) = sum_{i=0}^{k-1} 3^(k-i) 2^(E_i) + 3^0 2^(E_k)
= rho_(k+1),

since the left sum is rho_(k+1)'s terms for i < k and the added
monomial is its i = k term. The induction never uses integrality of
any n_t, realizability of the word, or the sign of c: it is an
identity of affine maps composed along the word. QED

## Lemma 2 (the additive term is a lattice element, linear in c)

rho_k(w) is a positive integer that does not involve c. Hence at a
fixed word: (i) the additive term c rho_k/2^E is LINEAR in c -- its
c = -1 value is the exact negation of its c = +1 value; (ii) it lies
in Z[1/6], with pure 2-power denominator. Both statements are
word-level, with no realization hypothesis: rho_k is a sum of
products of powers of 3 and 2 determined by the letters alone. QED

## Theorem (solenoid-grade blindness)

Let A = M/Delta(Z[1/6]) with M a Z[1/6]-module carrying the maps
x -> 3x and x -> x/2 (canonical instance: the 6-solenoid Sigma_6 =
(R x Q_2 x Q_3)/Delta(Z[1/6])). Then for every word w, both signs c,
and every trajectory realized or free:

[n_k] = q_k [n_0] in A.

*Proof.* By Lemma 1, n_k - q_k n_0 = c rho_k/2^E, which by Lemma 2
lies in Z[1/6] -- diagonally embedded, hence zero in A. QED

The theorem carries two quantifiers simultaneously, and each is a
blindness reading:

- **Sign-blind.** The entire c-dependence of the orbit class sits in
  the annihilated additive term, so the class family {q_k [n_0]} is
  identical for 3n + 1 and 3n - 1. Both signs induce THE SAME
  per-letter linear dynamics on A (each letter acts by
  x -> 3x/2^(e), the c-term acting as the identity), so no A-stated
  conclusion can separate them.
- **Realization-blind.** The induction never used integrality, so a
  free rational trajectory along the same word has the same class
  family: solenoid-grade conclusions cannot distinguish a divergent
  realized orbit from a free multiplicative sequence, which exists
  unconditionally for every word.

Consequently a certificate whose conclusions are STATED in such a
recipient -- the compactified-dynamics grammars, potential-type and
rigidity-type -- derives identical conclusions for the two signs and
proves nothing sigma-variant whose statement lives in such a
recipient. This cannot be repaired inside the recipient: the failure
is the annihilation itself, not a weakness of any particular
certificate. Integer-side, value-grade inputs (integrality, floors,
endpoint values) are exactly the channel the annihilation does not
touch, and they are excluded from this claim.

## Degeneracy on integral orbits (the honest force)

Every integer -- indeed every element of Z[1/6] -- lies in the
annihilated diagonal, so on EVERY realized integer orbit [n_t] = 0
identically and the theorem's identity degenerates to 0 = q_k 0. The
claim's non-vacuous content is therefore (i) the grammar-level
force: both signs induce the same per-letter linear dynamics on
every admissible recipient, so no A-stated conclusion can separate
them on ANY input; and (ii) the identity at non-Z[1/6] points (the
free rational trajectories, where the classes are nonzero and still
sign-free). Solenoid-grade data on integer orbits is EMPTY data, not
nontrivial-but-equal data -- an argument routed through such a
recipient has not merely lost the sign, it has lost the orbit.

## The sharp edge (where the sign lives)

The kill is exact, not approximate. In a Z[1/6]-recipient WITHOUT
diagonal annihilation the sign face is visible and equals exactly
the lattice coordinate: mod 5^4 (where 2 and 3 are invertible and
nothing is annihilated), running both signs along a common word from
a common seed -- the realized leg realizes the word, the other leg
runs free, which Lemma 1 licenses -- the two endpoint classes differ
by exactly

(+1) rho_k 2^(-E) - (-1) rho_k 2^(-E) = 2 rho_k 2^(-E) (mod 5^4).

So the wall statement is constructive: **the object a sign-consuming
argument must read IS the annihilated coordinate c rho_k/2^E
itself** -- value-grade data. Two congruence faces of that
coordinate, both immediate from the margin identity 2^E n_k =
3^k n_0 + c rho_k read mod 3^k (where 3^k n_0 vanishes and
c^2 = 1):

- **General realized depth-k segments:** rho_k == c 2^E n_k mod 3^k
  -- the face carries the endpoint value n_k.
- **INTO-1 odd chains of depth r** (endpoint value 1, L185's
  vocabulary): rho == c 2^E mod 3^r -- the endpoint drops out and
  the mod-3^r face of the coordinate is the sign bit itself.

The INTO-1 scope of the second form is load-bearing, not cosmetic:
7 -> 11 -> 17 at c = +1 (word (1, 1), E = 2, k = 2) has rho_2 =
3 + 2 = 5, and the endpoint-free form fails -- c 2^E = 4 != 5 mod
9 -- while the n_k-form holds: c 2^E n_2 = 4 * 17 = 68 == 5 mod 9.

## Scope fences

- **Abelian-algebraic compactifications only.** The annihilation
  argument is categorical for recipients of the stated module form;
  a non-abelian or operator-algebraic home is unexplored -- the
  claim's open boundary, recorded as the dormant
  nonabelian_compactifications door, shared with L66's remark on the
  same boundary (cited, not claimed).
- **No claim about certificates not routed through a
  compactification.** Integer-side rigidity inputs and value-grade
  floor data are exactly the surviving channel.
- **The machine leg is finite-inventory corroboration of one-line
  algebra.** The proof is the induction above; the inventory (seeds,
  depths, letter ranges as documented on the evidence page) guards
  conventions -- letter order, prefix anchoring, sign placement --
  not truth.
- **Self-containment.** Lemma 1, Lemma 2, and the theorem's one-line
  proof are complete on this page; the L66 citation is context and
  attribution (the recipient stage and the coboundary reading), with
  no proof-chain load.
