---
name: theory/models_computation/L497_m3_survival_growth_floor/_proof
desc: |
  Proof of L497: the word identity (jump levels = Beatty steps of
  log_m 2), the breakpoint partition of the circle whose L+1
  interval blocks cover every window of the driving word, shift
  monotonicity of column sums by an injective path shift,
  saturation at excess |w|, and the chaining step that converts the
  worst-window floor B into N_m(k) >= B^floor((k-1)/L) for all k.
tags: []
sources: []
created: 2026-07-23T17:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L497_m3_survival_growth_floor/_proof

[[theory/models_computation/L497_m3_survival_growth_floor/_index|..]]

***

Notation as in the statement: survivor words, N_m(k), the excess
recursion with matrices M_0 and M_1, theta' = log_m 2,
f(j) = floor(j theta'), s_j = f(j) - f(j-1), and P(d) = {d theta'}.
Throughout, nu(j) denotes the least a >= 0 with m^a > 2^j, so a
level-j survivor's ones-count a_j satisfies a_j >= nu(j) and the
excess is e = a_j - nu(j).

**Lemma 0 (word identity).** nu(j) = f(j) + 1: by definition of the
floor, m^{f(j)} <= 2^j < m^{f(j)+1}, and equality m^a = 2^j is
impossible for j >= 1 by parity. Hence the jump indicator
s_{j+1} = nu(j+1) - nu(j) = f(j+1) - f(j) is 1 exactly when
floor((j+1) theta') steps, i.e. when {j theta'} >= 1 - theta'; and
1 - theta' = P(-1) since 0 < theta' < 1. This is the window display
of statement (i) at i = 1; the general i is the same assertion read
at j + i - 1.

**Statement (i) (partition coverage).** For i = 1..L, the letter
map x -> [ {x + (i-1) theta'} >= P(-1) ] on the circle is the
indicator of the arc [P(-1), 1) pulled back by the rotation through
(i-1) theta'; its discontinuities are the preimages of the arc
endpoints P(-1) and P(0) = 0, namely P(-i) and P(-(i-1)). Over
i = 1..L these discontinuities exhaust exactly the breakpoint set
{P(0), P(-1), ..., P(-L)}, so the window map
x -> (letters 1..L) is constant on each open cell of the breakpoint
partition. No occurring point P(j), j >= 1, is a breakpoint:
P(j) = P(-i) would force (j+i) theta' integral, i.e.
2^{j+i} = m^n with j + i >= 1, impossible by parity. Hence every
occurring window is the block of the cell containing P(j), and the
L+1 interval blocks (one per cell, evaluated at the cell's left
endpoint P(-c) displaced infinitesimally right: letter i is 1 iff
the index y = i - 1 - c satisfies y = -1 or P(y) > P(-1)) form an
exact superset of the windows occurring anywhere in the word. All
comparisons P(d) vs P(e) reduce to the sign of
(d - e) theta' - (f(d) - f(e)), i.e. to the exact integer
comparison of 2^{d-e} against m^{f(d)-f(e)}; equality of distinct
indices is impossible, again by parity. QED (i).

**Statement (ii) (shift monotonicity and saturation).** Map each
surviving L-step path from starting excess e to a path from e + 1
by shifting every visited excess up by 1. Step legality is
translation-invariant (M_0 moves e to {e, e+1}; M_1 moves e to
{e-1, e}), the shifted path never visits a negative excess, and it
never stands at excess 0 when an M_1 down-step would kill it unless
the original already died -- so the shifted path survives. The map
is injective (shift back down), whence
colsum_e(w) <= colsum_{e+1}(w). For e >= |w|: death requires
standing at excess 0 with a jump letter remaining, i.e.
e - (down-moves so far) = 0 with a down-move still available; only
the |w| jump letters offer down-moves, so this is impossible when
e >= |w|, no path dies, and every step doubles the extension count:
colsum_e(w) = 2^L. Strictness at e = |w| - 1 (the all-down path
through the jumps dies) is not needed by the chain below; the
machine checks it on every block as a vacuous-pass guard. QED (ii).

**Statement (iii) (floor and chaining).** Fix j >= 1 and let w be
the window occurring at j. The level-(j+L) excess vector is
g_{j+L} = W g_j with W the window transfer product, all entries
nonnegative, so N_m(j+L) = sum_e colsum_e(W) g_j(e)
>= colsum_0(w) N_m(j) by (ii), >= B N_m(j) by (i), with
B = B(m, L) the minimum of colsum_0 over the L+1 interval blocks
(w is one of them). Chaining from k0 = 1 with N_m(1) = 1 gives
N_m(1 + nL) >= B^n. N_m is nondecreasing in the level (per level,
mass' = 2 mass - death and death <= g(0) <= mass), so for any
k >= 1, taking n = floor((k-1)/L) (so 1 + nL <= k):
N_m(k) >= B^n. For the display forms, B >= 1 and
n = floor((k-1)/L) >= (k-L)/L give N_m(k) >= (B^(1/L))^(k-L); the
certified integer inequalities B(3, 512) * 10^512 > 19^512 and
B(5, 256) * 50^256 > 99^256 convert this to
N3(k) >= (19/10)^(k-512) and N5(k) >= (99/50)^(k-256), and the
liminf display follows from the first. QED (iii).

**Statement (iv)** is (iii) at m = 3 together with
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]'s
upper bound N3(k) <= r3^k, restated as one two-sided display.

**Why this route.** The all-k quantifier is carried entirely by
(i): the partition argument covers every window of the infinite
word, so the finitely many enumerated blocks are a certified
superset -- no finite inspection of the word masquerades as a
uniform claim. For fixed m the constants L and B are absolute, with
no hidden dependence on k. The evidence's containment sweep is a
consistency test of the enumeration, not the coverage proof.

**Where the slack lives.** The floor takes the WORST window
uniformly at every position and starts every window at the worst
admissible excess (e = 0, by (ii) the minimizer). Both relaxations
discard structure: occurring windows repeat with Sturmian
frequencies rather than adversarially, and the excess distribution
at a window boundary is not concentrated at 0. Any strict
improvement of the certified floor must consume one of these two --
see the beat_the_worst_window door.
