---
name: theory/g2_divergence/div/L348_run_count_law_kernel/_proof
title: Proof of L348 (run-count law, kernel form)
desc: |
  Proof of L348: letter dichotomy and step zones by exact integer
  bracketing at the general-window cut c; Lemma T pinning mod 2^E
  by one induction on the word; the balance 3^m < 2^{E+1} from the
  window pinch; per-word cover by AP counting; the discrete
  Sturmian chain (interval realizer sets, image gap, unique
  left-special word, p_W(m) <= m+1) in integers only; the law and
  its exactly-linear cap assembled, with the dyadic threshold
  L3 = L** and the precise supersession scope vs L335/L338.
tags: []
sources: []
created: 2026-07-24T01:18:13Z
updated: 2026-10-07T20:10:35Z
---

# Proof of L348 (run-count law, kernel form)

***

Throughout, x, y, P are positive integers, x and y odd, P >= 4,
W = [P, 2P), and S(x) = (3x+1)/2^{v_2(3x+1)} is the Syracuse odd
successor; v(x) := v_2(3x+1) is the letter of the step at x. Write
c := floor((4P-2)/3) + 1. All divisions displayed with floor are
integer divisions; all other displays are exact.

## 1. Letter dichotomy and step zones (part (a))

Let x be odd in W with S(x) in W. Since x >= P, 3x+1 >= 3P+1; since
x <= 2P-1, 3x+1 <= 6P-2. If v(x) >= 3 then S(x) <= (6P-2)/8 < P
(as 6P-2 < 8P), off W; so v(x) in {1, 2}.

**Letter 1 iff x < c.** For v = 1, S(x) = (3x+1)/2, and
S(x) >= (3P+1)/2 > P always; S(x) <= 2P-1 iff 3x+1 <= 4P-2. Now
for odd x, 3x+1 is even, so 3x+1 = 4P-1 (odd) is impossible; hence
3x+1 <= 4P-2 iff 3x <= 4P-2 iff x <= floor((4P-2)/3) = c-1. For
v = 2, S(x) = (3x+1)/4 <= (6P-2)/4 < 2P always, and S(x) >= P iff
3x+1 >= 4P; from x >= c, 3x >= 3(c-1)+3 >= (4P-4)+3 = 4P-1, so
3x+1 >= 4P; conversely x <= c-1 gives 3x+1 <= 4P-2 < 4P. So among
odd x in W with in-window successor: v(x) = 1 exactly when x < c,
v(x) = 2 exactly when x >= c.

**Zones.** If v(x) = 1, y = S(x) has 2y = 3x+1 >= 3P+1. If
v(x) = 2, y = S(x) has 2y = (3x+1)/2 <= (6P-2)/2 = 3P-1. The two
image zones are separated by the integer gap {3P/2}: every letter-2
image is < 3P/2 < every letter-1 image. The gap is exactly one unit
wide in the 2y coordinate (3P-1 vs 3P+1) -- it exists because 3x+1
is even for odd x, i.e., it reads the exact +1 of the map. ∎(a)

## 2. Pinning, balance, per-word cover (part (b))

**Words.** For odd x, the word of length m at x is
w = (v_1, ..., v_m) with v_i = v(x_i), x_1 = x, x_{i+1} = S(x_i);
E := v_1 + ... + v_m. The word is in-window when x_1, ..., x_{m+1}
all lie in W (so each v_i in {1,2} by part (a)).

**Lemma T (pinning).** If odd x, x' share the same word
(v_1, ..., v_m), then x == x' (mod 2^E). Induction on m. For m = 1:
3x+1 = 2^{v_1} u and 3x'+1 = 2^{v_1} u' with u, u' odd, so
3(x-x') = 2^{v_1}(u-u') and, 3 being odd, 2^{v_1} | (x-x').
Inductive step: x_2 = (3x+1)/2^{v_1} and x'_2 = (3x'+1)/2^{v_1}
share the word (v_2, ..., v_m) of letter sum E - v_1, so by
induction 2^{E-v_1} | (x_2 - x'_2); then
3(x - x') = 2^{v_1}(x_2 - x'_2) is divisible by
2^{v_1} 2^{E-v_1} = 2^E, and 3 is invertible mod 2^E. The argument
never uses W: pinning is choice-free and holds for all odd inputs
on any 3x+1-type map with fixed letters. ∎

**Balance (chain_pow3_lt).** Let x realize an in-window word of
length m with letter sum E. Iterating S with the letters fixed,
x_{m+1} = (3^m x + t)/2^E with t >= 0 an integer determined by the
word (expand: each step maps z to (3z + 1)/2^{v_i}). Then
x_{m+1} > 3^m x / 2^E >= 3^m P / 2^E, while x_{m+1} <= 2P - 1 < 2P;
so 3^m P / 2^E < 2P, i.e., 3^m < 2^{E+1}. ∎

**Per-word cover (word_cover).** Fix an in-window word w of length
m and letter sum E. By Lemma T its realizers in W lie in one
residue class mod 2^E; a residue class meets the window
[P, 2P) (P integers) in at most floor((P-1)/2^E) + 1 points. By
balance, 2^E > 3^m / 2, so (P-1)/2^E < 2P/3^m, and the count, an
integer strictly below 2P/3^m + 1, is at most
floor(2P/3^m) + 1. The cover is explicit: the class of any one
realizer mod 2^E, restricted to W -- an arithmetic progression.
∎(b)

## 3. Discrete Sturmian complexity (part (c))

Everything in this section is integer arithmetic; no rationals, no
circle map, no seam gluing enters. Let R_m(w) denote the set of odd
x in W realizing the in-window word w of length m, and
p_W(m) := #{w : R_m(w) nonempty}.

**Realizer sets lie in disjoint intervals (word_convex).** With the
word fixed, the i-step image x_{i+1} = (3^i x + t_i)/2^{E_i} is a
strictly increasing affine function of x. Let I(w) be the set of
integers x satisfying, over i = 0..m: x_{i+1} in W, and the letter
condition at x_i, i.e., x_i < c for v_i = 1 or x_i >= c for
v_i = 2 per part (a). Each conjunct is a threshold condition on an
increasing affine image of x, hence a condition of the form
(x <= A) or (x >= B), so I(w) is an interval of integers. Every
realizer of w lies in I(w): along its orbit each x_i is an odd
point of W with in-window successor, so part (a) ties its letter to
its side of c.
For distinct length-m words w, w', I(w) and I(w') are disjoint: at
the first index i where they differ, the two words give x the same
image x_i, which cannot lie both below c and at or above c. The
realizer sets themselves need not be intervals of odd integers --
realization also requires each fixed-letter image to be an odd
integer, a congruence on x (at P = 64 the word (1) is realized by
67, 71, 75, 79, 83 only) -- but R_m(w) lies in I(w), and the I(w)
of the distinct length-m words are disjoint intervals ordered
along W.

