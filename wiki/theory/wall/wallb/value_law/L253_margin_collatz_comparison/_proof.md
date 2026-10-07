---
name: theory/wall/wallb/value_law/L253_margin_collatz_comparison/_proof
title: Proof of L253 (margin-Collatz lemma + three-way comparison)
desc: |
  Proof of L253: the one-line loop iff, the pole-distance
  reading, the append law by margin-identity subtraction, the
  fixed-point and q = 3-only computations, the walked corner-family
  identities behind the depth identification, and the
  disjoint-support argument for ends-complementarity.
tags: []
sources: []
created: 2026-07-23T23:15:58Z
updated: 2026-10-07T20:09:41Z
---

# Proof of L253 (margin-Collatz lemma + three-way comparison)

***

Throughout, conventions as in the statement: M_{q,c} is the
full-extraction odd map v -> (q v + c)/2^{v_2(q v + c)}, chains are
realized backward INTO-1 chains v_0 -> ... -> v_r = 1 with
ORBIT-ordered words, E is the letter sum, and rho is defined by the
margin identity q^r v_0 = 2^E - c rho.

## (i) The margin-Collatz lemma

**Loop existence and letter.** A trailing single-letter self-loop at
the anchor is a backward step from 1 to 1: an odd letter-e preimage
(2^e - c)/q equal to 1. That equation reads 2^e = q + c, which has a
solution iff q + c is a power of 2, and then exactly one, e =
v_2(q + c) =: s. Hence the admitting sets: at c = -1, {q : q - 1 a
power of 2} = {3, 5, 9, 17, ...}; at c = +1, {q odd : q + 1 a power
of 2} = {2^e - 1 : e >= 2} = {3, 7, 15, 31, ...}. The criterion is a
pure 2-power condition, indifferent to primality: 15 = 2^4 - 1 is
admitting at c = +1 with loop letter 4. Uniqueness of the letter is
part of the display: 2^e = q + c pins e.

**Pole reading.** The map's affine fixed point (pole) is p_{q,c} =
-c/q. Then 1 - p_{q,c} = (q + c)/q with q odd, so |1 - p_{q,c}|_2 =
|q + c|_2 = 2^{-s}: the loop letter is the 2-adic distance from the
anchor 1 to the pole, read as an exponent.

**Append law.** Let v_0 -> ... -> v_r = 1 be realized with word W,
letter sum E, and constant rho, so q^r v_0 = 2^E - c rho. Composing
the steps v_{i+1} 2^{e_i} = q v_i + c gives the closed form
rho = sum_{i<r} q^{r-1-i} 2^{E_i}, E_i = e_0 + ... + e_{i-1}, which
never reads the last letter. Append any letter a at the anchor end.
If the extended word W a (r' = r + 1, E' = E + a) is realized at
all, from some start v_0' with q^{r+1} v_0' = 2^{E+a} - c rho', its
constant reads every letter of W and not a:

    rho' = sum_{i<=r} q^{r-i} 2^{E_i} = q rho + 2^E.

The letter a enters only through realization and the start v_0'
(at (3, +1) the word (2) extends with a = 8 from v_0' = 113, and
with a = 4 or 6 not at all). For the self-loop letter a = s the
extended chain v_0 -> ... -> v_r = 1 -> 1 is realized, since the
letter-s backward preimage of 1 is (2^s - c)/q = 1; its margin
identity is q^{r+1} v_0 = 2^{E+s} - c rho', and subtracting q times
the original identity gives rho' = q rho + c (2^s - q) 2^E, where
2^s = q + c gives c (2^s - q) = c * c = 1, hence

    rho' = q rho + 2^E,  v_0' = v_0.

**Margin transform and fixed point.** Write the margin form rho =
s_m 2^E - c q^r v_0 (on INTO-1 chains the anchored identity forces
s_m = c). Under the self-loop append, E increases by s and rho maps
as above, so the margin coefficient transforms by s_m' =
(q s_m + 1)/2^s. Since 2^s = q + c at every loop-admitting pair,
s_m = c gives s_m' = (q c + 1)/(q + c) = c (q + c)/(q + c) = c
(using c^2 = 1): the margin is a fixed point at EVERY loop-admitting
(q, c), and for exactly the same reason the transform at a
non-admitting pair has no integer fixed-point normalization at all
(2^s != q + c for every s).

**q = 3 identification.** The transform s -> (q s + 1)/2^{v_2(q+c)}
has multiplier q. It is the Collatz step (3s + 1)/2^k iff q = 3: at
(3, -1), s -> (3s + 1)/2 with E-shift 1; at (3, +1), s ->
(3s + 1)/4 with E-shift 2. At any other admitting modulus (5, 9, 17,
... at c = -1; 7, 15, 31, ... at c = +1) the multiplier differs from
3 and the map is not a Collatz step. Interpretive fence: on INTO-1
chains the margin is identically c, so this map is only ever
evaluated at its fixed point -- the identification is structural
naming, and no realized nontrivial margin orbit exists in this
scope.

