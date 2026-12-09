---
name: theory/wall/wallb/d2_d3/L197_entry_blindness/_proof
title: Proof of L197
desc: |
  Proof of L197: the s2 degeneracy, the entry-blindness mechanism,
  the five legs of the s2a kill at each mechanized (a, c), the two
  contradictions (c < 1 via the in-climb anchor, c >= 1 via the
  chain2 overshoot family), the a = 1 note, and the which-wall
  reading.
tags: []
sources: []
created: 2026-07-24T03:05:00Z
updated: 2026-12-09T08:11:30Z
---

# Proof of L197

***

Setting as in the claim: q = 3, T the shortcut map, R the MARF
potential over (m, U_PRIMARY). The schedules read the start's
2-adic potential: s2 is k(x) = c nu2(x+1), and its repair s2a is
k(x) = a + c nu2(x+1) with offset a >= 1 (a in {2, 3, 6} and
c in {1/2 floored, 1, 2} mechanized). Every response below is
derived symbolically and machine-asserted on the committed grids;
Delta R denotes the scheduled-window increment R(x_{k0}) - R(x_0)
with k0 = k(x_0).

## Part 1: s2 as named is degenerate

For every even x, x + 1 is odd, so nu2(x+1) = 0 and k(x) = c * 0 =
0. The scheduled window is empty: Delta R = R(T^0 x) - R(x) = 0,
and 0 > -delta for every delta > 0. No (R, delta > 0, n0) can be a
certificate for any c, since even x >= n0 exist above every n0.
This cannot work for a reason prior to any potential-theoretic
content: the schedule as named does not open a window at all on
half of all starts. (Exhibited on even members to 2^181; the
degeneracy is parity arithmetic, not a scale phenomenon.)

## Part 2: the repair s2a and the entry-blindness mechanism

The repair a + c nu2(x+1) guarantees a window of length at least a
everywhere, and on deep starts (nu2(x+1) = s large) it opens a
window a + cs that grows with the depth. The intended reading: the
schedule pays attention exactly where the orbit is about to climb
(a start at depth s rides a climb of length s), so the window
should always cover the growth it needs to amortize.