**At most one left-special word per length (special_unique).** Call
w (length m) left-special if both 1w and 2w are realized in-window,
i.e., R_m(w) contains a letter-1 image of some in-window point and
a letter-2 image of another. By the zones of part (a), letter-1
images satisfy 2y >= 3P+1 and letter-2 images 2y <= 3P-1; so a
left-special w has realizers on both sides of the gap. The
realizer sets of distinct length-m words lying in disjoint
intervals I(w), at most one of them can contain points on both
sides of the fixed gap. ∎

**Complexity (p_W(m) <= m+1).** Every realized word of length m+1
is v w where w (its last m letters) is realized by the image point
and v in {1,2}; so p_W(m+1) = sum over realized length-m words w of
#{v : vw realized} <= p_W(m) + #{left-special w} <= p_W(m) + 1.
With p_W(1) <= 2, induction gives p_W(m) <= m + 1 for all m >= 1.
∎(c)

## 4. The run-count law and the linear cap (part (d))

Fix L >= 1. If dwell_W(x) >= L, then x_1, ..., x_L lie in W, so x
realizes an in-window word of length L-1 (for L = 1, the empty word;
the stratum is then all odd points of W, and the bound below reads
floor(2P) + 1 -- vacuously true). The stratum is covered by the
realizer sets of the at most p_W(L-1) <= L words of length L-1
(part (c)), each covered by one arithmetic progression of at most
floor(2P/3^{L-1}) + 1 points in W (part (b)). Hence

#{odd x in W : dwell_W(x) >= L} <= L (floor(2P/3^{L-1}) + 1),

and the cover is an explicit list of at most L progressions.

**Exactly-linear cap.** If 3^{L-1} > 2P then floor(2P/3^{L-1}) = 0
and the bound is <= L: beyond the balanced threshold each of the
at most L surviving words has at most one realizer in the window
(its residue class mod 2^E is wider than the window, since
2^E > 3^{L-1}/2 > P).

**Dyadic reading.** For P = 2^j the threshold is
L3(j) = min{L : 3^{L-1} > 2^{j+1}} = 1 + ceil((j+1) log_3 2)
~ 0.6309 j, and each unit increase of L divides the exponential
term 2P/3^{L-1} by exactly 3 (suppression ratio 3). Since
3^{L-1} = 2^{j+1} has no solutions (powers of 3 are never powers of
2 beyond 1), the strict threshold here coincides with the weak-form
threshold L**(j) = min{L : 3^{L-1} >= 2^{j+1}} of the unique-rep
sharpening -- the two scales are the same integer for every j.

**Supersession scope.** The block law of L335(c) reads
N_j(L) <= 2^{j-E_min(L)} + L, and its L338(b) sharpening
2^{j-E_dyn(L)} + L. For L >= L3(j) the cap here is <= L, which
neither block form goes below (both carry the addend L); so from
the threshold on, this law's constants supersede by improvement.
Below the threshold, the bound here is L(f + 1) with
f := floor(2^{j+1}/3^{L-1}) >= 1, whose exponential term carries the
prefactor L. The L338(b) form is then smaller: E_dyn(L) >=
floor((L-1) log2 3) gives 2^{E_dyn(L)+1} > 3^{L-1}, so
2^{j-E_dyn(L)} < 2^{j+1}/3^{L-1} and, being an integer or below 1,
2^{j-E_dyn(L)} <= f, whence 2^{j-E_dyn(L)} + L <= f + L < L(f + 1)
for L >= 2. The L335(c) form, with exponent E_min(L) <= E_dyn(L), is
not smaller at every j: at j = 122, L = 78 (below L3(122) = 79) the
bound here is 78 (1 + 1) = 156 and L335(c) gives
2^{122-115} + 78 = 206. All three statements are true and stand;
consumers cite the pointwise minimum. Part (c) is
what removes L335(b) from the proof above -- nothing in sections
1-4 mentions arcs, cuts, or the circle. ∎(d)

## Remark: what the general window buys

The law holds for every integer window [P, 2P) with P >= 4, not
only dyadic blocks -- the cut c, the zones, and the balance are
window-uniform. Dyadic blocks recover the lane's usual statement,
and non-dyadic windows are exactly what a cross-block or corridor
argument would consume; the cross_block_complexity door records
that extension target.
