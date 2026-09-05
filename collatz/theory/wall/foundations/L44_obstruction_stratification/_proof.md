---
name: theory/wall/foundations/L44_obstruction_stratification/_proof
desc: |
  Proof of L44 (obstruction stratification): (i) by the affine
  algebra of one word-pass plus L30's conjugacy and the odd
  denominator of the fixed point, (ii) by a five-letter suffix
  construction, (iii) by block counting and cylinder arithmetic,
  (iv) by the power identity and the telescoping rotation-coding
  computation, (v) by induction for the identity and exact window
  bookkeeping for the regimes and alphabet boxes, (vi) by negation
  conjugacy.
tags: []
sources: []
created: 2026-07-23T21:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L44_obstruction_stratification/_proof

[[theory/wall/foundations/L44_obstruction_stratification/_index|..]]

***

Notation as in the statement: k(w), e(w), p(w) count letters of a
finite word w, alpha = log2/log6, D(w) = k(w) - alpha p(w),
M(w) = 3^{k(w)}/2^{e(w)}, and for an itinerary prefix of length p we
write k_p, D_p, M_p. All discrepancy comparisons reduce to integer
power inequalities via (iv).

**(i) Sign dichotomy.** One w-pass composes |w| affine maps —
x -> 3x + 1 at each 1, x -> x/2 at each 0 — so by induction the
composition is F_w(x) = (3^{k} x + A_w)/2^{e}, where the +1 of the
odd step at position j contributes 3^{k - k_j - 1} 2^{e_j} (k_j and
e_j counting the ones and zeros BEFORE position j: the +1 is created
with e_j halvings still to be applied to earlier material — but
tracking forward, it gets multiplied by 3 once per LATER odd step
and divided by 2 once per later even step; clearing the total
denominator 2^{e} leaves the numerator contribution
3^{k - k_j - 1} 2^{e_j}). Each contribution is a positive integer
and k >= 1 supplies at least one, so A_w >= 1. By
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] the itinerary map is a
homeomorphism Z_2 -> Sigma_GM conjugating C to the shift, so there
is exactly one point of Z_2 with itinerary w^inf — the preimage of
that periodic sequence. That point is fixed by F_w. In Q the
equation F_w(x) = x has the single solution
x_w = A_w/(2^{e} - 3^{k}), and the denominator is odd: w cyclically
admissible with k >= 1 forces e >= 1 (each 1 is cyclically followed
by a 0), so 2^{e} is even, 3^{k} is odd, and the difference is odd.
A rational with odd denominator lies in Z_2, so x_w IS the unique
2-adic point. Sign: A_w >= 1 > 0 gives
sign(x_w) = sign(2^{e} - 3^{k}), and the chain
3^{k} > 2^{e} iff M(w) > 1 iff D(w) > 0 iff k/p > alpha is
arithmetic (take log base 6 and use (iv)). M(w) = 1 would force
3^{k} = 2^{e} with k >= 1, impossible. Conversely every purely
periodic point with an odd step has itinerary w^inf for some such w
and is caught by the uniqueness. QED (i).

**(ii) Germ closure.** Let w be expanding golden-mean, so k >= 1
and M(w) > 1. If w ends in 0, w itself is cyclically admissible
(the trailing 0 kills the wrap-around 11) and expanding: zero
letters added. If w ends in 1, consider the candidates w + "0",
w + "010", w + "01010". Appending "0" halves the multiplier;
appending "10" multiplies it by 3/2; so the three candidates have
multipliers M(w)/2, (3/4) M(w), (9/8) M(w). Since M(w) > 1 the last
exceeds 1 always (an earlier candidate may already work; take the
first that does). Each candidate ends in 0 and its suffix starts
with 0 and contains no 11, so each is golden-mean and cyclically
admissible. At most 5 letters are appended. w is an initial subword
of w'^inf by construction, and by (i) the point x_{w'} is a
negative rational periodic point of period |w'| <= |w| + 5 whose
itinerary begins with w. QED (ii).

