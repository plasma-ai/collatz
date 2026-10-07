---
name: theory/g2_divergence/b2/L437_tao_grade_boundary/_proof
desc: |
  Proof of L437 (Tao-grade boundary): the ray-absorption lemma with
  explicit constants; TaoCC for S*, S_W, and every S_W(m) via the
  externally cited Tao theorem and an explicit convention bridge;
  the full-grade Ax4/Ax5 theorems for the m-variants, uniform in m;
  and the two kill lemmas -- o(log N)-tight counting excludes
  eventually-periodic-itinerary divergence at full depth
  intrinsically and at bounded depth for S*-type adjunctions.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T20:09:34Z
---

# theory/g2_divergence/b2/L437_tao_grade_boundary/_proof

***

Setting per the statement: class A and Ax1-Ax3 per
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]; Ax4/Ax5, class
A+, and the derived lemmas (L1)-(L5) per
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433]]; TaoCC per
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]] (T3); the
compliance verdicts per
[[theory/g2_divergence/b2/L435_tao_axiom_compliance/_index|L435]]; the
witnesses S* per
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] and S_W,
S_W(m) per [[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]].
The sole external input is Tao's almost-bounded-values theorem
(arXiv 1909.03562), consumed in Step 3 of (alpha-3) below, and through
that step in (alpha-4), in the form: for every
f : Z_{>=1} -> R_{>0} with f(N) -> infinity, the minimum value of the
Collatz orbit of N is below f(N) for almost all N in logarithmic
density -- the positive-f case of the source's statement, which takes
any real-valued f. The convention bridge in that step makes
the consumption robust to which of the three orbit conventions
(full map C, shortcut map T, Syracuse map) the statement carries,
and to whether "almost all" ranges over odd integers or all.

## (alpha-1): full compliance with a divergent family

Conjunction of two cited theorems: L435 (e) (S* satisfies Ax4 with
the fiat ghost phase and Ax5 with C4 = 13, all k and m, range-free)
and L34 (b) (the ghost family {g_i} is infinite, strictly
monotonically divergent, with constant itinerary V_k(g_i) = 1^k for
all i, k). QED.

## Proof of (alpha-2): ray absorption

Let S, R, h, H be as in the statement. Throughout, use
1 <= N^(1/2) and ln N <= 2 N^(1/2) for N >= 1, so
h(N) <= H (1 + ln N) <= 3 H N^(1/2).

**Ax1.** The counting axiom's population gains exactly h(N) points
below N, so the counting error grows by at most 3 H N^(1/2):
constant C0 + 3H.

**Ax2.** By hypothesis, the ray sizes obey the branch geometry.

**Ax3 and Ax5.** Every (w, c)-box count over the union differs from
the same count over S by at most the number of adjoined points below
N, i.e. by at most h(N) <= 3 H N^(1/2); the box targets
N 2^(-k) 3^(-m) are unchanged. Constants C2 + 3H and C4 + 3H.

**Ax4.** Extend theta to R by theta(y_0) := 0 and forward by Ax4's
rule read off pi(y_i): theta(y_{i+1}) := theta(y_i)/2 if
pi(y_i) = 0, and theta(y_{i+1}) := (3 theta(y_i) + beta)/2 if
pi(y_i) = 1 (division by 2 is exact in Z_3). A ray has exactly one
successor per point, no merges with S, and no cycles, so this
forward recursion is a well-defined total extension, and Ax4's rule
holds at every point of the union by construction; beta is
unchanged. (This is the trivially consistent case of the forced-tree
propagation that
[[theory/g2_divergence/b2/L436_forced_phase_procedure/_index|L436]] runs on
arithmetic members: with no cycle to pin theta and no odd genuine
preimages to constrain it, every seed value is admissible.)

**Log measure, geometric case.** If s(y_i) >= A rho^i then

    sum_{i >= 0} 1/s(y_i) <= (1/A) sum_{i >= 0} rho^(-i)
                           = rho / (A (rho - 1)) < infinity,

so by L433 (L3) the ray has log density 0. QED.

**Interpretation (why absorption is structural).** Every input in
L434's consumption map is one of: an aggregate count with
N^(1/2)-grade slack (Ax1, Ax3, Ax5) -- which tolerates a log-sized
ray; a pointwise rule an abstract ray can obey by fiat (Ax2 by
choosing sizes, Ax4 by the extension above); or system-independent
(the character-sum import). Absorption is therefore a property of
the interface's shape, not an accident of S*.

