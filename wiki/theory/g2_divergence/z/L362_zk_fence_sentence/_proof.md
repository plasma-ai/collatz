---
name: theory/g2_divergence/z/L362_zk_fence_sentence/_proof
title: 'Proof of L362 (ZK+-: the G2''-Z fence sentence, sign-blind)'
desc: |
  Proof of L362: shared planks (sign preservation, telescoping
  aperiodicity, bounded implies eventually periodic), the plus side
  through the L346 supplier pin (J5(c) at drift 0; BK-2 balance as
  an independent second route), the elementary minus side
  (conjugation to the 3n-1 twin, the affine sign datum B(u) >= 0,
  the prefix inequality, and the outright cap z_n < 3z), and the
  upper-coding corollary at tail level via the two-adjacent-position
  discrepancy pattern.
tags: []
sources: []
created: 2026-07-24T01:53:06Z
updated: 2026-10-07T21:08:50Z
---

# Proof of L362 (ZK+-: the G2'-Z fence sentence, sign-blind)

***

Statement, conventions, and scope: see the claim index. Throughout,
T(x) = (3x+1)/2 for x odd, x/2 for x even; L3 = log2 3;
beta = 1/L3 = log_3 2; gamma in [0,1); W_gamma(n) =
floor((n+1) beta + gamma) - floor(n beta + gamma) for n >= 0.
beta is irrational: beta = a/b with a, b positive integers would
give 2^b = 3^a, impossible by parity (left side even, right side
odd, for a, b >= 1).

Two supplier rows are consumed by name and not re-proved here:
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] (filed in
this lane, tier 0; two clauses -- J5(c): at drift 0, no divergent
T-orbit has a Sturmian parity word of angle beta, at any phase; and
the BK-2 sentence: every positive T-orbit whose parity word is
1-balanced is bounded)
and [[theory/wall/strips/L320_pinch_width_classification/_index|L320]]
(filed thin under the wall's strips lane, tier 0; clause (c): the
width-L3 stratum of the pinch language is exactly the slope-1/L3
mechanical family, upper and lower codings, stated sign-blind). One
classical import is named:
a lower mechanical word of irrational slope is Sturmian --
aperiodic and 1-balanced -- at every intercept (Morse-Hedlund
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_5_3|§ 4 of the 1940 paper, every pole c]]
/ Lothaire
[[../library/lothaire_2002_algebraic_combinatorics_words/lemma_2_1_14|Lemma 2.1.14 with Theorem 2.1.5]]);
aperiodicity is re-proved independently in P1 below, so
the import is load-bearing only where the plus side's second route
consumes 1-balance.

## 0. Shared planks

**(P0) Sign preservation.** T maps positive integers to positive
integers and negative integers to negative integers, and T(x) = 0
only for x = 0. Check: for odd x >= 1, T(x) = (3x+1)/2 >= 2 > 0;
for even x >= 2, T(x) = x/2 >= 1; for odd x <= -1,
T(x) = (3x+1)/2 <= -1; for even x <= -2, T(x) = x/2 <= -1. A tail
of an orbit is itself the orbit of its start value, in the same
sign class.

**(P1) Aperiodicity of W_gamma.** The prefix ones-count of W_gamma
telescopes: o_n := sum_{m=0}^{n-1} W_gamma(m) =
floor(n beta + gamma) - floor(gamma) = floor(n beta + gamma)
(gamma in [0,1) makes floor(gamma) = 0). Hence
n beta + gamma - 1 < o_n <= n beta + gamma, so o_n/n -> beta. An
eventually periodic 0/1 word with period block of length p carrying
k ones has prefix ones-density k/p, rational. beta is irrational,
so W_gamma is not eventually periodic -- for any intercept.

**(P2) Bounded integral orbits are eventually periodic.** Suppose
an integral T-orbit does not tend to infinity in absolute value:
some bound M is revisited infinitely often, i.e. infinitely many
orbit values lie in [-M, M]. By P0 the orbit stays in one sign
class (or is identically 0), and there are finitely many integers
of that sign class in [-M, M], so some VALUE recurs; determinism of
T then makes the orbit, hence its parity word, eventually periodic.
An orbit tail whose parity word equals W_gamma is therefore
impossible for bounded orbits: it would contradict P1.

