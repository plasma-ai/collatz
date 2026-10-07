---
name: theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_proof
desc: |
  Proof of L198: the coupled duty reading and why both naive
  readings fail, the exact traversal arithmetic and responses at
  c = 1/2 (deep, C1 base, FAIL), c = 1 (shallow edge, LTE deltas,
  survival by satisfiability), c = 2 (overshoot, empty
  instantiation), and the fiber tables as supporting contrast.
tags: []
sources: []
created: 2026-07-24T03:40:00Z
updated: 2026-10-07T20:06:53Z
---

# theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_proof

[[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|..]]

***

Map convention: T(n) = (3n+1)/2 for odd n, n/2 for even n; q = 3.

## The duty and its reading

A growing schedule k(.) traverses each window value K on a bounded
range of starts, so "is the certificate delta-valid at fixed K" has no
honest naive form: above any n0 the fixed-K range is eventually empty
(auto-pass, vacuous), while demanding validity on the bounded range
itself would kill certificates for behavior the schedule never
exercises at scale (over-kill). The ruled reading (the wall-area
F-D2-1 ruling, whose text the corpus does not hold) couples the two
variables: follow the anchor family x_0 = 2^t - 1 through the pairs
(t, K = k(x_0)) and evaluate each traversed K's kill cone ON THE
COUPLED MEMBERS. Survival must hold along the coupled sequence;
bounded-range fixed-K facts are supporting data, neither pass nor
fail.

Anchor orbit arithmetic used throughout: from x_0 = 2^t - 1 the
orbit is x_j = 3^j 2^(t-j) - 1, odd for j = 0..t-1 (the climb is
exactly t ones), with x_t = 3^t - 1 the first even point; along the
climb 2^j x_j = 3^j x_0 + cp_j exactly.

## c = 1/2: deep traversal, the binding face, FAIL

k(x_0) = floor((1/2) log2 x_0) = floor((t - 1)/2): each K in
[4, 24] is traversed exactly twice, at t = 2K + 1 and 2K + 2. The
window K sits well inside the climb: the endpoint
x_K = 3^K 2^(t-K) - 1 has depth
t - K >= K + 1 >= m + 1, so every U_PRIMARY read is pinned by the
class and the exact response is the fixed-K CLIMB base vector:
word 1^K, o = K, D_{x+1} = -K (the read nu2(x+1) falls from t to
t - K), all other reads 0, gamma classes equal (both endpoints are
-1 mod 2^m). This is verbatim the binding face of L167's fixed-K
kill cone. The other three kill families are class-realized at
schedule scale — that is
[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196]]'s
four-family geometry, whose Farkas closure fires. FAIL confirmed
under the coupled reading, consistent with L196's verdict.

## c = 1: the shallow edge, LTE deltas, survival

k(x_0) = floor(log2 x_0) = t - 1: each K is traversed exactly once,
by the single member t = K + 1, and the window ends one step short
of the climb's end — endpoint x_K = 2 3^K - 1 at depth exactly 1.
Deeper anchors are never scheduled at window K (the fixed-K kill's
climb lemma needs t >= K + m + 6; those members traverse larger K),
so the coupled sequence sees only the shallow edge, where the base
response is modified by endpoint reads of 2-adic order data:
D_{x+1} = -K as before, and by the exact orbit form,
D_{x-1} = nu2(3^K - 1), D_{x+3} = nu2(3^K + 1),
D_{3x+1} = nu2(3^(K+1) - 1) (each read enters at nu2 = 1 on the
even neighbor and exits at 1 + the LTE order), with the gamma
transition 15 -> (2 3^K - 1) mod 16.

Survival is a satisfiability statement inside the forced alpha = 0
cone (the forcing is part (ii) of the horizon row L301, refuted as
stated, re-established as part (ii) of its successor L558): the
coupled constraints Delta R(K) <= -delta admit interior points. With
alpha = 0 and B1 > 0 the term -K B1 grows linearly in K while the LTE
reads are bounded by 2 + log2(K + 1) (closed forms: nu2(3^j - 1) = 1
for j odd, 2 + nu2(j) for j even; nu2(3^j + 1) = 2 for j odd, 1 for j
even) and the gamma oscillation is bounded by the finite table, so
domination holds for all large K and n0 clears the finitely many small
members. With B1 = 0, taking beta_{3x+1} < 0 also suffices: the read
nu2(3^(K+1) - 1) >= 1 at every K. Two such interior points are
machine-checked exactly along the entire traversed sequence. The sweep
is exact at K <= 24 and extends symbolically beyond through the same
closed forms. The schedule genuinely escapes the fixed-K kill's
per-window geometry; what a delta-valid certificate would further cost
is not this row's claim (the sibling closure story: L246, refuted as
stated, with successor L559; L247; L248).

## c = 2: overshoot, nothing to evaluate

k(x_0) = floor(2 log2 x_0) = 2t - 1: only odd K are traversed, and
K = 2t - 1 > t for every t >= 2 — the window overruns the member's
entire climb (t ones, then the orbit-determined tail beginning with
the even step 3^t - 1). The word is not 1^K, so the C1 template does
not instantiate, and no traversing member has its window inside the
pinned climb at all (t >= K + 1 with k(x_0) = K never happens): the
coupled C1 instantiation table is EMPTY at every K in [4, 24]. There
is nothing to survive or fail — this is
[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]'s
beyond-horizon verdict surfacing at member level, and the leg is
recorded as non-instantiation, not as a pass or a kill.

## Supporting data (neither pass nor fail)

The s1 fixed-K fibers {x : k(x) = K} are bounded intervals with
exact endpoints — c = 1/2: [2^(2K), 2^(2K+2) - 1]; c = 1:
[2^K, 2^(K+1) - 1]; c = 2: short intervals, some empty (K = 1 has no
member) — symbolic beyond K = 24 via x_max(K) < 2^((K+1)q'/p')
for c = p'/q' (the schedule's denominator q', not the multiplier
q = 3), monotone. Bounded fibers mean no kill family can recess inside a
fixed-K fiber, which is why the coupled reading, not a per-fiber
one, carries the duty. The s2a contrast makes the point sharp: the
fibers {x : nu2(x+1) = s} are the unbounded residue classes
x == 2^s - 1 mod 2^(s+1), and fixed-window recession families live
inside single fibers — fiber s = 0 alone carries the legs B, C, D of
[[theory/wall/wallb/d2_d3/L197_entry_blindness/_index|L197]]'s kill. The
per-fiber axis is fatal to s2a and inert against s1.