## Proof of (alpha-3): S* satisfies TaoCC verbatim

Write X = N-part disjoint-union G per L34: the N-part carries the
genuine shortcut map T on Z_{>=1} with s = id, and G is the ghost
ray.

**Step 1 (ghosts are log-null).** By L34 (b), d_i >= 4 (5/4)^i, so

    sum_{i >= 0} 1/d_i <= (1/4) sum_{i >= 0} (4/5)^i = 5/4 < infinity;

by L433 (L3) the ghost family -- hence any subset of it -- has log
density 0.

**Step 2 (reduction to monotone f).** Given f -> infinity, set
f~(n) := min_{m >= n} f(m). The minimum is attained: f(m) ->
infinity means only finitely many m have f(m) below any fixed bound.
Then f~ is nondecreasing, f~ <= f, f~ -> infinity, and
{n : inf-orbit >= f(n)} is contained in {n : inf-orbit >= f~(n)}. It
therefore suffices to prove the bad set log-null for monotone f.

**Step 3 (the external theorem, with convention bridge).** The cited
theorem is [[../library/tao_2019_almost_all_orbits/theorem_1_3|Theorem 1.3]]
(held arXiv:1909.03562v7, printed/file page 3): for each
f: N+1 -> R tending to +infinity, Col_min(N) < f(N) for
logarithmic-density almost all positive integers N. Here Col is C
(odd 3N+1, even N/2), and the minimum includes time zero. Thus
the C-to-T case below matches the source convention; the other
cases remain convention comparisons. The source statement and
definitions are author claims checked, not proof verified; this
source pin does not independently check the following bridges:

- **C vs T.** The T-orbit of n is contained in the C-orbit
  (T collapses each odd step of C with the following halving), and
  every C-orbit value outside the T-orbit is 3x + 1 for some odd
  T-orbit value x, hence exceeds x: the minima over the two orbits
  are EQUAL.
