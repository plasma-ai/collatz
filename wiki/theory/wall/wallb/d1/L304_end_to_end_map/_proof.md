---
name: theory/wall/wallb/d1/L304_end_to_end_map/_proof
title: Proof
desc: |
  Proof of L304: the (x+1)-clock equality, D3 totality via the
  certified stopping rule (3^3 < 2^5), the integer potential and its
  bounds, the 24 R_A1 = log2 Phi identity, the unconditional pd
  Phi-min anchor, Theorem AF — exact telescope, funding display,
  exhaustive H1/H2 dichotomy with the linear rate and the pinch —
  the BL4 wall, and the exact decomposition of the unclaimed
  amortization lemma into G0/G1/G2'.
tags: []
sources: []
created: 2026-07-24T02:30:59Z
updated: 2026-10-31T20:25:41Z
---

# Proof

***

T is the 2-branch map on Z_{>=1}; D3(x) = max_{k>=0}
(3 v_2(T^k(x)+1) - 2k); Phi(x) = x^24 2^(5 D3(x)). Write v(x) =
v_2(x + 1) and L3 = log2 3.

## Plank M1: the integer potential

**The (x+1)-clock.** For odd x, T(x) + 1 = (3x + 1)/2 + 1 =
(3x + 3)/2 = 3 (x + 1)/2: an exact identity, so each odd step
multiplies x + 1 by exactly 3/2 — log2(x + 1) grows by exactly
L3 - 1. (This is an equality; the tightness of the stopping rule
below comes from it. For even x, T(x) + 1 = (x + 2)/2 < x + 1, so
an even step shrinks x + 1.)

**Totality and the certified stopping rule.** The k-th term of the
D3 maximum is 3 v(x_k) - 2k <= 3 log2(x_k + 1) - 2k, and by the
clock, log2(x_k + 1) <= log2(x + 1) + k (L3 - 1) (odd steps grow it
by L3 - 1 < 1, even steps shrink it). So the term is at most
3 log2(x + 1) - k (5 - 3 L3), and 5 - 3 L3 > 0 by the integer
certificate 3^3 < 2^5. Hence the maximum is attained by k <=
3 log2(x + 1)/(5 - 3 L3), D3 is total, and the running maximum
"best" dominates every later term once 2^(best + 2k) >=
(x_k + 1)^3 — the machine form of the same certificate (27^k <=
32^k). The evaluator raises at its horizon cap; a returned value is
never a cap artifact.

**Bounds and integrality.** The k = 0 term gives D3(x) >= 3 v(x) >=
0, and at odd x, v(x) >= 1 gives D3(x) >= 3. No positive bound
holds on the even side: D3(4) = 0 (v(4) = v_2(5) = 0, and along
4 -> 2 -> 1 -> 2 -> ... the later terms 3 v(2) - 2 = 0 - 2 and
3 v(1) - 4 = 3 - 4 are negative, as is every term past them), and
the first five even attainers of D3 = 0 are 4, 8, 16, 20, 24. D3 is
a nonnegative integer, so Phi(x) = x^24 2^(5 D3(x)) is a positive
integer, and W = (Z_{>=1}, <) is well-founded — no real number
appears anywhere in the potential.

## Plank M2: the logarithmic identity

24 R_A1(x) = 24 log2 x + 5 D3(x) = log2(x^24 2^(5 D3(x))) =
log2 Phi(x), exactly. At pd points — those where the D3 maximum is
attained at k = 0, D3(x) = 3 v(x) — this reads Phi(x) =
x^24 2^(15 v(x)).

## Plank M3: the unconditional anchor

Let the orbit's odd points stay >= 3 forever (in particular on any
divergent orbit). pd times recur: at any time, the maximizing index
k* of D3(x_s) is finite, and at time s + k* the maximum is attained
at 0 (the tail of a max-shifted sequence attains its head). So the
set {Phi(x_c) : c a pd time >= s} is a nonempty set of positive
integers and attains a minimum, at a pd time s*. For every pd time
k > s*, Phi(x_k) >= Phi(x_s*) by minimality — i.e. every pd-ending
window from the anchor is funded, Delta 24 R_A1 >= 0 by M2, with no
per-hop hypothesis. Nothing in this construction uses a
failure-tail hypothesis: on a divergent orbit the anchor exists
unconditionally. (Reading the anchor as sitting inside a failure
tail is the interface WIRING of L24, not a hypothesis here.)

## Theorem AF

**(i) The funding display.** Fix the anchor s* and a later pd time
k; let N = k - s*, O the number of odd steps in the window, v_i =
v(x_s*), v_j = v(x_k). Funding at pd endpoints is the integer
comparison x_k^24 2^(15 v_j) >= x_s*^24 2^(15 v_i), i.e.

15 (v_j - v_i) >= 24 (log2 x_s* - log2 x_k).

The window telescope is exact: each odd step multiplies x by
(3x + 1)/(2x) and each even step by 1/2, so x_k 2^N =
x_s* 3^O prod_odd (3x + 1)/(3x) — an identity of rationals. Taking
log2, log2 x_s* - log2 x_k = N - O L3 - eta~ with eta~ =
sum_odd log2(1 + 1/(3x)) >= 0. Substituting gives the display