**(iii) Infiniteness; atlas caveat.** Concatenate m blocks "10" and
m blocks "100" in any order: length p = 5m, k = 2m, e = 3m. Each
such word is golden-mean (every 1 is followed by a 0 inside its
block, and blocks begin with 1 after a 0), cyclically admissible
(ends in 0), and expanding: 3^{2m} = 9^m > 8^m = 2^{3m}. There are
binom(2m, m) distinct block patterns, distinct words give distinct
periodic sequences and hence distinct points x_w (the conjugacy is
injective), and each x_w is negative by (i). The elementary bound
binom(2m, m) >= 4^m/(2m + 1) gives exponential growth in the
period 5m. Shadows: fix x_w and d >= 1. The set of 2-adic points
whose itinerary agrees with w^inf for d steps is the depth-d
cylinder through x_w; by L30's cylinder structure it is a single
residue class mod 2^{E+1}, where E is the number of zeros among the
first d - 1 symbols (d parities are pinned by E halvings plus one
leading parity bit — and by no smaller modulus: the class is not a
union of classes mod 2^{E}). x_w has odd denominator q, so x_w
mod 2^{E+1} is a well-defined residue (q invertible), and every
residue class of every modulus contains positive integers. Hence at
every depth the germ of x_w is realized by infinitely many positive
integers, and no finite atlas of germs can separate integer orbits
from rational cycles absolutely. QED (iii).

**(iv) Discrepancy identity; marginal stratum.**
M(w) = 3^{k}/2^{e} = 6^{k}/2^{k+e} = 6^{k}/2^{p}, and
2^{p} = (6^{alpha})^{p} = 6^{alpha p}, so
M(w) = 6^{k - alpha p} = 6^{D(w)} — an identity of positive reals,
restated below only as integer comparisons. Sturmian stratum: the
rotation coding s(alpha) has prefix one-counts
k(t) = floor(alpha t + phi) (with phi = 0 for the display above),
so over any window (s, t] the discrepancy telescopes to a
difference of fractional parts: D = k(t) - k(s) - alpha (t - s) =
frac(alpha s + phi) - frac(alpha t + phi), which lies in (-1, 1)
since alpha is irrational — every window has |D| < 1: level W = 1.
Aperiodicity: a period p would make consecutive length-p windows
carry a constant one-count k_0, forcing alpha = k_0/p rational,
i.e. 2^{p} = 6^{k_0}, impossible (3 divides the right side only).
Golden-mean admissibility: a factor 11 is a window with
D = 2 - 2 alpha > 1 (alpha < 1/2), violating |D| < 1. Minimality of
the orbit closure and the absence of periodic points in it are
classical Sturmian facts, cited only to conclude that the stratum
strictly exceeds the shadows of periodic points; nothing below
loads on them. The value floor along shadows: by the identity of
(v), x_q = 6^{D_q}(n + S_q/3) >= 6^{D_q} n with S_q >= 0, and the
prefix is itself a window, so D_q >= -W and x_q >= 6^{-W} n.
QED (iv).

