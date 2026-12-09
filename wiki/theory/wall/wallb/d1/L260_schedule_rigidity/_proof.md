---
name: theory/wall/wallb/d1/L260_schedule_rigidity/_proof
title: Proof of L260 (schedule rigidity)
desc: |
  Proof of L260 (schedule rigidity): the affine composite by letter
  induction, the odd-denominator fixed point and the words<->residues
  bijection giving the unique 2-adic realizer and rigidity, the
  three-line supercritical sign forcing with the negation-conjugacy
  census, the exact defect floor with attained tightness and the
  per-window segment corollary, the q-uniform sign law, and the
  c-signed sigma strengthening (involution, kill + inhabitation).
tags: []
sources: []
created: 2026-07-24T01:11:16Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L260 (schedule rigidity)

***

Throughout, T(x) = (3x+1)/2 for odd x, x/2 for even x; the parity
word records the parity before each step; w is a period-p word with
k ones. The q-analog replaces 3 by odd q >= 3; every step below is
q-uniform except where a census is named, and we write the q = 3
form.

## T1: the affine composite and the unique realizer

**Composite.** Induct on the letters of w. If the composite of the
first j letters is x -> (3^a x + c)/2^b, then a 1-letter (odd step)
maps it to (3^{a+1} x + 3c + 2^b)/2^{b+1} (apply x -> (3x+1)/2 to the
value), and a 0-letter doubles the denominator: (3^a x + c)/2^{b+1}.
After all p letters the composite is A_w(x) = (3^k x + c_w)/2^p, and
unwinding the recursion identifies c_w = sum over one-positions i of
3^{k_i} 2^i, where k_i counts the ones strictly after position i —
each 1-letter at position i contributes its 2^i denominator stack
multiplied by one factor 3 per later odd step.

**Fixed point.** 2^p - 3^k is odd (even minus odd), in particular
nonzero, so A_w(x) = x has the unique rational solution
x_w = c_w/(2^p - 3^k); oddness of the denominator makes x_w a 2-adic
integer-ring element wherever c_w is (a 2-adic unit denominator), so
x_w is well-defined in Z_2 with the same uniqueness.