**Ladder direction.** The append at letter s maps the realized
(r, E) chain set injectively into the realized (r + 1, E + s) set
with rho' = q rho + 2^E; taking minima,

    mu_c(r + 1, E + s) <= q mu_c(r, E) + 2^E

on every realized pair -- the injection direction. Equality (minima
preservation) is a census comparison, not a consequence of the
injection; at the stated fence it holds on 21 of 41 pairs (c = -1)
and 9 of 34 (c = +1). Its exact characterization is
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]].

## (ii) Depth identification (confirmed bilaterally)

The blocked-corner family of
[[theory/wall/chains/L233_congruence_skeleton_corner/_index|L233]] carries
two depth coordinates produced by independent machinery: the pairing
depth 2t of L233's pole-reflection law (v == +3^{-1} and v_0 ==
-3^{-1} mod 2^{2t}), and the offset-lattice depth k of
[[theory/wall/chains/L214_vr1_kill/_index|L214]]'s V8 lattice control
(offsets live on the lattice 3^r 2^k). These are the SAME
coordinate: the family's undercut gap is 608 - 527 = 81 = 3^4
against source spacing 2^{2t}, i.e. the gap 3^4 2^{2t} is exactly
ONE step of the offset lattice 3^r 2^k at (r, k) = (4, 2t). The
identification is exact and walked: the +1 partner word, ORBIT order
(2t, 1, 8, 26), is realized for every t >= 1 with

    rho = 527 * 2^{2t} + 27,
    81 v_0 = 2^{2t + 35} - 527 * 2^{2t} - 27,

machine-checked t = 1..12 in the evidence's full mode, t = 1..4
quick (and the t-generic formulas are one-line inductions on the
walk). Both readings consume the same regularity
skeleton; what the lattice chart records as the offset's SIGN, the
pairing chart records as the pole-reflection DIRECTION. One datum,
two charts -- neither side carries residue content the other lacks.

## (iii) Ends-complementarity

The two letter reads sit at opposite ends of the word and are
completions in opposite directions.

The last-letter reduction of
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] reads the
anchor-adjacent letter (orbit-LAST, first walk letter) only through
2^{e_last} mod 3^r: realization verdicts are invariant under
e_last -> e_last + 2 3^{r-1} (order of 2 mod 3^r), and rho never
reads e_last at all (the word polynomial is supported on the
proper prefix). This is a TARGET-anchored 3-adic read: it lives at
the anchor end and sees residues modulo powers of 3.

The corner pin of L233 (Theorem 1 there) reads the orbit-FIRST
letter through the source residue class: y_0 == v_0 mod 2^{2t} iff
e_0 >= 2t, by the coordinate identity of the backward walk. This is
a SOURCE-anchored 2-adic read: it lives at the far end and sees
residues modulo powers of 2.

Neither derives the other. The supports are disjoint -- one read is a function
of e_last alone, the other of e_0 alone, and on the corner family both letters
vary freely subject to their own constraints -- so no identity of the two
functionals exists to be derived; a formal separation model (exhibiting a family
where one read's verdict varies while the other is pinned) would upgrade this
disjointness to a theorem and is recorded as the
[[research/wall/wallb/value_law/margin_collatz_comparison_l253/doors/separation_model/_index|separation_model]]
door. What realization on the shared family actually does is COMPOSE the two
through word order: the source class fixes e_0's 2-adic floor, the target
residue fixes e_last's 3-adic class, and the word carries one into the other.
Program consequence: any single functional playing the wall's missing object
must be an order-coupled pair of anchored reads -- source-side 2-adic depth plus
target-side 3-adic residue. Neither end forces the other, so no single-ended
read suffices.

## Machine leg

`evidence/main.py` checks, in exact integer arithmetic: the loop-iff
census by direct backward search at every odd q <= 33, both signs,
with the admitting sets {3, 5, 9, 17, 33} (c = -1) and
{3, 7, 15, 31} (c = +1), composite 15 included; the append law rho' =
q rho + 2^E, v_0' = v_0 on walked appends at the loop-admitting
pairs with q in {3, 5, 7, 9, 15, 17}, including the repair witness
q = 5, c = -1, word (6) with rho' = 69; margin fixed points s = c at every admitting walked
pair and the q = 3-only Collatz-step forms; the corner-family walk
t = 1..12 full (t = 1..4 quick) with the pairing identities v_2(v + v_0) = 2t,
v_2(v_0 - v) = 1; the last-letter invariance sweep and the
prefix-supported word polynomial; and the ladder census 41/21
(c = -1), 34/9 (c = +1) at the stated fence.
