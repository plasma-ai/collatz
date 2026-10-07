---
name: theory/wall/chains/L234_wall_datum_point/_proof
title: Proof of L234 (the wall datum is a point)
desc: |
  Proof of L234: the point mint; the coordinate lemmas (distance
  to the pole is the next letter, shell, pole separation forcing
  the letter flip, anchors); the four faces; the tower identity
  with the point = channel evaluation and the alternating-sign
  bridge; the calibration closed forms; the K1-K4 adjudication
  (selector blind, port depth zero, blind exit reconstruction)
  with the anchor-product second exhibit; twin transport; and the
  exact statement of what is not proved.
tags: []
sources: []
created: 2026-07-23T21:22:19Z
updated: 2026-10-07T21:55:11Z
---

# Proof of L234 (the wall datum is a point)

***

Conventions as in the statement: M_{q,c} is the block family on odd
integers, x -> (qx + c)/2^{e_{q,c}(x)} with e_{q,c}(x) = v_2(qx + c),
q odd >= 3, c in {+1, -1}. All congruences are exact integer
statements; v_2 is the 2-adic valuation, |.|_2 = 2^{-v_2}.

## 1. The point

q is odd, hence a 2-adic unit, so p_{q,c} := -c/q lies in Z_2. (The
same rational fails to be a 3-adic integer at q = 3; that pole face
belongs to the 3-adic chart and is not used anywhere below.) The four
instances p_{3,+1} = -1/3, p_{3,-1} = +1/3, p_{5,+1} = -1/5,
p_{5,-1} = +1/5 are pairwise distinct: their pairwise differences are
nonzero rationals with odd denominator, hence nonzero in Z_2.

## 2. Coordinate lemmas

**Lemma 2.1 (coordinate identity).** For every x in Z_2 and every
(q, c): v_2(x - p_{q,c}) = v_2(qx + c).

*Proof.* x - p_{q,c} = x + c/q = (qx + c)/q, and multiplication by
the unit q preserves v_2. QED

On odd x the right side is the next letter of x under M_{q,c}:
DISTANCE TO THE POLE IS THE NEXT LETTER. The identity itself holds
for all x in Z_2; only the dynamical reading needs x odd (the odd
step is not applied at even x).

**Lemma 2.2 (shell).** S_q := {odd x : v_2(qx + 1) = 1} is by Lemma
2.1 exactly the 1/2-sphere {x : |x - p_{q,+1}|_2 = 1/2} intersected
with the odd integers. At q = 3: v_2(3x + 1) = 1 iff 3x + 1 == 2
(mod 4) iff x == 3 (mod 4), so S_3 is the set of odd points of
3 + 4Z_2.

**Lemma 2.3 (pole separation).** |p_{q,+1} - p_{q,-1}|_2 = |2/q|_2 =
1/2 for every odd q. Consequently every x on S_q satisfies
|x - p_{q,-1}|_2 <= 1/4, i.e. e_{q,-1}(x) >= 2: the 1/2-shell of one
pole lies strictly inside the 1/4-ball of the other.

*Proof.* p_{q,+1} - p_{q,-1} = -2/q has valuation 1. In Z_2 (or Q_2)
two elements of equal valuation differ at strictly higher valuation —
the base-2 leading digit of both is 1 — so |x - p_{q,+1}|_2 = 1/2 =
|p_{q,+1} - p_{q,-1}|_2 forces |x - p_{q,-1}|_2 < 1/2, i.e. <= 1/4.
By Lemma 2.1, e_{q,-1}(x) >= 2. QED

This single geometric fact forces the letter flip e_{q,+1} = 1 vs
e_{q,-1} >= 2 on S_q at EVERY odd q, with no dynamics executed.

**Lemma 2.4 (anchors on the shell).** The climb anchors x =
2^t (2w + 1) - 1 with t >= 2 satisfy x + 1 == 0 (mod 4), hence x == 3
(mod 4), hence lie on S_3. The admission-bar anchor face is thereby a
statement at the fixed 1/2-shell of the point.

## 3. The four faces

All four present the same point; stated at (3, +1) (p = -1/3), they
transport to the twin by section 7.

**F1 (backward-pointwise displacement).** The odd backward step
u = (z - c)/q satisfies u - z/q = -c/q identically: each odd preimage
is displaced from the scaled parent by exactly the point. Per odd
backward step the charter map carries -1/3; the 3n - 1 twin carries
+1/3. (This is the P1 presentation of the datum equality L146, read
as geometry.)

**F2 (ray accumulation).** Pointwise: v_2(3u + 1) >= j iff
u == -1/3 (mod 2^j) — immediate from Lemma 2.1, since
v_2(u - (-1/3)) = v_2(3u + 1). The dynamical context is L29(iv)'s
degenerate-point criterion: along any positive orbit, the letters
v_2(3u + 1) of the odd terms are unbounded iff, by the pointwise
form, the odd terms accumulate 2-adically at the point -1/3, iff 0
lies in the omega-limit set. The face is stated in that context —
accumulation at the point is equivalent to unbounded letters; it is
not asserted for divergent orbits.