**Words <-> residues.** For every l, the map sending a residue
r mod 2^l to the length-l parity word of its T-orbit is a bijection.
Induction on l: for l = 1 it is the parity itself; for the step,
fixing the first letter halves the residue class (the letter reads
r mod 2, and T maps the class {r, r + 2^l} mod 2^{l+1} onto a full
residue class mod 2^l, injectively per branch since both branches of
T are injective affine maps with denominator 2). (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Hence the set of
2-adic points realizing a fixed infinite word is a nested
intersection of single residue classes mod 2^l — at most one point.

**Uniqueness and realization.** T extends to Z_2 (parity is the
residue mod 2), and the bijection argument above runs verbatim on
2-adic points: a point's first l letters depend only on its residue
mod 2^l. The residue classes realizing the length-l prefixes of
w^inf are nonempty (by the bijection) and nested (agreement to l + 1
implies agreement to l), so they meet in exactly one point y of Z_2,
and y realizes w^inf. Since w^inf has period p, T^p(y) also realizes
w^inf, so T^p(y) = y by that uniqueness. The first p letters of y are
w, so T^p acts on y through the branches of w: T^p(y) = A_w(y). Hence
A_w(y) = y, and y = x_w by the uniqueness of the fixed point. So x_w
realizes w^inf and is its unique 2-adic realizer; the machine legs
check the parity consistency to depth 26 on every census word.

**Rigidity.** Let a positive-integer T-orbit have word eventually
equal to w^inf, say from step s on. The tail integer x_s is a 2-adic
realizer of w^inf, hence x_s = x_w. Then A_w(x_s) = x_s, and the p
steps from x_s return the orbit to x_s: the orbit is a cycle from
step s on. (Eventually-periodic word => eventually a cycle.)

## T2: the supercritical sign theorem

Supercritical means 3^k > 2^p; equality is impossible (3^k odd,
2^p even), so with k >= 1 we have c_w >= 1 > 0 (a nonempty sum of
positive terms) while 2^p - 3^k < 0, forcing x_w < 0. A positive
integer whose word is eventually w^inf would, by rigidity's
identification, EQUAL the negative x_w — impossible since positive
orbits stay positive. So no positive integer realizes any
supercritical periodic schedule, even eventually.

**Where the supercritical realizers live.** The negation x -> -x
conjugates T on the negative integers to the 3n-1 map
T_-(y) = (3y-1)/2 on odd y, y/2 on even y, over the positive
integers (substitute x = -y in both branches). So negative integer
realizers of supercritical schedules are exactly (minus) the 3n-1
cycles realizing those schedules. Census, fenced at p <= 12 (all
8190 words of period 1 through 12): the negative integer realizers
are precisely the full member sets of the three known 3n-1 cycles —
{1} at (1)^inf (x_w = -1), {5, 7, 10} at the rotations of
(1,1,0)^inf (x_w in {-5, -7, -10}; worked core:
x_w = 5/(2^3 - 3^2) = 5/(8 - 9) = -5), and the 11 members of the
11-step 17-cycle (7 ones, 3^7 = 2187 > 2048 = 2^11) — each member
realizing its own rotation of the cycle word. The fence is loud: the
census is a p <= 12 datum, not a completeness claim beyond it.

## T3: the exact defect floor

Let w be supercritical with x_w = -a/d in lowest terms, a, d > 0 (d
odd automatically — it divides the odd 3^k - 2^p). Suppose a
positive integer x's word agrees with w^inf to length l. Agreement
to length l pins x's residue: by the words<->residues bijection, x
and x_w lie in the same residue class mod 2^l, i.e.
2^l | d x + a (clear the denominator; d is odd, so no 2-adic
information is lost). Since d x + a > 0, divisibility gives
magnitude: 2^l <= d x + a, i.e. l <= log2(d x + a).

**Tightness.** For w = (1,1,0)^inf (a = 5, d = 1): x = 2^l - 5
satisfies x ≡ -5 mod 2^l, so it agrees to at least l, and the
agreement is EXACTLY l (the (l+1)-th letter differs — machine-checked
at l in [3, 60] and l = 180 by two independent word evaluators), with
d x + a = x + 5 = 2^l attained. The floor cannot be strengthened
without losing tightness. Phase-uniform form: the three rotations of
(1,1,0) have realizers -5, -7, -10, so agreement with ANY phase obeys
2^l <= x + 10.

**Per-window corollary (segment reading).** Fix a supercritical w
and a positive orbit window of N steps from x_s with o_j odd steps
before step j and ones-density alpha = O/N. Two exact legs:

1. Block cap: every maximal agreement block starting at value x_b
   with length l_b has 2^{l_b} <= d x_b + a (the floor above).
2. Growth ledger: odd steps have x' + 1 = (3/2)(x + 1) EXACTLY and
   even steps shrink x + 1, so 2^{o_j} (x_j + 1) <= 3^{o_j} (x_s + 1)
   for every j in the window.

Combining, l_b <= log2(x_s + 1) + o_b (L3 - 1) + log2(d + a), a
uniform cap B on block length inside the window. The window splits at
defects into segments of length <= B + 1 — a maximal agreement block
plus its terminating defect step, or a bare zero-agreement position
(possible only when every rotation of w starts with the same parity,
e.g. the all-ones profile; for (1,1,0)-type profiles whose rotations
start with both parities every position lies in a block, and the
count is the block-transition count). Pigeonhole on the segments: the
defect count is at least N/(B + 1) - 1 =
N/(log2(x_s + 1) + alpha N (L3 - 1) + log2(d + a) + 1) - 1, which
tends to 1/(alpha (L3 - 1)) - 1 as N grows — a positive constant per
window (alpha <= 1 < 1/(L3 - 1)), independent of N. Exhibit:
x_0 = 2^60 - 5, N = 3000 gives 1447 agreement blocks against the
(1,1,0) phase family with maximal block 60, the constructed prefix
and never again.

## T4: general q

The sign argument used only c_w > 0 and the sign of the denominator,
so it is q-uniform: q^k > 2^p forces x_w^{(q)} = c_w^{(q)}/(2^p - q^k)
< 0 for every odd q >= 3. Censuses fenced at p <= 8: at q = 5 the
negative integer realizers are {-1, -2}, the negation of the 5n-1
cycle {1, 2}; at q = 9 they are {-1, -2, -4}, the negation of the
9n-1 cycle {1, 4, 2}.

## T2-sigma: the both-signs law

Run the composite induction with c in {+1, -1} in place of +1: the
c-signed map T_c(x) = (3x + c)/2 on odd x, x/2 on even x, composes
over w to A^c_w(x) = (3^k x + c c_w)/2^p with the SAME c_w — each
1-letter contributes its term multiplied by c, linearly. The unique
fixed point is x_w(c) = c c_w/(2^p - 3^k), giving the involution
x_w(-c) = -x_w(c) and, for k >= 1, the sign law
sign(x_w(c)) = c sign(2^p - 3^k).

Read as kill + inhabitation. Kill (both signs): a positive integer
periodic core at c = +1 must have x_w(+1) > 0, forcing 2^p > 3^k —
subcritical only; at c = -1 it forces supercritical only. The
hypothesis is sign-free — the schedule is quantified with no
reference to c — and the sigma-swap c -> -c flips the criticality
side via the involution. Inhabitation (both sides, census
witnesses): {1, 2} realizes the subcritical (1, 0) at c = +1; {1},
{5, 7, 10} and the 17-cycle realize their supercritical words at
c = -1 (equivalently, as negative integers under T). Per-schedule
existence is NOT part of the law: the subcritical (1, 0, 0) has
x_w = 1/5, no integer core. The 17-cycle cell also carries the L157
contact: its realizer denominator at (k, p) = (7, 11) is
2^11 - 3^7 = -139, the consumption-necessity factor up to sign.

## What the theorem does not do

T3 bounds agreement with each FIXED periodic profile at logarithmic
length, forcing Omega(1) defects per window; the H2 pinch tolerates
O(log N) defect density, so no contradiction with word-level
realizability of near-supercritical words is produced or claimed —
G2' is sharpened (a killer must read the aperiodic bulk, and the
sign coordinate at the periodic cores is now a theorem), not closed.
Adaptive profiles and the entropy class are untouched by T3. The
census legs are fences; in particular "positive realizers = {1, 2}"
at p <= 12 says nothing about a nontrivial 3n+1 cycle, which would
be a subcritical realizer at its own (much larger) period.