- **Syr vs T (odd n).** Consecutive Syracuse values are joined
  inside the T-orbit by pure halvings, and the interpolated values
  (3n' + 1)/2^i, i < v (v the full 2-valuation), all exceed the
  Syracuse value they descend to: the T-orbit minimum is at most the
  Syracuse-orbit minimum. So a Syracuse-convention statement
  transfers to T with the same f.
- **Odd-to-all extension (if "almost all" ranges over odds).** For
  even n write n = 2^e n' with n' odd: the T-orbit of n contains
  that of n', so inf-orbit(n) <= inf-orbit(n'), and
  f~(n') <= f~(n) by monotonicity: n bad implies n' bad. Log
  measure: each bad even n <= N contributes 1/n = 2^(-e)/n' with its
  odd part n' <= N bad, so

      sum_{n <= N even bad} 1/n
        <= sum_{e >= 1} 2^(-e) sum_{n' <= N odd bad} 1/n'
        = sum_{n' <= N odd bad} 1/n',

  and log-null odds force log-null evens.

Hence {n in the N-part : inf_t s(T^t n) >= f~(n)} is log-null.

**Step 4 (combine).** The S*-bad set for f is contained in
(N-part bad set for f~) union G; both are log-null (Steps 1-3), a
finite union of log-null sets is log-null, and S*'s log-density
normalization is the same ln N up to L433 (L3)'s additive constant.
TaoCC(S*) holds. QED.

**No-go corollary.** Any statement Q with S* |= Q cannot entail "the
divergent set is empty", since S*'s divergent set is nonempty
(L34 (b)). By (alpha-1) and TaoCC(S*), Q may include every
consequence of Ax1-Ax5 at their stated slacks and TaoCC itself. This
extends L34 (c)'s no-go from Ax1-Ax3-grade inputs to Tao-grade
inputs including the conclusion's full strength.

## Proof of (alpha-4): S_W and every S_W(m) at full grade

**Ax4/Ax5 for S_W.** Cited: L435 (f) -- theta = the index conjugacy
(theta(5n) := n on the F-track, theta(g(n)) := n on the G-track),
beta = 1, is a theorem, and Ax5 holds in tight form with error <= 7,
all k and m, range-free.

**TaoCC(S_W).** Fix f -> infinity and reduce to monotone f~ as in
Step 2 above. Per L49's construction, S_W's F-track is
F = 5 Z_{>=1} with T(5n) = 5 T0(n), and its G-track is the
order isomorphism g onto the non-multiples of 5, with
T(g(n)) = g(T0(n)), |g(y) - 5y/4| <= 1, and g(n) >= n (a strictly
increasing map Z_{>=1} -> Z_{>=1}).

- **F-track.** x = 5n has orbit values 5 T0^t(n), so
  inf-values(x) = 5 inf-values_{T0}(n). If x is bad
  (inf >= f~(5n) >= f~(n)), then n is genuine-bad for
  f'(n) := f~(n)/5 -> infinity. Log measure:

      sum_{5n <= N, n bad} 1/(5n)
        <= (1/5) sum_{n <= N, n f'-bad} 1/n,

  log-null by Step 3's citation.

- **G-track.** x = g(n) has orbit values g(T0^t(n)) with g
  order-preserving, so inf-values(x) = g(inf_{T0}(n)) <=
  (5/4) inf_{T0}(n) + 1. If x is bad then (using g(n) >= n and
  monotonicity, f~(g(n)) >= f~(n)) n is genuine-bad for
  f''(n) := max((4/5)(f~(n) - 1), 1) -> infinity. The max keeps f''
  POSITIVE, as the consumed form above takes f (Theorem 1.3 itself
  takes any real-valued f) -- the raw (4/5)(f~ - 1) is
  <= 0 wherever f~ <= 1 -- and costs nothing: orbit values lie in
  Z_{>=1}, so inf_{T0} >= 1 unconditionally and the bad-set
  inclusion survives on the finite segment where the max binds. Log
  measure: g(n) >= n gives

      sum_{g(n) <= N, n bad} 1/g(n)
        <= sum_{n <= N, n f''-bad} 1/n,

  log-null again.

The union of two log-null sets is log-null: TaoCC(S_W) holds.

**The m-variants at full grade.** Fix m >= 3. Per L49's
construction: U_G := {x : x = 1 or 2 mod 4m}, U_F := its complement;
phi_G(2j - 1) = 4m(j - 1) + 1 and phi_G(2j) = 4m(j - 1) + 2;
phi_F(n) = 4mQ + i + 2 for n = (4m - 2) Q + i, i in [1, 4m - 2].
Both are strictly increasing, parity-preserving bijections onto
their tracks, the tracks partition Z_{>=1}, and
T(phi(n)) = phi(T0(n)), pi(phi(n)) = n mod 2 on each track. The true
cycle is phi_G({1, 2}) = {1, 2} and the planted cycle is
phi_F({1, 2}) = {3, 4}.

- **Ax4, theorem, beta = 1, uniform in m.** theta(phi_G(n)) := n =:
  theta(phi_F(n)) is well defined (the track images partition X);
  parity preservation gives pi = index parity, so Ax4's two clauses
  become exactly T0's two branches on indices via the conjugacy:
  for n even, theta(Tx) = T0(n) = n/2 = theta(x)/2; for n odd,
  theta(Tx) = T0(n) = (3n + 1)/2 = (3 theta(x) + 1)/2. The same
  one-line verification as for S_W; no constant depends on m.
- **Ax5, theorem, error <= 7 uniform in m, all k and m',
  range-free.** V_k(phi(n)) is the genuine T0 k-word of the index n
  and theta_{m'}(phi(n)) = n mod 3^{m'}, so, writing
  N_G := #(U_G cap [1, N]) and N_F := #(U_F cap [1, N]) (with
  N_G + N_F = N exactly, the tracks partitioning [1, N], and each
  track population an exact initial segment of indices since phi is
  increasing):

      count(w, c, N) = cnt_{T0}(w, c, N_G) + cnt_{T0}(w, c, N_F),

  where cnt_{T0}(w, c, M) counts n <= M with genuine k-word w and
  n = c mod 3^{m'}. The tight CRT theorem L435 (a) bounds each
  summand's deviation from M 2^(-k) 3^(-m') by 3, so the total
  deviation from N 2^(-k) 3^(-m') is at most 6, stated <= 7 -- the
  same constant as S_W, independent of m.

- **TaoCC(S_W(m)).** Reduce to monotone f~ as in Step 2. From the
  exact formulas, phi_G(y) <= 2my (both parities: 4m(j-1) + 1 <=
  2m(2j - 1) and 4m(j-1) + 2 <= 2m(2j)) and phi_F(y) <=
  (2m/(2m - 1)) y + 2 <= (6/5) y + 2 for m >= 3; both maps are
  strictly increasing Z_{>=1} -> Z_{>=1}, so phi(n) >= n. A bad
  x = phi(n) has phi(inf_{T0}(n)) = inf-values(x) >= f~(x) >=
  f~(n), so n is genuine-bad for f_G := f~/(2m) (G-track) resp.
  f_F := max((5/6)(f~ - 2), 1) (F-track), both -> infinity and both
  POSITIVE, as the consumed form above takes f (f_G is positive outright;
  the raw (5/6)(f~ - 2) is <= 0 wherever f~ <= 2, so cap at 1 --
  the cap costs nothing since orbit values lie in Z_{>=1}, hence
  inf_{T0} >= 1 unconditionally and the bad-set inclusion survives
  on the finite segment where the cap binds). Log measure transfers
  by 1/phi(n) <= 1/n, log-null twice by Step 3's citation, and the
  union of two log-null sets is log-null.

With L49 (e)'s bad-set lower density >= 1 - 1/(2m) >= 1 - 1/m, the
meta-corollary follows: for each epsilon > 0 the member S_W(m) with
2m > 1/epsilon is full-Tao-grade with bad-set lower density
>= 1 - epsilon, so no statement derivable from Ax1-Ax5, nor TaoCC
itself, forces any nontrivial density bound on the model bad set.
QED.

## Proof of (beta-1): intrinsic kill at full depth

Let x have a divergent orbit (s(T^t x) -> infinity) whose itinerary
is eventually periodic: for t >= t_0 the itinerary of T^t x is the
shifted periodic word u^infinity, period p, with a ones per period.

**Preliminary: a >= 1 and 3^a > 2^p.** If a = 0, every step past
some t_1 is on the even branch; since s -> infinity, choose
t_1' >= t_1 with s(T^t x) > 2 C1 + 1 for all t >= t_1'. The point
y := T^{t_1'} x visits {pi = 1} never, so L433 (L2) gives
inf_n s(T^n y) <= 2 C1 + 1 -- contradicting that every tail value
exceeds 2 C1 + 1. So a >= 1. If 3^a < 2^p, Ax2 gives per period
s(T^{t+p} x) <= (3^a/2^p) s(T^t x) + p C1 (3/2)^p (one step is
s(Tx) <= m s(x) + C1 with branch factor m; composing p steps
multiplies the factors to 3^a/2^p and inflates each additive C1 by
at most (3/2)^p): a contraction with bounded additive term keeps
the block-start sizes bounded, contradicting divergence. And
3^a = 2^p is impossible by parity. So 3^a > 2^p.

**Step 1 (log-many orbit points below N).** The orbit visits no
point twice (a repeat forces the ORBIT eventually periodic, hence
bounded). For each level ell with 2^ell >= max(s(x), 2 C1), let
n_ell := the last n with s(T^n x) <= 2^ell -- well defined:
divergence makes {n : s <= 2^ell} finite, and it is nonempty since
it contains n = 0 when 2^ell >= s(x). If n_ell = n_{ell+1} =: n,
then s(T^{n+1} x) > 2^(ell+1) (all indices past n_{ell+1} exceed
2^(ell+1)) while s(T^n x) <= 2^ell; but Ax2 caps one step at

    s(T^{n+1} x) <= (3/2) s(T^n x) + C1
                 <= (3/2) 2^ell + (1/2) 2^ell = 2^(ell+1)

(using C1 <= 2^ell / 2): contradiction. So the n_ell are strictly
increasing in ell, giving, for N >= max(s(x), 2 C1)^2, at least
log2(N) - c_x distinct orbit points with s <= N, where
c_x := log2 max(s(x), 2 C1) + 2.

**Step 2 (pigeonhole into p words).** Discard the at most t_0 points
with n_ell < t_0. Each remaining point T^n x has, at EVERY depth k,
its k-itinerary determined by n mod p (the k-prefix of the shifted
periodic tail): at most p distinct words per depth. Some word w* at
depth k := ceil(log2 N) collects at least
(log2 N - c_x - t_0)/p of the points.

**Step 3 (budget).** Tight(h, full) at depth k = ceil(log2 N):

    count(w*, N) <= N 2^(-k) + h(N) <= 1 + h(N).

But Step 2 gives count(w*, N) >= (log2 N - c_x - t_0)/p. With
h(N) = o(log N) the two are incompatible for N large. QED.

**Remark (joint refinement).** If S also satisfies Ax4, the same
points' phases theta_m(T^n x) stabilize (L433 (L1)'s stabilization)
to at most p values cyclically once at least m ones lie behind them
-- all but O_x(m) of the points -- so the concentration lands in a
single JOINT box and the joint tight variant is violated the same
way: a 3-adic phase cannot rescue a periodic ray from tight
counting. (The evidence exercises this mechanism on the block word
u = (1, 1, 0): the period fold is X -> (9 X + 5)/8 with unique
3-adic fixed point -5, and the block-start phases converge to it at
exact rate v3(theta_t + 5) = 2t + v3(theta_0 + 5).)

## Proof of (beta-2): adjunction kill at bounded depth

Let R have period p, a ones per period, 3^a > 2^p (the L34 (d)
family), with block-start sizes b_t (the sizes at the start of each
period). Upper growth (Ax2 with C1 = 1 for the ceiling
construction, or any fixed C1): composing one period as in the
preliminary above,

    b_{t+1} <= q b_t + D_u,  q := (3/2)^a (1/2)^(p-a) = 3^a/2^p > 1,

with additive term D_u <= p C1 (3/2)^p. Set
K := D_u/(q - 1) > 0; then b_{t+1} + K <= q (b_t + K), so
b_t <= q^t (b_0 + K), and the number of block starts with size <= N
is at least

    #{t : q^t (b_0 + K) <= N} >= (log2 N)/(log2 q) - c_u'

with c_u' := log2(b_0 + K)/log2 q + 1: at least
c_u log2 N - c_u' ray points below N with c_u := 1/log2(3^a/2^p) >
0, explicit and u-dependent (unbounded as 3^a/2^p -> 1+, matching
L34 (d)'s constants). Every block start has itinerary exactly
u^infinity, so at any fixed depth k in K's range all of them lie in
the SINGLE word w~ := the k-prefix of u^infinity. The base S0 alone
satisfies |count_{S0}(w~, N) - N 2^(-k)| <= h0(N) = O(1) (e.g. any
Level-M member via L435 (a)-(b)'s tight CRT), so the union's
deviation at (w~, N) is

    count_S(w~, N) - N 2^(-k)
      >= count_R(w~, N) - h0(N)
      >= c_u log2 N - c_u' - h0(N),

which exceeds any h(N) = o(log N) for N large: Tight(h, K) fails at
depth k. For S* itself (u = (1), p = a = 1, w~ = 1^k): every ghost
has V_k = 1^k (L34 (b)) and L435 (e) at m = 0 gives
count_G(N) >= (17/10) log2 N - 6 for N >= 4 (for N <= 3 the right
side is negative and the bound is trivial), while the N-part's tight
CRT (L435 (a)) bounds its deviation by 3, so

    count(1^k, N) - N 2^(-k) >= count_G(N) - 3
                             >= (17/10) log2 N - 9.

QED.

## (beta-3): scope

The consumption map of L434 feeds Tao's mechanism aggregate counts
at N^(1/2)-grade slack (Ax1, Ax3, Ax5 at bounded depth), pointwise
geometric rules (Ax2, Ax4), and the abstract character-sum import.
By (alpha-2), any member satisfying all of these absorbs every
expanding ray with room to spare -- the adjunction changes constants
only. Since the adjunction of an L34 (d) ray destroys
Tight(o(log N), K) at every fixed depth (beta-2) while preserving
every Tao-consumed axiom, no conjunction of the consumed inputs
implies Tight(o(log N), *) in either form. So the statistical input
that kills the ghost mechanism (beta-1, beta-2) is strictly finer
than anything the Tao argument consumes; arithmetic members satisfy
the killer form with h = O(1) (L435 (a)), so the tight class
separates every arithmetic member from every S*-type witness -- the
counting-side twin of L35 (iii)'s arithmetic kill of exactly the
same divergence shape, by an independent mechanism. QED.