**(v) Exact identity; two-regime theorem.** The identity, by
induction on p. Base: x_0 = 6^0 (x_0 + 0). Even step: k and S are
unchanged, x_{p+1} = x_p/2, and
6^{D_{p+1}} = 6^{D_p - alpha} = 6^{D_p}/2 — matching. Odd step:
S_{p+1} = S_p + 6^{-D_p} and 6^{D_{p+1}} = 6^{D_p + 1 - alpha} =
3 * 6^{D_p}, so 6^{D_{p+1}}(x_0 + S_{p+1}/3) =
3 * 6^{D_p}(x_0 + S_p/3) + 3 * 6^{D_p} 6^{-D_p}/3 = 3 x_p + 1 =
x_{p+1}. (A) Each term of S_p satisfies
6^{D_p} 6^{-D_j} = 6^{D_p - D_j} = 6^{D(window j..p)} <= 6^{W}, and
the prefix is a window so 6^{D_p} <= 6^{W}; hence
x_p = 6^{D_p} x_0 + (1/3) sum_j 6^{D(window j..p)} <=
6^{W} x_0 + k_p 6^{W}/3 with k_p <= p. (B) The same two displays
bounded below by 6^{-W}, plus k_p = alpha p + D_p >= alpha p - W.
(C) The trichotomy is exhaustive and exclusive by definition: the
window discrepancies have sup = +infinity (regime I), or finite sup
and inf = -infinity (crash stratum), or both finite (regime II).
Regime I content: windows of arbitrarily large positive D are
expanding, and by (ii) each is an initial germ of a negative
periodic point; the germ discrepancies are unbounded along the
itinerary. Superlinear growth of a realizing orbit contradicts (A)
under any bounded-above hypothesis, so it forces regime I — the
re-entry statement. Crash stratum: (A) still caps growth at linear;
trailing-ones runs are positive-D windows and obey the t-bound
below; the witness (100)^inf has every window D <= 1 - alpha < 1
(each window's one-count is at most one per three letters plus
boundary effects — exactly: a window of length p has
k <= (p + 2)/3, attained at the windows starting on a 1 with
p == 1 mod 3, so D = k - alpha p <= (p + 2)/3 - alpha p
<= 1 - alpha, since the last inequality reduces to
(p - 1)/3 <= alpha (p - 1) and alpha > 1/3, with equality exactly
at p = 1 — the window "1" attains sup D = 1 - alpha), prefix
D_{3m} = m(1 - 3 alpha) -> -infinity, and v = 2 identically — so
bounded valuations do NOT prevent membership; conversely unbounded
v forces window D unbounded below through the windows "1 0^v" with
D = 1 - alpha(v + 1). Regime II: (A) + (B) give exactly linear
growth of a realizing divergent orbit (both envelopes are
c_1 k_p + O(1) <= x_p <= c_2 k_p + O(1) with k_p in
[alpha p - W, p]). Alphabet bounds: a trailing-ones run of length t
is the factor "(10)"^{t-1} joined to its closing 1 — as an OPEN
factor (10)^{t-1} it is a window with k = t - 1, p = 2(t - 1),
D = (t - 1)(1 - 2 alpha), and 6^{1 - 2 alpha} = 6/4 = 3/2 turns
D <= W into (3/2)^{t-1} <= 6^{W} exactly; a valuation v is the
factor "1 0^v", a window with k = 1, p = v + 1,
D = 1 - alpha(v + 1), and 6^{alpha} = 2 turns D >= -W into
2^{v+1} <= 6^{W+1} exactly. Instances: W = 1 gives t <= 5
((3/2)^4 = 81/16 <= 6 = 96/16; t = 6 fails, 243 > 192) and v <= 4
(2^5 = 32 <= 36; v = 5 fails, 64 > 36); W = 2 gives t <= 9 and
v <= 6. Interior sharpening: a t-run interior to the window closes
with its next odd step, and the CLOSED factor (10)^{t-1} 1 has
k = t, p = 2t - 1, multiplier 3^{t}/2^{t-1}; |D| <= W forces
2 * 3^{t} <= 6^{W} 2^{t} exactly — at W = 1 this is
3^{t-1} <= 2^{t}, so t <= 2 (t = 2: 3 <= 4; t = 3 fails: 9 > 8):
the interior t-alphabet at level 1 is {1, 2}, and only a run still
open at the window's end can reach the open-factor bound t <= 5.
(D) is the open target, located by two exact observations. First,
no density hypothesis can close it: the level-1 marginal stratum
satisfies [[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]'s
density window (all-window |D| <= 1 forces prefix density ->
alpha, inside the closed window), and it attains
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]]'s depth-2 bound with
exact equality: along s(alpha) the gaps between 1s lie in {2, 3}
(so v in {1, 2}), and if f is the limiting frequency of gap 2
(equivalently of v = 1, equivalently of t >= 2), the mean gap is
1/alpha, so 2f + 3(1 - f) = 1/alpha and
f = 3 - 1/alpha = 3 - log2(6) = 2 - log2(3) = log2(4/3) — exactly
L45's liminf constant. The depth-2 bound is therefore tight, and a
regime-II kill must consume positivity/integrality, not density.
Second, a regime-II divergent orbit rides the ADDITIVE channel:
x_p = 6^{D_p} x_0 + Theta(k_p) with the first term bounded — the
+1 terms alone drive divergence, which is what makes this the
certificate-shaped target rather than the rigidity-shaped one.
QED (v).

**(vi) Sign-blindness.** Under the negation conjugacy N(x) = -x
(see [[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]]), golden-mean
words, discrepancies, multipliers, and the identity of (v) are
unchanged — they are word-side objects — while realizations map to
the 3n-1 dynamics with signs swapped: "negative periodic point"
becomes "positive periodic point" (w = 10100 realizes -5 for 3n+1
and +5 for 3n-1, the {5, 7} cousin cycle). Every proof above uses
only word combinatorics, the conjugacy, and affine algebra; none
uses the positivity of Z+ against the sign of the +1. The
+1-specific content of the conjecture is therefore concentrated at
(v)(D). QED (vi).
