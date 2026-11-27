---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof
desc: |
  Proof of L335: exact rational bracketing for the circle lemma
  (disjoint images, seam identities, unique seam preimage), the
  cutting-sequence argument for Sturmian-linear complexity, the
  assembly with Lemma T for the subadditive run-count law, the
  hover linearization, Abel summation with exact geometric tails
  for the sharpened suppression, and the widened hover-kill
  criterion with its 13/12 certificate.
tags: []
sources: []
created: 2026-07-24T00:20:00Z
updated: 2026-11-11T02:59:46Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|..]]

***

Throughout, j >= 2 is fixed, B_j = [2^j, 2^{j+1}),
b_j = floor((2^{j+2}-2)/3), gamma_j = (2^{j+2}-1)/3, and E_min, W,
L*, runs, dwell, and internal words are as in
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (whose
letter dichotomy (a) and Lemma T (c) are the two imported facts;
everything else is derived here). Write gamma = gamma_j when j is
clear.

## (a) The circle lemma

Define f on B_j by f(x) = (3x+1)/2 for x in [2^j, gamma) and
f(x) = (3x+1)/4 for x in [gamma, 2^{j+1}).

**(i) Branch images.** Both branches are strictly increasing (linear
with positive slope). On the low branch, x >= 2^j gives
f(x) >= (3 2^j + 1)/2, and x < gamma gives 3x + 1 < 3 gamma + 1 =
2^{j+2}, so f(x) < 2^{j+1}: image [(3 2^j+1)/2, 2^{j+1}). On the
high branch, x >= gamma gives 3x + 1 >= 2^{j+2}, so f(x) >= 2^j,
and x < 2^{j+1} gives f(x) < (3 2^{j+1} + 1)/4: image
[2^j, (3 2^{j+1}+1)/4). Both images lie in B_j since
(3 2^j + 1)/2 > 2^j and (3 2^{j+1}+1)/4 = (6 2^j + 1)/4 < 2^{j+1}.
So f is total on B_j with values in B_j.

**(ii) Disjointness and the gap.** The high image's right endpoint
is (6 2^j + 1)/4 and the low image's left endpoint is
(3 2^j + 1)/2 = (6 2^j + 2)/4. Since (6 2^j + 1)/4 < (6 2^j + 2)/4,
the two images are disjoint, abutting the gap
[(6 2^j+1)/4, (6 2^j+2)/4) = [3 2^{j-1} + 1/4, 3 2^{j-1} + 1/2),
of length 1/4 for every j. Each branch is injective and the images
are disjoint, so f is injective on B_j.

**(iii) Seam gluing.** At the cut, 3 gamma + 1 = 2^{j+2} exactly, so
the low branch's one-sided limit is (3 gamma + 1)/2 = 2^{j+1} and
the high branch's value at gamma is (3 gamma + 1)/4 = 2^j. Identify
2^{j+1} with 2^j to form the circle C_j (the dyadic seam). Then f
is an injective circle map, orientation-preserving (both branches
increasing), continuous except for one jump at the seam. The seam
point (= 2^j on C_j) has exactly one f-preimage: on the high branch
f(x) = 2^j forces 3x + 1 = 2^{j+2}, i.e. x = gamma; on the low
branch f(x) = 2^j would need x = (2^{j+1} - 1)/3 < 2^j (as
2^{j+1} - 1 < 3 2^j), outside the domain. So f^{-1}(seam) =
{gamma}.

**(iv) Interface with the integer dichotomy.** b_j =
floor((2^{j+2}-2)/3) and gamma = (2^{j+2}-1)/3 satisfy
b_j < gamma <= b_j + 1 (gamma is within 1 above the floor of a
number 1/3 smaller), with gamma = b_j + 1 iff gamma is an integer.
Now 2^{j+2} == 1 (mod 3) iff j + 2 is even, so gamma is an integer
iff j is even; then gamma = (2^{j+2}-1)/3 is odd (its numerator
2^{j+2}-1 == 3 (mod 6) for even j: 2^{j+2} == 4 (mod 6) since
4^k == 4 (mod 6)), and 3 gamma + 1 = 2^{j+2} gives
v_2(3 gamma + 1) = j + 2 >= 4, with T-successor odd point
2^{j+2}/2^{j+2} = 1 exactly. A v >= 3 step exits below 2^j
(L329(a)), so gamma always exits its block at its first step:
dwell_j(gamma) = 1, and gamma is never internal to any run -- the
explicit boundary exception. For odd x != gamma, x <= b_j iff
x < gamma (immediate from b_j < gamma <= b_j + 1 and integrality).
Hence, while a run continues (i.e. the next odd point stays in
B_j), the letter dichotomy of L329(a) says the intrinsic valuation
is 1 on x <= b_j and 2 on x > b_j, which for the continuing points
(all != gamma or exiting) is exactly the region letter of f, and
the integer step (3x+1)/2^v equals f(x). QED (a)