## 1. Plus side

Let the T-orbit of some x >= 1 have a tail whose parity word equals
W_gamma. By P0 the tail is the positive T-orbit of an integer
y >= 1 whose parity word from the start equals W_gamma.

*Case (a): the orbit of y is divergent* (values tend to +infinity).
By the classical import (or directly: W_gamma is a lower mechanical
word of irrational slope beta), the word W_gamma is Sturmian of
angle beta, at phase gamma. Supplier pin L346, clause J5(c), at
drift 0: no divergent T-orbit has a Sturmian parity word of angle
beta, at any phase. Contradiction.

*Case (b): the orbit of y is not divergent.* P2 applies (an orbit
in [1, infinity) that does not tend to +infinity revisits some
[1, M] infinitely often): the parity word is eventually periodic,
contradicting P1.

**Second route (independent wiring, same supplier).** W_gamma is
1-balanced (classical import). Supplier pin L346, BK-2 sentence:
every positive T-orbit with 1-balanced parity word is bounded. Then
P2 + P1 finish directly, with no case split. Both routes ride L346;
they consume different clauses of it.

This closes the plus side: no T-orbit of a positive integer has a
tail whose parity word equals W_gamma. QED (plus)

## 2. Minus side (elementary; no supplier)

Let the T-orbit of some x <= -1 have a tail whose parity word
equals W_gamma; by P0 the tail is the negative T-orbit of an
integer y <= -1.

**Lemma M1 (conjugation to the 3n-1 twin).** Define
T'(z) = (3z-1)/2 for z odd, z/2 for z even. Then for every integer
y: -T(y) = T'(-y), and parity(-y) = parity(y). Check: if y is odd,
-y is odd and T'(-y) = (-3y-1)/2 = -(3y+1)/2 = -T(y); if y is even,
-y is even and T'(-y) = -y/2 = -T(y). Consequently, with
z := -y >= 1, the negative T-orbit of y and the positive T'-orbit
of z are mirror images with the SAME parity word: the twin orbit of
z has parity word W_gamma from the start. T' preserves positive
integers (odd z >= 1: (3z-1)/2 >= 1; even z >= 2: z/2 >= 1), so the
twin orbit stays in [1, infinity).