15 Delta v >= 24 N - 24 O L3 - 24 eta~

at every pd time past the anchor — an identity chain from the
anchor comparison, no estimate anywhere. On divergent orbits eta~ =
O(log N): the correction sum is dominated by the small odd values
in the window, and the packing bound (L63(ii), cited) caps their
multiplicity.

**(ii) The dichotomy.** Partition on the literal statement "some pd
subsequence has bounded depth":

- H2 (top-density). Suppose v(x_{k_i}) <= V along a pd
  subsequence. The display rearranges to 24 N - 24 O L3 <=
  15 (V - v_i) + 24 eta~, i.e. the density defect eps_N := 1/L3 -
  O/N satisfies eps_N <= (15 (V - v_i) + 24 eta~_N)/(24 L3 N) =
  O(log N / N) — the defect is pinched to zero from above (the
  bound is trivial when the defect is negative). In cleared integer
  form the pinch is 2^(24 N + 15 v_i) prod_odd x^24 <=
  2^(15 V) prod_odd (3x + 1)^24, the display rearranged — the
  machine confirms the rearrangement on data.
- H1 (cascade/tower). Otherwise NO pd subsequence has bounded
  depth: v(x_k) tends to infinity along pd times. The display
  quantifies the rate wherever density dips: if O/N <= 1/L3 - eps
  along a subsequence then 24 N - 24 O L3 >= 24 L3 eps N, so
  15 Delta v >= 24 L3 eps N - 24 eta~, i.e. v(x_k) >= v(x_s*) +
  (8/5) L3 eps N - (8/5) eta~_N — linear growth. Where the liminf
  density stays >= 1/L3, the rate clause is vacuous and what
  remains is the named DEEP-TOP sub-face: depths diverge at top
  density. On divergent orbits the deep-top sub-face is exactly
  H1's live content, because anchored eps-dip windows have a finite
  carrier. A divergent orbit is unbounded, hence not eventually
  periodic, so its values are pairwise distinct and x_j -> infinity;
  each odd-step term of eta~ then tends to 0, so eta~_N = o(N)
  (L63(ii) gives O(log N)). The telescope of (i) gives
  N - O L3 - eta~_N = log2 x_s* - log2 x_{s*+N} <= log2 x_s*, since
  every orbit value is >= 1. On a window with O/N <= 1/L3 - eps the
  left side is at least eps L3 N - eta~_N, so
  eps L3 N <= log2 x_s* + eta~_N = log2 x_s* + o(N), which bounds N.
  Hence for every eps > 0 only finitely many anchored windows dip to
  density 1/L3 - eps, the liminf anchored density is >= 1/L3, and
  the rate clause is vacuous at every eps: persistent density dips
  are not the horn's substance; depth divergence is. L521(b)-(c)
  records the same dip finiteness.

The two horns are exhaustive by construction — H2 is a literal
existential and H1 its complement.

**(iii) The wall.** The dichotomy cannot be closed on the H2 side
by density or ledger bookkeeping alone, because H2's shape is
word-realizable: the germ-quiet family with parity word (1,1,0)^R —
witness walk 121 -> 182 -> 91 -> 137 -> 206 (-> 103) — has odd
density 2/3 > 1/L3 (certificate 3^2 > 2^3), depth at most 2 at
every point — the depth v(x) of a point is the length of the
leading 1-run of its T-word, and no 1-run of the family is longer
than 2 — so in particular pd-checkpoint depths <= 2, and value
factor (3/2)^2 (1/2) = 9/8 per period, so it climbs at top density
with bounded checkpoint depth — exactly H2's statistics, as a word.
The integer walk leaves the family at 103, whose T-word begins
1,1,1,0 (103 -> 155 -> 233 -> 350): 103 is a pd point of depth 3,
D3(103) = 9 = 3 v(103), so the cap is a statement about the
family, not about the extended integer walk. It is a combinatorial
shape, not an integral orbit tail; what it proves is a lower bound on
the required argument: any kill of G2' must read integral germ
lock-in against top-density words, not their statistics.

## The map of what remains

The amortization lemma — the full (W, Phi, m) supply for L24, hence
convergence — is NOT claimed, and decomposes exactly:

- G0 (cycles): on a nontrivial cycle Phi is periodic, so the
  cycle's Phi-minima are interface failure points; the lemma
  requires there is no nontrivial cycle. Named for honesty;
  external verified floors are cited, never tree-verified.
- G-div (no divergent orbit): AF being unconditional on divergent
  orbits, killing both horns kills divergence outright — G1 is the
  H1/cascade-tower gap, G2' the sharpened top-density gap, and the
  G3 assembly from the two kills is buildable.

Nothing about convergent orbits follows from anything above; the
m(n) sweep (finite for all odd n < 10^5, max m = 137 at n = 82411)
is a fence datum recording where the interface's m exists
empirically, never evidence. Wiring theorems around named open
shells are never citable as lemma progress.