## (b) Sturmian-linear complexity

Code each point of C_j by the region letter (1 on [2^j, gamma),
2 on [gamma, 2^{j+1})); the m-step itinerary of x is the letter
sequence of x, f(x), ..., f^{m-1}(x), and p_j(m) counts realized
itineraries. Both branch domains and both letter cells are
closed-left, so f and the coding are right-continuous on C_j.

**The cut set.** Let S_m = union_{i<m} f^{-i}({seam, gamma}). By
(a)(iii), f^{-1}(seam) = {gamma}, so the seam's preimage chain
merges into gamma's after one step:
S_m = {seam} union {f^{-k}(gamma) : 0 <= k <= m-1}. Injectivity
gives each point at most ONE f-preimage, so each f^{-k}(gamma) is
at most a single point (and may be empty -- the chain dies if it
enters the length-1/4 image gap of (a)(ii)). Hence |S_m| <= m + 1.

**Itineraries are constant on arcs.** The n points of S_m cut C_j
into at most n arcs. Every discontinuity of f^i (i < m) on C_j is a
pullback of the seam, and every letter boundary seen at step i is a
pullback of gamma or the seam; all of these lie in S_m by
construction. So on each open arc of the complement, each f^i is
continuous and never crosses a letter boundary: the itinerary is
constant there. A cut point realizes the itinerary of its
right-adjacent arc, by right-continuity of f and the coding. And no
arc wraps the seam (the seam is a cut at level 0), so every arc is
a genuine value-interval. Arcs therefore count all realized
itineraries, cut points included, and

p_j(m) <= |S_m| <= m + 1 for every m >= 1, j >= 2. QED (b)

