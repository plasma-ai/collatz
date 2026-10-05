---
name: theory/wall/sign_datum/L176_tower_identity/_proof
title: Proof of L176 (tower identity)
desc: |
  Proof of L176 (tower identity): clause (i) by induction on the
  chain word via the fenced generation step, with the channel
  recursion R -> 2^s R + 3^r; clause (ii) by exact multiplication;
  the rho identification; the channel-determines-cuts refutation
  with the full witness ledger (exhibit N = 121, smaller witnesses
  N = 13 and N = 11, generation-1 degeneracy, c = -1 mirror with
  its scope caveat); and what is deliberately not proved.
tags: []
sources: []
created: 2026-07-23T21:07:18Z
updated: 2026-07-23T21:07:18Z
---

# Proof of L176 (tower identity)

***

Setting: the backward tree of M_{3,c} in the fenced generation-step
form of L159 Lemma 4. An odd node v has children the odd positive
integers v' = (2^s v - c)/3 with s >= 1; equivalently every realized
step satisfies 3 v' = 2^s v - c. A backward word w = (s_1, ..., s_r)
from root N names the chain N = v_0 -> v_1 -> ... -> v_r with step
letters s_j; E(w) = s_1 + ... + s_r; and

R(w) = sum_{i=1}^{r} 3^{i-1} 2^{s_{i+1} + ... + s_r},

the word-determined c-free channel value of L146 (P3) read along the
chain (the empty word has R = 0).

## 1. The identity

**Claim (i).** Along every realized chain, 3^r v_r = 2^{E(w)} N -
c R(w).

*Proof.* Induction on r. At r = 0 both sides are N. Assume
3^r v_r = 2^E N - c R with E = E(w), R = R(w) for the length-r
prefix w, and let the next letter be s. The realized step gives
3 v_{r+1} = 2^s v_r - c. Multiply by 3^r and substitute:

3^{r+1} v_{r+1} = 2^s (3^r v_r) - 3^r c = 2^{s+E} N - c (2^s R + 3^r).