**F3 (closed-chain cocycle evaluation; scoped).** Specialize the
tower identity of Corollary 4.1 below to a closed chain (y_r = y_0):
(2^E - q^r) y_0 = c R(w). The cocycle numerator on a closed chain is
the word polynomial evaluated at the point (Corollary 4.1 gives
R(w) = q^{r-1} P_w(1/q)). This face enters only in this closed-chain
form.

**F4 (sigma-ray attractor).** The ray map sigma(x) = 4x + 1 has
sigma^N(x) = 4^N x + (4^N - 1)/3 (finite geometric sum), hence the
exact closed form

sigma^N(x) + 1/3 = 4^N (x + 1/3), i.e. v_2(sigma^N(x) + 1/3) = 2N +
v_2(x + 1/3).

Every sigma-ray converges 2-adically to -1/3 at the exact rate
4^{-N}. (One-line derivation; no cycle-equidistribution input is
used.)

## 4. Point = channel

**Corollary 4.1 (tower identity and evaluation).** Along any forward
orbit segment y_0 -> ... -> y_r of M_{q,c} with word
w = (e_0, ..., e_{r-1}), E = sum e_j:

q^r y_0 = 2^E y_r - c R(w), where R(w) = sum_{i=0}^{r-1} q^i 2^{S_i}
and S_i = e_0 + ... + e_{r-2-i} (S_{r-1} = 0). Moreover R(w) =
q^{r-1} P_w(1/q) with P_w(X) = sum_i 2^{S_i} X^{r-1-i}.

*Proof.* From 2^{e_j} y_{j+1} = q y_j + c, multiply the j-th relation
by q^{r-1-j} 2^{e_0 + ... + e_{j-1}} and sum over j = 0..r-1: the
left side telescopes to 2^E y_r - q^r y_0 plus the intermediate
cancellation, leaving 2^E y_r = q^r y_0 + c sum_j q^{r-1-j}
2^{e_0 + ... + e_{j-1}}. Reindexing i = r-1-j gives the stated R(w)
with prefix sums S_i. The evaluation identity is a term-by-term
rewrite: q^{r-1} P_w(1/q) = sum_i 2^{S_i} q^{r-1-(r-1-i)} =
sum_i q^i 2^{S_i} = R(w). An alternating-sign convention for the
same channel integer is P_w evaluated at -1/q times (-q)^{r-1} —
the substitution X -> -X; a variable change, not new content. QED

At q = 3 the prefix-sum formula for R(w) is precisely rho, the
sign-free margin integer: the channel integer that anchored
attainment arithmetic reads IS the word polynomial evaluated at the
point's magnitude. "A consuming mechanism must be built on the
channel" and "a consuming mechanism must read the point" are one
statement in two charts.

## 5. Calibration in point coordinates

Two closed forms tie the coordinate to the sign-deviation cell geography
that L50 records (its order arithmetic, clause (3), is proved there; its
cells, clause (2), are open) without any new claim on that data:

- **First-cell law.** For j = 1..6 the first deviation cell in
  column j sits at level l = ord_{2^j}(3) = 1, 2, 2, 4, 8, 16. In
  point coordinates ord_{2^j}(3) is the depth at which the 3-power
  multiplier phase closes mod 2^j — the tower's 3^l factor becomes
  invisible mod 2^j exactly there, which is when a +-1 boundary
  deviation can first appear.
- **Sigma-phase.** From F4's exact rate, the least N with
  |sigma^N(x) - p|_2 <= 2^{-j} is max(0, ceil((j - v_0)/2)) with
  v_0 = v_2(x + 1/3). The pair (|x + 1/3|_2, sigma-phase) is a
  lossless re-chart of (first letter, ray depth), by Lemma 2.1.

## 6. Adjudication: the selector is blind

The exhibit to price is the shell flip: on S_q, c = +1 has e = 1 and
ascent, c = -1 has e >= 2 and (at q = 3) descent; the first-exit
comparison flips sign.