**Sharpness rider (measured-range datum).** The census recorded
with the claim (see the index's honesty section) measures equality
p_j(m) = m + 1 at m = L*(j) - 1 for j = 2..16 and at every (j, m)
with 3 <= j <= 16, m <= 20; at j = 2 the chain dies in the image
gap at level 1 (the level-1 point f^{-1}(gamma_2) = 19/3 lies in
the gap [25/4, 13/2) and so has no further preimage), so
S_m = {4, 5, 19/3} and p_2(m) <= 3 for all m >= 2. Conversely,
p_j(m) is nondecreasing in m (f is total on C_j, so every realized
length-m itinerary is the prefix of a realized length-(m+1) one),
and the arcs [4, 5), [5, 19/3), [19/3, 8) carry the distinct
length-2 words 12, 21, 22, so p_2(m) >= 3. Hence p_2(m) = 3 for
all m >= 2. This is a datum about
the scanned range, not part of the theorem. For calibration:
W(m) ~ (4/3)^m counts the no-11/no-222 words (L329(b)-(c)), and
m + 1 < W(m) from m = 5 on (W(5) = 7 > 6).

## (c) The universal subadditive run-count law

Fix L >= 2 and let x be odd in B_j with dwell_j(x) >= L. Its first
L - 1 in-block steps follow f with letters equal to the intrinsic
valuations, by (a)(iv). So x (as a point of C_j) realizes the
length-(L-1) itinerary w of the arc of S_{L-1}'s complement it lies
in (or, if x is a cut point, of its right-adjacent arc). The letter
sum E_w of w is the v-sum of x's first L - 1 Syracuse steps, so the
first E_w T-steps of x have parity vector determined by w, and
E_w >= E_min(L) (L329(b): no-11 forces #2s >= floor(m/2) among
m = L-1 letters). By Lemma T (L329(c)), all odd x in B_j realizing
w lie in ONE residue class mod 2^{E_w}.

A residue class mod 2^E meets a half-open interval of length ell in
at most ell/2^E + 1 points. The realizers of w within B_j lie in
the arcs carrying itinerary w; summing the class-in-interval count
over all arcs of S_{L-1}'s complement -- at most (L-1) + 1 = L arcs
by (b), of total length at most |B_j| = 2^j -- gives

#{odd x in B_j : dwell_j(x) >= L} <= 2^j 2^{-E_min(L)} + L
= 2^{j-E_min(L)} + L.

(The boundary exception gamma has dwell 1 < L and never enters the
count.) If the Syracuse orbit of x never left B_j, dwell_j(x) is read
as infinite; every count here uses only the events dwell_j(x) >= L,
which say that x, ..., Syr^{L-1}(x) lie in B_j, so nothing changes.
This is a statement about the block's integers alone.

**Orbit corollary.** On an orbit with pairwise distinct values
(any divergent orbit, L325(a)), distinct j-runs have distinct
entries, and a run entering at x has dwell exactly dwell_j(x)
(dwell is a function of the entry alone). So
R_j(L) <= 2^{j-E_min(L)} + L.

**Comparison with L329(c).** The multiplicative law is
W(L-1) max(1, 2^{j+1-E_min(L)}). Both bounds are exact arithmetic
expressions. Write t = 2^{j-E_min(L)} (a power of 2) and
W = W(L-1), so the new law is t + L and the old is W max(1, 2t).
If t >= 1/2 then old - new = t(2W - 1) - L >= W - L - 1/2; if
t < 1/2 then old - new = W - t - L > W - L - 1/2. So the new law is
smaller at every j as soon as W(L-1) >= L + 1, and this holds for
every L >= 6: W(5) = 7, and for m >= 5 the recurrence
W(k) = W(k-2) + W(k-3) (L329's setting) gives
W(m+1) - W(m) = W(m-1) - W(m-3) = W(m-4) >= 2, so W(L-1) - L is
nondecreasing from 1 at L = 6 -- W(L-1) grows like (4/3)^{L-1}
against the additive L. For L <= 5 the old law is smaller iff
W max(1, 2t) < t + L, decided case by case: L = 2 (W = 2,
t = 2^{j-1} >= 2) never, since 4t < t + 2 needs t < 2/3; L = 3
(W = 3, t = 2^{j-3}) only at j = 2; L = 4 (W = 4, t = 2^{j-4}) only
at j = 2, 3; L = 5 (W = 5, t = 2^{j-6}) only at j = 2..5. For
L = 3, 4, 5 the old law wins exactly while 2t <= 1, where
old = W < t + L, and fails from t = 1 on, where 2tW < t + L would
need t < L/(2W - 1) < 1. Hence the exactly seven small points
(2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (5,5), all in the hover
regime E_min(L) >= j + 1, at which the multiplicative law's
max(1, .) floor of W(L-1) copies beats 2^{j-E_min} + L. The
comparison grid (evidence check 5, exact rationals, j = 2..60,
L = 2..40) confirms both statements on its range. Both laws stand;
a consumer cites the minimum. QED (c)

## (d) Hover linearization

At L = L*(j) we have E_min(L*(j)) >= j + 1 by definition, so
2^{j - E_min(L*(j))} <= 1/2 and (c) gives
H_j = #{odd x in B_j : dwell_j(x) >= L*(j)} <= L*(j) + 1/2; H_j is
an integer, so H_j <= L*(j). For the display bound, write
m = L - 1: E_min(L) = m + floor(m/2) >= (3m - 1)/2, so
(3m - 1)/2 >= j + 1 -- i.e. m >= (2j + 3)/3 -- forces
E_min(L) >= j + 1. Hence L*(j) <= 1 + ceil((2j+3)/3)
<= 1 + (2j+5)/3 = (2/3)(j + 1) + 2 <= (2/3)(j+1) + 3. QED (d)

## (e) Suppression sharpening

**The exact tails.** With m = L - 1, E_min(L) = m + floor(m/2)
equals 3t when m = 2t and 3t + 1 when m = 2t + 1. So consecutive
(even, odd) m-pairs contribute 2^{-3t} + 2^{-3t-1} = (3/2) 8^{-t},
and summing the geometric series from t_0 gives
sum_{t >= t_0} (3/2) 8^{-t} = (12/7) 8^{-t_0}. For even L_0
(m_0 = L_0 - 1 odd), the tail sum over L > L_0 starts at the even
m = L_0 = 2t_0 with t_0 = L_0/2, a full pair sequence:
tail(L_0) = (12/7) 8^{-L_0/2}. For odd L_0 (m_0 even), it starts at
the odd m = L_0 = 2t_0 + 1 with t_0 = (L_0-1)/2: the lone odd term
2^{-(3t_0+1)} = (1/2) 8^{-t_0} plus full pairs from t_0 + 1,
(12/7) 8^{-t_0-1} = (3/14) 8^{-t_0}; total
(1/2 + 3/14) 8^{-t_0} = (5/7) 8^{-(L_0-1)/2}.

**The display values.** E_min(5) = 6, E_min(10) = 13,
E_min(15) = 21, E_min(20) = 28. So delta'(5) = 5/64 + (5/7)/64
= 5/56; delta'(10) = 10/2^13 + (12/7) 8^{-5} = 73/57344
(< 13/10^4: 730000 < 745472); delta'(15) = 15/2^21 + (5/7) 8^{-7}
= 55/7340032 (< 8/10^6: 55 10^6 < 58720256); delta'(20)
= 20/2^28 + (12/7) 8^{-10} = 143/1879048192 (< 8/10^8:
143 10^8 < 15032385536). The per-dwell-step decay rate is
2^{-E_min(L+2)+E_min(L)} = 2^{-3} per two steps, i.e. 2^{-3/2} per
step, against L329(d)'s per-letter sqrt2/3.

**The census-mass bound.** Let N(L) = #{odd x in B_j :
dwell_j(x) >= L} and let X = {x odd in B_j : L_0 <= dwell_j(x)
< L*(j)}. Summing dwell over X by layers (Abel),

sum_{x in X} dwell_j(x) <= L_0 N(L_0) +
sum_{L = L_0 + 1}^{L*(j)-1} N(L),

since each x in X contributes 1 to the layer count at each
L <= dwell_j(x), floored at the L_0 base layer weighted L_0.
Bounding each N(L) by (c):

sum_{x in X} dwell_j(x) <= L_0 (2^{j-E_min(L_0)} + L_0) plus
sum_{L_0 < L < L*(j)} (2^{j-E_min(L)} + L), which is at most
2^j (L_0 2^{-E_min(L_0)} + tail(L_0)) + Q_j(L_0)
= 2^j delta'(L_0) + Q_j(L_0),

with Q_j(L_0) = L_0^2 + sum_{L_0 < L < L*(j)} L, itself at most
L_0^2 + L*(j)^2/2. Dividing by 2^j gives the stated bound. Summed over
blocks, sum_j Q_j(L_0) 2^{-j} = sum_j O(j^2) 2^{-j} < infinity --
only the block-independent delta'(L_0) is irreducible per block,
and (as in L329(d)) it never sums over j. QED (e)

## (f) The widened hover-kill criterion

A hover run in B_j is a run with dwell >= L*(j) (L329(e)). On a
divergent orbit, distinct hover runs in B_j have distinct entries,
each an odd x with dwell_j(x) >= L*(j), so their number is at most
H_j <= L*(j) by (d). If each such run's dwell is at most D_j (for
j >= j_1), the block-j hover mass in the occupancy currency of
L325(c)(5) is at most L*(j) D_j 2^{-j}, and

sum_{hover runs, j >= j_1} dwell 2^{-j}
<= sum_{j >= j_1} L*(j) D_j 2^{-j},

with the finitely many blocks j < j_1 contributing a finite prefix
(each block's total dwell is finite). Any cap sequence making the
right side finite closes the hover channel.

**Display 1 (polylog-below-capacity).** D_j = 2^j/(j+1)^3 gives
sum_{j >= 2} L*(j)/(j+1)^3. Using L*(j) <= (2/3)(j+1) + 3 (d), the
terms are at most (2/3)/(j+1)^2 + 3/(j+1)^3 <= 1/(j+1)^2 for
j + 1 >= 9 (equivalent to 3/(j+1) <= 1/3). The certificate is
exact: the partial sum over j <= 300 plus the telescoping bracket
sum_{n > 301} 1/n^2 < 1/301 bounds the total by 13/12 (evidence
check 8, exact rationals).

**Display 2 (any beta < 1).** D_j = 2^{beta j} gives terms
L*(j) 2^{(beta-1) j}: linear times a decaying geometric, summable
for every fixed beta < 1. This widens the criterion of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](e)
(beta < 18/25, from the exponential hover count L329(e)) to the
full range beta < 1: the count side is no longer the bottleneck.
The trivial capacity-order cap (every dwell <= 2^j/3 + 3) gives
sum_j L*(j)/3 -- terms growing linearly -- so what separates the
hover channel from closure is exactly one factor of j^{2+eps}:
D_j <= 2^j/j^{2+eps} suffices, since L*(j)/j^{2+eps} is summable.
QED (f)

## Remark (what (c) cannot do)

The law is per-block counting. It prices dwell >= 2 runs at
2^{j-1} + 2 (E_min(2) = 1) and is blind to dwell-1 runs -- the
empty internal word pins nothing (E_min(1) = 0), so spray runs pass
through it untouched. And like every packing/counting argument it
sits under the ceiling of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](c):
no per-block count, however sharp, produces a summable-over-j
occupancy bound by itself. The program consequences (what closes,
what remains) are recorded on the index and on the program doors of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]].
