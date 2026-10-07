---
name: theory/g1_tower/L378_consecutive_germ_empty/_proof
desc: |
  Proof of L378 (consecutive germ face empty): the depth-descent
  adjacency at d >= 3, the depth-1 corridor from d = 2 starts, the
  endpoint ceiling, the cycle balance bound k <= 2, the two exact
  Diophantine kills, and the two-deep-points cycle corollary.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T19:28:30Z
---

# theory/g1_tower/L378_consecutive_germ_empty/_proof

[[theory/g1_tower/L378_consecutive_germ_empty/_index|..]]

***

Conventions ([map: T]): T(x) = (3x+1)/2 for odd x, x/2 for even x, on
positive integers. For odd x write y = x + 1 = 2^{v} m with m odd:
v = v(x) = v_2(x+1) is the **depth** and m = m(x) the **mantissa**. A
point is **deep** iff x is odd and v(x) >= 2. A **consecutive deep
pair** is (x0, x') with both deep and x' the first deep point after x0
on the T-orbit. A **germ return** is m' = m (exact mantissa return,
depth free). In y-coordinates one odd step is y -> 3y/2 (exact) and
one even step is y -> (y+1)/2.

**Theorem (L378).** On every positive T-orbit, no consecutive deep
pair is a germ return: if x0 = 2^d m - 1 is deep and
x' = 2^{d'} m' - 1 is the next deep point, then m' != m.
Unconditional: no acyclicity hypothesis, no distinct-values
hypothesis, no Diophantine input, all positive orbits. Sharp at
v >= 2: the trivial cycle realizes m' = m between consecutive points
of depth 1.

## 1. Structure of consecutive windows

**(1a) Depth is a residue reading.** v(x) = 1 iff x = 1 (mod 4);
v(x) >= 2 iff x = 3 (mod 4); v(x) = 2 exactly iff x = 3 (mod 8).
(Immediate from y = x + 1.)

**(1b) Towers descend: at d >= 3 the next point is deep with mantissa
3m.** From deep x0 with d >= 3: 3x0 + 1 = 2(3·2^{d-1}m - 1) has
2-adic valuation exactly 1, so T(x0) = 3·2^{d-1}m - 1 is odd, with
y-value 3y0/2 = 2^{d-1}(3m): depth d - 1 >= 2, mantissa 3m. The next
deep point is the very next point and m' = 3m != m.

**(1c) Depth-2 starts open a depth-1 corridor.** From deep x0 with
d = 2, i.e. x0 = 4m - 1 with m odd: the next odd point is
u_1 = T(x0) = 6m - 1, and 6m = 2 (mod 4) gives u_1 = 1 (mod 4) —
depth exactly 1, never deep. So the window from a depth-2 start runs
through odd points of depth 1 until it next hits a depth >= 2 point.

**(1d) Small deep points never start a germ pair.** The odd points of
the forward orbits of the deep points below 13 are: 3 -> 5 -> 1;
7 -> 11 -> 17 -> 13 -> 5 -> 1; 11 -> 17 -> 13 -> 5 -> 1; and 1 lies
on the trivial cycle {1, 2} (T(1) = 2, T(2) = 1). Along these tails the only
consecutive deep pair is (7, 11), with mantissas 1 != 3 — not a germ
return — and after reaching 1 the orbit stays in {1, 2} forever,
meeting no deep point. So a consecutive deep pair that IS a germ
return must have x0 >= 13; with (1a), a depth-2 such start has
x0 = 3 (mod 8), hence x0 >= 19 and m >= 5. (The small-basin check in
`evidence/main.py` walks these tails; nothing below relies on
sampling.)

## 2. Proof of the theorem

**Case A: d >= 3.** By (1b), m' = 3m != m. Done.

**Case B: d = 2.** Suppose toward a contradiction that some
consecutive deep pair from a depth-2 start is a germ return; by (1d)
its start is x0 = 4m - 1 with m >= 5 odd. By (1c) the interior odd
points of the window are u_1 = 6m - 1, u_2, ..., u_k (k >= 1), all
= 1 (mod 4), and the endpoint x' is deep. Connect
consecutive odd points by the accelerated odd map
u -> (3u+1)/2^{v_2(3u+1)}.

**(2a) The corridor strictly decreases.** For u = 1 (mod 4):
3u + 1 = 4(3t + 1) where u = 4t + 1, so v_2(3u+1) >= 2 and the next
odd point is at most (3u+1)/4 < u (for u > 1; if some u_j = 1 the
orbit has entered the trivial cycle and there is no next deep point).
So u_2 > u_3 > ... > u_k > x'.

**(2b) Endpoint ceiling.** For k = 1, directly
x' <= (3u_1 + 1)/4 = (9m - 1)/2. For k >= 2,
x' < u_k < u_2 <= (3u_1 + 1)/4 = (9m - 1)/2. In all cases
x' <= (9m - 1)/2.