The mechanism that kills it: **the schedule reads the potential of
the START only, and every jump family of the fixed-window kill
ENTERS its climb at potential 0.** On those families
nu2(x_0 + 1) = 0, so k(x_0) = a + c*0 = a — a constant. The
"growing" window is fixed at exactly the members where a
certificate has to pay for growth, and the fixed-window kill
geometry (L167's) applies verbatim at window a, at every scale.
Concretely, suppose (R, delta > 0, n0) were a certificate at some
mechanized (a, c). Five families force incompatible constraints on
(alpha, B1, B0).

**Leg B (jump-x1): B1 <= 0.** Members x_0 = 2^j (2^t - 1) with
j in [1, a-1] (j = 1 committed). Then x_0 + 1 is odd: entry
potential 0, window k0 = a. The word is 0^j 1^(a-j) (j halvings
into the anchor 2^t - 1, then a - j climb steps), and the x+1 read
moves by D_{x+1} = t - (a - j) while every other U_PRIMARY read is
pinned constant (D = (-j, t - (a-j), 1, 1, 1) at j = 1, only the
second coordinate moving with t — machine-asserted with vanishing
second differences). Delta R = alpha(o L3 - a + corr) + B1 (t -
(a-j)) + (bounded terms): the coefficient of t is B1 alone. As
t -> infinity with the window fixed, validity (Delta R <= -delta
< 0 along the family) forces B1 <= 0. This is the +e_{x+1}
recession direction at a fixed window — the fixed-window kill's
jump argument, unchanged.

**Leg C (descent): alpha + B0 > 0.** Members x_0 = 7 * 2^t. Again
x_0 + 1 odd, window fixed = a; the word is 0^a (a exact halvings),
the remainder is cp = 0 exactly, o = 0, D = (-a, 0, 0, 0, 0), and
h0 = h1 = 0, so gamma cancels and Delta R = -a(alpha + B0) with NO
correction term. Validity forces -a(alpha + B0) <= -delta, i.e.
alpha + B0 >= delta/a > 0 strictly (equality would give
Delta R = 0 > -delta exactly).

**Leg D (jump-x): B0 <= 0, hence alpha > 0.** Members x_0 = 2z
with 3z = 2^(t+1) wt - 1, z odd. x_0 + 1 odd, window fixed = a;
the word is 01 0^(a-2) (one halving, one climb step landing on
2^t wt, then halvings), o = 1, and the x read moves by
D_x = t - a + 1 with every other read pinned (D = (t - a + 1, 0,
0, 0, 0)). The coefficient of t is B0 alone: validity along the
family forces B0 <= 0. Combined with leg C, alpha > 0 strict.

**Leg A (c < 1): alpha <= 0 — contradiction.** The anchor
x_0 = 2^t - 1 has entry potential exactly t, so its window is
k0 = a + floor(ct) <= t - 4 for large t (c < 1): the window stays
INSIDE the climb the schedule measured. The word is 1^k0,
o = k0, D = (0, -k0, 0, 0, 0), and the response per unit of window
growth is alpha(L3 - 1) - B1 (the anchor row of the fixed-window
kill, now with the window growing linearly in t). Validity forces
the slope <= 0: alpha(L3 - 1) <= B1 <= 0 (leg B), and L3 > 1 by
the enclosure, so alpha <= 0. Contradiction with legs C + D.

**Leg A' (c >= 1): alpha <= 0 — contradiction.** For c >= 1 the
anchor argument is unavailable for a structural reason worth
recording: a + cs > s for every s, so NO window stays inside a
climb the schedule can measure — the schedule always overshoots
exactly the growth it read. The chain2 family supplies the missing
alpha-row: start at depth exactly s (nu2(x_0 + 1) = s, so
k0 = a + cs), ride the full s-climb, take one halving pinned to
land at depth 1, then r = k0 - s - 1 further steps into a second
climb pinned to depth r + 2 (endpoint depth exactly 2). The
construction is x_0 = 2^s u - 1 with u odd chosen in one residue
class mod 2^(r+4) (pinning both the mid-orbit halving and the
second-entry depth via 3^s u == -1 + 2^(r+3)); it is realizable at
EVERY s because the schedule reads DEPTH, not SIZE — the pinned
bits ride on free high bits of u, so members exist at every scale
above any n0. The word is 1^s 0 1^r, o = k0 - 1, and
D = (0, 2 - s, 0, 0, 0): per unit of s the exact row is
c alpha(L3 - 1) - B1 <= 0, so alpha(L3 - 1) <= B1/c <= 0 and
alpha <= 0. Contradiction with legs C + D.

At every mechanized (a, c) the five legs close: B1 <= 0, B0 <= 0,
alpha + B0 > 0 (so alpha > 0), and alpha <= 0. No growing-window
certificate exists. QED.

## The a = 1 boundary

At a = 1 the offset window is a single step and leg D degenerates:
the one-step window on the jump-x family realizes the coupled
direction e_x - e_{3x+1} instead of +e_x (the 3x+1 read moves with
the x read on a length-1 window). This is exactly the situation of
L167's K = 1 remark, and the same five-family compound pattern
that closes L167's K = 1 case closes this one. That closure is
recorded here as prose: a = 1 carries no committed certificate,
and the mechanized claim is the nine-cell grid exactly.

## Which wall the candidate hit

The window grew, but never WHERE the growth had to pay. A
potential-reading schedule opens its large windows on deep starts;
the kill's jump families enter at potential 0 and are invisible to
it. The s2a fibers make the failure structural: the level sets
{x : nu2(x+1) = s} are unbounded residue classes, and the s = 0
fiber alone carries all three fixed-window legs (B, C, D) at every
scale — a schedule constant on that fiber cannot escape a kill
that lives inside it. A repaired self-referential schedule must
read the WINDOW'S data — the path potential ahead of the start,
not the potential at it — which is adaptive/lookahead scheduling,
the shape walled at L167 for fixed atoms (Proposition 2, adaptive
window length, for windows k(x) <= K_max, proved in `Collatz.L167.claim`
at tier 0):
any such registration must confront that proposition before it can
be admitted.
That routing, not a new schedule, is the constructive content of
this post-mortem.