**Lemma M2 (affine constant and its sign).** For c in {+1, -1} let
T_c(x) = (3x+c)/2 for x odd, x/2 for x even (so T = T_{+1},
T' = T_{-1}). Fix any 0/1 word u of length n with o ones and
suppose an orbit of T_c follows the parity pattern u for n steps
(letter 1 = odd value, letter 0 = even value). Then the n-step
composition is the affine map x -> (3^o x + c B(u)) / 2^n, where
B(u) is an integer >= 0 depending on u alone, defined by B = 0 for
the empty word and, reading u left to right with B_i the constant
after i letters, B_{i+1} = 3 B_i + 2^i if u_i = 1 and
B_{i+1} = B_i if u_i = 0. Proof by induction on i: if after i steps
the value is v_i = (3^{o_i} x + c B_i)/2^i, then a letter-1 step
gives v_{i+1} = (3 v_i + c)/2 = (3^{o_i + 1} x + c(3 B_i + 2^i)) /
2^{i+1}, and a letter-0 step gives v_{i+1} = v_i / 2 =
(3^{o_i} x + c B_i)/2^{i+1}. B_i >= 0 is immediate from the
recurrence, and the constant's dependence on c is exactly linear:
the twin's constant is -B(u) <= 0 while the plus map's is
+B(u) >= 0. This is the sign datum: the same +1 that feeds the plus
side's pricing makes the twin's affine constant nonpositive.

**Lemma M3 (prefix inequality and the cap algebra).** For every
gamma in [0,1) and n >= 0: o_n = floor(n beta + gamma) <=
n beta + gamma < n beta + 1. Multiplying by L3 (positive) and using
beta L3 = 1: o_n L3 < n + L3, i.e. 3^{o_n} < 2^{n + L3} = 3 * 2^n,
an exact integer inequality 3^{o_n} < 3 * 2^n (equivalently
3^{o_n} <= 3 * 2^n with equality impossible: 3^{o_n} = 3 * 2^n
forces o_n = 1, n = 0, but o_0 = 0).

**The cap.** Let z >= 1 have twin orbit with parity word W_gamma,
and write z_n for the n-th twin value, o_n ones among the first n
letters. By Lemma M2 with c = -1 and x = z:
z_n = (3^{o_n} z - B_n) / 2^n <= 3^{o_n} z / 2^n < 3z, by Lemma M3.
So the entire twin orbit lies in the finite set {1, ..., 3z - 1}:
divergence is impossible OUTRIGHT -- no pricing, no supplier. P2
(some value recurs, orbit eventually periodic) plus P1 give the
contradiction. QED (minus)

Together with the zero orbit (parity word 0^inf, ones-density
0 != beta), the two sides give the sentence: for every
gamma in [0,1), no T-orbit of a nonzero integer has a tail whose
parity word equals W_gamma. QED (theorem)

## 3. Corollary: upper codings and the stratum, at tail level

**(D1) Discrepancy pattern.** Fix gamma and consider the upper
coding U_gamma(n) = ceil((n+1) beta + gamma) - ceil(n beta + gamma).
Since beta is irrational, n beta + gamma in Z has at most one
solution n = n0 >= 0 (two solutions n > n' would give
(n - n') beta in Z). If there is none in the index range, ceil =
floor + 1 at every point and U_gamma = W_gamma letter for letter.
If n0 exists, ceil and floor differ at exactly the one POINT n0
(ceil = floor there, ceil = floor + 1 elsewhere); the letter at
position n reads both points n and n+1, so the LETTER codings
differ at exactly the two adjacent positions {n0 - 1, n0} (only
{0} when n0 = 0, position -1 not existing). At such a boundary
intercept the discrepancy is genuinely two-positional -- the floor
SEQUENCE differs at one point, the letter word at two positions.

**(Tails of mechanical words are mechanical.)** For any m >= 0,
W_gamma(n + m) = floor((n+1) beta + gamma') - floor(n beta +
gamma') with gamma' = {gamma + m beta} (fractional part): shifting
the index by m shifts the intercept by m beta mod 1. The same holds
for upper codings.

**(Corollary proof.)** Suppose a T-orbit tail of a nonzero integer
has parity word U_gamma. If U_gamma = W_gamma we are done by the
theorem. Otherwise shift past the discrepancy block: the tail
starting m = n0 + 1 letters later is again an orbit tail (P0), and
its parity word is U_gamma shifted by m, which by D1 agrees with
W_gamma shifted by m at EVERY position (all discrepancy positions
lie before m), i.e. equals the lower mechanical word at intercept
{gamma + m beta}. The theorem kills it. So no integral orbit tail
realizes any upper coding either. By supplier pin L320(c), the
width-L3 stratum is exactly the two-coding mechanical family;
hence no integral orbit tail realizes any word of the stratum --
the stratum is closed at TAIL level. (Tail level ONLY: nothing is
claimed about finite-window agreement; the per-scale window
program is the effective face, not this sentence.) QED (corollary)

## 4. Polarity receipt and why the minus side was invisible

The statement is sign-blind; the proof is not, and the +1 of 3x+1
is consumed on both sides with opposite polarity. On positives the
+1 is read inside the supplier's edge kill (supercritical poles on
the minus leaf; the affine constant +B(u) >= 0 is what the pricing
prices). On negatives, the SAME sign datum, transported through
the conjugation of Lemma M1, lands as the twin constant
-B(u) <= 0 -- and a nonpositive constant converts supply into an
outright cap (sec 2), so the twin needs no pricing at all. The
plus-side MECHANISM genuinely dies on the twin (its
universal-repulsion layer is false there, witnessed by the twin's known
cycles); that failure is periodic-stratum content, exempt here
because W_gamma is aperiodic (P1). Two deaths, one sentence.

## 5. Scope fences (loud)

- Slopes other than 1/L3: not covered by this claim.
- The positive-entropy shallow-horn language and the spray
  residual: untouched.
- The effective per-scale values-form program (finite windows, all
  value scales, computable floors): NOT delivered -- see the
  effective_face door; the budget half of that program is proved at
  the sibling claim L363, whose single remaining hypothesis for the
  canonical core is M1.
- Twin cycles (periodic words) are outside the killed class by P1;
  no sign-blind statement beyond the word-stratum exclusion is
  made.