It remains to identify 2^s R + 3^r = R(w') for the extended word
w' = (s_1, ..., s_r, s). Indeed each existing summand 3^{i-1}
2^{s_{i+1}+...+s_r} of R gains the new letter s in its suffix
exponent (becoming 3^{i-1} 2^{s_{i+1}+...+s_r+s}), which is the
2^s R term, and the new letter contributes the i = r + 1 summand
3^r 2^{empty} = 3^r. So R(w') = 2^s R(w) + 3^r, and the induction
closes. This recursion is also the per-generation increment ledger:
each step multiplies the standing tower by the new 2-power and adds
one new 3-power -- one new rescale and one new additive term per
generation, on the nose. QED (i)

**Claim (ii) (pullback).** For any i0, b0 >= 0, the pure depth-r
scale cut 2^{i0} v_r <= 3^{b0} N holds iff

2^{i0 + E(w)} N <= 3^{b0 + r} N + c 2^{i0} R(w).

*Proof.* Multiply the cut by the positive integer 3^r (an
equivalence over the integers) to get 2^{i0} 3^r v_r <=
3^{b0 + r} N, then substitute (i): 2^{i0} (2^E N - c R) <=
3^{b0 + r} N, i.e. the displayed inequality. Every quantity is an
integer and every manipulation is multiplication by a positive
constant or transposition of a term, so the equivalence is exact --
the pulled-back cut's additive tower is exactly c 2^{i0} R(w).
QED (ii)

Because (i) is proved for every r by induction, (ii) holds verbatim
at every depth; nothing about bounded b or bounded r is used. That
is the entire content of the leg-(ii) transport: the unbounded-depth
affine-cut family reads the same integer object at every depth it
reaches. Its own open transition-stability question is untouched
here.

## 2. The rho identification

R(w) as defined above is L146 P3's rho along the chain: P3's channel
is defined by the same recursion rho' = 2^s rho + 3^r with rho = 0
at the root, so the two agree by induction on the word -- and the
evidence leg re-derives both independently (closed sum vs recursion)
and checks them equal at every node of the swept trees, both signs.

## 3. The refutation (channel does not determine cuts)

The channel is scale-blind by construction: R(w) does not determine
E(w). The identity then manufactures witnesses: two words from one
root with equal R and different E end at values forced apart by
2-power factors the channel cannot see, and a scale cut fires on one
and not the other.

**Exhibit (N = 121, c = +1, depth 2).** The words (2,1) and (8,1)
are both realized: 121 -> 161 -> 107 and 121 -> 10325 -> 6883 (each
step odd, positive, integral -- checked by machine and by hand:
(4*121 - 1)/3 = 161, (2*161 - 1)/3 = 107, (256*121 - 1)/3 = 10325,
(2*10325 - 1)/3 = 6883). Both words have R = 2 + 3 = 5, so their
channel data agree as integers, a fortiori mod every 2^K. Their
child-scale cut ladders against the root thresholds 3^b * 121
differ at genuinely firing cuts: 107 sits inside the b = 0 window
(107 <= 121) while 6883 first enters at b = 4, and the full ladders
(entries max{i : 2^i v <= 3^b N}, b <= 4) are (0, 1, 3, 4, 6) vs
(-1, -1, -1, -1, 0) -- unequal, with firing entries on both sides.

**Robustness.** Suppose a faithful affine cut family induces a
filtration determined by the channel. Faithful affine families
contain the child-scale cuts, and passing to a refinement preserves
a transcript difference. The exhibit's two chains have equal channel
data but different child-scale transcripts, so no such determination
exists -- the refutation is of the whole class of faithful affine
filtrations at once, not of one coding. A normalization caveat is
owed and discharged: the cut family's own cut is stated against the
child's immediate scale rather than the root's, but the witness
values differ by a factor of 64 (and beyond 67 for the N = 13
witness),
far beyond any within-factor-3 renormalization, and the family's
transition analysis derives equal cut data from equal transcripts.

**Witness ledger (no minimality qualifier).** The exhibit is not
minimal, and the correct minimal-witness facts are fence-relative:

- N = 13, c = +1, same words (2,1)/(8,1): chains (17, 11) and
  (1109, 739), R = 5 = 5, ladders (0,1,3,4,6) vs (-1,-1,-1,-1,0),
  both sides firing; end-value ratio 739/11, between 67 and 68.
- N = 11, c = +1, words (1,2)/(7,2): chains (7, 9) and (469, 625),
  R = 7 = 7, both ladders firing. Under the fences c = +1, depth
  exactly 2, letter fence s <= 8, both-ladders-nonvacuous at
  b <= 4, this is the LEAST odd root -- the evidence leg sweeps all
  odd N < 200 and certifies emptiness below 11.
- Generation-1 degeneracy: R = 1 on every one-letter word, so at
  depth 1 the channel is constant across siblings and any pair with
  differing nonvacuous ladders witnesses scale-blindness trivially.
  The depth-2 witnesses above are the loaded ones: there the
  channel genuinely varies across words (R takes many values at
  depth 2) and still fails to determine the cut data.

**Mirror (c = -1).** The refutation is sigma-symmetric. Depth-1
witness at N = 5: words (2)/(4) give 7 and 27 ((4*5 + 1)/3 = 7,
(16*5 + 1)/3 = 27), R = 1 = 1, ladders differ at firing cuts. For a
units-only convention at depth 2, from N = 5 the words (2,3)/(8,3)
give chains (7, 19) and (427, 1139), all entries units, R = 11 = 11,
with one ladder firing -- the refutation stands under either
nonvacuity convention. Scope caveat, stated in the claim: these
mirror witnesses are checked against this page's generic-c identity
and explicit ladders only; the affine-cut family's own machinery is
proved at c = +1 and disclaims the 3n - 1 mirror, and nothing here
upgrades it.

## 4. What is deliberately not proved here

The converse inclusion (cuts determine the channel) is OPEN and is
not this page's claim: naive counterexamples fail through selector
collapse (pairs fooling the selector bits alone are separated by the
family's own budget growth) and scale saturation (pairs defeating
the grown budget exit the root scale and fall outside the pruned
window's carrier), so the honest question is window-interior; it is
recorded as a door on L159 with those two boundary demonstrations.
Legs (iii) and (iv) -- the valuation-ladder and increment-structure
identifications -- are candidate namings of the same integer object
in the other two languages, filed as conjectures on this page's
face_identifications door: the linkage through 2^E N - c R = 3^r v
makes the candidates precise, and nothing beyond the naming is
asserted.