**(2c) A germ return forces a cycle.** Suppose m' = m. Then
x' = 2^{d'} m - 1 with d' >= 2. If d' >= 3 then
x' >= 8m - 1 > (9m - 1)/2 (equivalent to 7m > 1), contradicting (2b).
So d' = 2 and x' = 4m - 1 = x0: the orbit revisits x0, i.e. x0 lies
on a cycle whose odd points are exactly {x0, u_1, ..., u_k} — one
point x0 = 3 (mod 8) and all others = 1 (mod 4).

**(2d) No such cycle exists.** Going once around the cycle through
its k + 1 odd points w_j with A_j = v_2(3 w_j + 1), the telescoping
product gives prod_j (3 + 1/w_j) = 2^A with A = sum_j A_j. Here
A_0 = 1 at w_0 = x0 (x0 = 3 mod 8 gives 3 x0 + 1 = 2 mod 8) and
A_j >= 2 at each u_j = 1 (mod 4), so A >= 2k + 1. Every odd cycle
point is >= 5: a positive T-cycle through 1 is the trivial cycle,
which contains no deep point, and 3 is not periodic (its orbit
reaches 1). Hence each factor is at most 3 + 1/5 and
A <= (k + 1) log2(3.2) < 1.6781 (k + 1). Combining,
2k + 1 <= 1.6781 (k + 1), so k <= 2.

For k = 1 the cycle is x0 -> u_1 -> x0 with u_1 = 6m - 1, so
9m - 1 = 2^b (4m - 1) for b = v_2(3 u_1 + 1) - 1 >= 1. b = 1 gives
m = -1; b = 2 gives 7m = 3; b >= 3 gives 2^b(4m - 1) >= 32m - 8 >
9m - 1 for m >= 1. No solution.

For k = 2 the cycle is x0 -> u_1 -> u_2 -> x0 with
u_2 = (9m - 1)/2^c, c = v_2(3 u_1 + 1) - 1 >= 1, and
x0 = (3 u_2 + 1)/2^{A_2} with A_2 >= 2, whence
u_2 >= (4 x0 - 1)/3 = (16m - 5)/3. If c = 1:
u_2 = (9m - 1)/2 >= (16m - 5)/3 forces 5m <= 7, contradicting
m >= 5. (The exact lane confirms: 27m - 1 = 2^{A_2 + 1}(4m - 1) has
no odd solution — A_2 = 2 gives 5m = 7, A_2 = 3 gives 37m = 15,
larger exponents worse.) If c >= 2:
u_2 <= (9m - 1)/4 < 4m - 1 = x0, while x0 <= (3 u_2 + 1)/4 < u_2
requires x0 < u_2. Contradiction. No solution.

No germ return exists in Case B. **QED.**

## 3. Corollary: every nontrivial positive T-cycle has >= 2 deep points

Let C be a positive T-cycle other than {1, 2}, with odd points
w_0, ..., w_k. As in (2d), all w_j >= 5 and
prod_j (3 + 1/w_j) = 2^A with A = sum_j v_2(3 w_j + 1).

*At least one deep point:* if every w_j = 1 (mod 4) then A >= 2(k+1),
while A <= (k+1) log2(3.2) < 1.7 (k+1) — contradiction. So some
w_j = 3 (mod 4), i.e. C contains a deep point.

*At least two:* if C contained exactly one deep point x0, the first
deep point after x0 along the orbit would be x0 itself — a
consecutive deep pair with m' = m, contradicting the theorem. QED.

## 4. Sharpness and scope

- **Sharp at v >= 2.** At depth threshold 1 every odd point
  qualifies, and the trivial cycle 1 -> 1 realizes m' = m = 1 between
  consecutive depth-1 points. No analog of the theorem can hold at
  v >= 1.
- **Consecutive only.** Long-range germ returns (same mantissa at two deep
  points with other deep points between) are real and are not excluded — they
  are priced, not forbidden; see [fenced_quantum.md](fenced_quantum.md) for the
  rate law and
  [[research/g1_tower/consecutive_germ_empty_l378/doors/long_range_zero_law/_index|the
  walled door]] for why no zero law is available on that face.
- **Threshold v >= 3 is a different question.** A consecutive pair at threshold
  w >= 3 (both endpoints of depth >= w, interior allowed to contain depth 2..w-1
  points) is not covered by this theorem; the reduction of that face to a
  fixed-point question and its partial certificates live behind
  [[research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure/_index|the open
  door]].

## 5. Redundancy note

The statement was originally established by five genuinely distinct
mechanisms (walk normal form; word-grammar ledger-size collision;
mod-4 corridor with cycle balance — the proof above; ledger pinch;
K-indexed case kill with corridor contraction), cross-checked against
each other and against machine exhausts. This page carries the
corridor proof as canonical because it is self-contained and
elementary end to end; the alternates are recorded as approach
descriptions in the claim's standing prose, not re-derived here.