**K1 (factorization of the flip predicate).** Over q in
{3, 5, 7, 9, 11, 13}: the letter flip [e_{q,+1} = 1 identically on
S_q, e_{q,-1} >= 2 identically] holds at every q — it is Lemma 2.3's
pole geometry, c-free given the separation datum. The order laws: a
letter-1 step ascends iff (qx + c)/2 > x iff (q - 2)x + c > 0 —
true under both signs for x >= 3, and at every odd q; "every
letter->=2 step descends" holds iff q < 4 (worst case e = 2:
(qx - 1)/4 < x iff (q - 4)x < 1), with e = 2 ascent witnesses at
every q >= 5. So the sharp two-sided flip [all-ascent at +1 AND
all-descent at -1] equals [q < 4], and the flip predicate factors
exactly as [c-free letter geometry] AND [q < 4 order arithmetic] AND
[definitional pole ownership] — the c-side selector ("which sign gets
e = 1") says only that the shell was DEFINED as the 1/2-sphere of
that sign's pole. Nothing irreducibly value-reading survives the
division. (The verdict class is the same as the definitionally-forced
sign channels of the chain frame — there the anchor is the orbit end,
here the chart center; cf. L216's last-letter parity law.)

**K2 (anchoring census).** Four anchorings: centered on p_{q,+1},
the flip as stated; centered on p_{q,-1} (the mirror shell
{odd x : v_2(qx - 1) = 1}), the MIRROR flip — for x > 1, c = -1 owns
e = 1 and ascent, c = +1 is forced to e >= 2 with universal descent
at q = 3 (x = 1 lies on the mirror shell at q = 3 and is the trivial
fixed point of both odd steps — a boundary fence, not an exception to
the law for x > 1); family-fixed anchoring (comparing across the
family with no map singled out) is bookkeeping — it flips under
relabeling alone and mentions no map; the conjugated anchoring (map
AND pole swapped together) is covariant — no flip, by section 7. The
flip survives at exactly the two point-fixed anchorings, as mirror
images of each other swapped by the twin involution, and dies at both
non-point anchorings. That is the signature of LOCALIZATION content:
the point's location is real; which pole one centers on is a choice.

**K3 (port depth zero).** Both legs of the flip are derivable with no
dynamics executed: the letter leg is the static congruence of Lemma
2.3 (v_2(qx + 1) = 1 forces v_2(qx - 1) >= 2), and the order leg is
the single rational comparison q vs 4 above. The fragment is (shell
congruences) + (one integer comparison).

**K4 (blind reconstruction of the exit).** The first-exit comparison
is reproducible without running the map. Write x + 1 = 2^v u, u odd,
v >= 2 (x on S_3). Under (3, +1), as long as the current value is on
the shell the letter is 1 and the step maps 2^k u' - 1 forms to
3 2^{k-1} u' - 1: after s = v - 1 in-shell steps the value is
3^s 2^{v-s} u - 1 == 1 (mod 4), off the shell — the exit value in
closed form, no iteration. It exceeds the entry since
3^{v-1} 2 u - 1 > 2^v u - 1 iff (3/2)^{v-1} > 1. Under (3, -1) the
first step already has letter >= 2 and descends (x > 1), so the
first exit is below the entry. Both reconstructions use only (a) the
letter field on the shell, forced by pole geometry, and (b) the
per-letter order law, which is sign-blind. The c-correlation of the
flip therefore enters through letter GENERATION — the map's own
action at fixed integers — not through any read the argument
performs. Under the consumption definition the swap cannot even be
performed coherently while holding the letter field fixed: the
letters derive from the datum, so swapping the pole regenerates
them, and the regenerated system transports covariantly (K2's
conjugated control).

**Verdict.** The selector is BLIND. Sigma-variant CONFIRMED: the
shell flip is a genuine point-fixed cross-map truth-flip, with the
mirror-control leg clean. Sign-consuming NOT ESTABLISHED: the flip
is a faithful reader of the point's location — it certifies that the
wall datum is a point and says where the point is — priced by
[q < 4] smallness plus definitional pole ownership.

**Second exhibit (anchor-product law), same verdict.** On INTO-a
chains (ending at the fixed value a = +-1) the margin identity reads
q^r v_0 = a 2^E - c R(w), so every inventory/attainment datum
depends on (c, a) only through s = c a: the class is attained iff
-s (q - 2)^{-1} lies in the subgroup <2> mod q^r, and (c, a) ~
(-c, -a) is chain-bijective (conjugate by section 7's involution,
which negates both the anchor and the sign). Every s-reading
instrument consumes the PAIR (map sign) x (anchor sign), never the
bare c: flip both and nothing moves; fix the anchor and the observed
c-flip is anchor-relative labeling. Sigma-variant confirmed; not
sign-consuming alone. Its value is localization structure —
attainment as orbit-reachability at a fixed anchor point.

## 7. Twin transport

The involution iota(x) = -x conjugates the odd steps:
-T_{q,c}(-x) = T_{q,-c}(x), since q(-x) + c = -(qx - c) has the same
valuation as qx - c. It carries p_{q,c} to p_{q,-c} = -p_{q,c}. All
four faces transport: F1's displacement negates, F2's twin ray
accumulates at +1/3, F3's evaluation point follows the pole, and
F4's twin ray sigma_-(x) = 4x - 1 contracts to +1/3 at the same
rate. Nothing on this page is twin-false; the content is
localization — sign lives at a named point, and every identity knows
which point.

## 8. What is not proved

No sign-CONSUMING argument exists on this page or anywhere in its
inputs: both known exhibits adjudicate blind. The exact residual is
pole-choice consumption at fixed integers — an argument about the
integers themselves that anchors on one of the two poles and whose
integral-orbit conclusion changes when the anchor is swapped WITHOUT
regenerating the letter field. Nothing has passed that bar; the door
records it.
