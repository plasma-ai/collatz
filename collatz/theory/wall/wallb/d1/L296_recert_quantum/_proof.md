---
name: theory/wall/wallb/d1/L296_recert_quantum/_proof
title: Proof of L296 (the re-certification quantum)
desc: |
  Proof of L296 (the re-certification quantum): RC0 from D3's
  attained-sup identity and OL1 read as cone algebra, with the
  exact 2N telescope from the coast endpoints; RC1 by the cone-head
  facts (offset-1 even, entries 3L <= 2k) plus a block-covering
  case split, tight via the constructed word 0 1 0 (110)^*; RC2 by
  exact integer arithmetic on the funded form against the ramp.
tags: []
sources: []
created: 2026-07-24T02:20:00Z
updated: 2026-07-24T02:20:00Z
---

# Proof of L296 (the re-certification quantum)

***

Setting as in the claim statement: q = 3; T the 2-branch map;
v(x) = v_2(x+1); D3 the certified forward sup; pd iff D3 = 3v;
coast = pd with D3 = 0; segment = window between consecutive coast
times, N steps, O odd, interior offsets 1..N-1.

## Lemma RC0 (the pd-cone ledger)

*(a)* At a pd time p, D3(x_p) = 3 v(x_p) by definition of pd, and D3
is the attained sup of the terms 3 v(x_{p+k}) - 2k over k >= 0. So
every term is bounded by it: 3 v(x_{p+k}) <= 3 v(x_p) + 2k for all
k >= 0. A coast is the instance with v(x_p) = 0 — the cone anchored
at height zero, which is FR0's certificate.

*(b)* Let p < p' be consecutive pd times at gap g = p' - p. The
quantum Q = 2g - 3 (v(x_{p'}) - v(x_p)) is non-negative: this is
exactly OL1's pd-pair inequality 3 Delta v <= 2g, re-read. The cone
issued at p, evaluated at offset k past p', allows
3 v <= 3 v(x_p) + 2(g + k); the cone re-issued at p' allows
3 v <= 3 v(x_{p'}) + 2k. The difference of the two bounds is
3 v(x_p) + 2g - 3 v(x_{p'}) = Q, independent of k: the re-issued cone
is tighter than the inherited one by exactly Q at every future
offset.

*(c)* Over the pd chain s = p_0 < p_1 < ... < p_r = s' of a segment
(coasts are pd, so the endpoints belong to the chain), the gaps
partition the window: Sum 2 g_i = 2N. The depth increments telescope:
Sum Delta v = v(x_{s'}) - v(x_s) = 0 - 0 = 0, since both endpoints
are coasts. Hence Sum Q_i = 2N exactly, with every summand
non-negative by (b). QED.

## Theorem RC1 (the re-certification ramp, M = 2 exact form)

The starting coast s issues FR0's cone 3 v(x_{s+k}) <= 2k.

*(i)* At k = 1 the cone reads 3 v(x_{s+1}) <= 2, forcing
v(x_{s+1}) = 0 — that is, x_{s+1} + 1 is odd, so the offset-1 point
is EVEN.

*(ii)* A maximal 1-run of length L entering at offset k has entry
depth exactly L (RL1), so the cone gives 3L <= 2k. In particular no
run enters at offset 1 (3L <= 2 is impossible for L >= 1), and no
length-2 run enters before offset 3 (6 <= 2k needs k >= 3).

Now let the segment have N >= 2 steps and maximal 1-runs all of
length <= 2. Write m = N - 1 for the number of interior offsets
(offsets 0 and N are the coasts, even). Let the maximal runs be
r_1, ..., r_t with lengths L_i <= 2 and entries k_i; by (ii) every
k_i >= 2, so each run together with its preceding even offset
k_i - 1 >= 1 forms a block of L_i + 1 consecutive interior offsets,
and distinct runs' blocks are disjoint. Summing, O + t <= m. Since
every L_i <= 2, also t >= O/2.

Case A — no run enters at offset 2. Then every block starts at
k_i - 1 >= 2, so offset 1 lies outside all blocks and
O + t <= m - 1. With t >= O/2 this gives (3/2) O <= m - 1, hence
3O <= 2m - 2 < 2m - 1.

Case B — a run enters at offset 2. By (ii) it is isolated (a
length-2 entry needs offset >= 3), its block is {1, 2}, and offset 3
is its closing even, so the next run enters at k >= 4. The remaining
runs' blocks are disjoint inside offsets 3..m, giving
(O - 1) + (t - 1) <= m - 2; with t - 1 >= (O - 1)/2 this gives
3 (O - 1) <= 2 (m - 2), hence 3O <= 2m - 1.

Both cases give 3O <= 2m - 1 = 2N - 3, and O integer gives
O <= floor((2N - 3)/3).

Tightness at N == 0 mod 3: the word with interior offsets
0 1 0 (1 1 0)^* — an isolated odd at offset 2, then length-2 runs
entering at offsets 4, 7, 10, ... — satisfies every constraint of
(i)/(ii) and carries exactly (2N - 3)/3 odd interior offsets, meeting
the bound. (The machine leg constructs this word per N, verifies its
legality against every constraint, and checks its odd count against
the DP-exhausted maximum over the full constraint set, N <= 60.)

Scope: only FR0 at the starting coast and RL1 were used — never
fundedness — so the bound is unconditional at any realized segment
with M_seg <= 2. On a pure-(III) tail with depth cap M = 2, FR2(a)
makes the run hypothesis hold eventually, so the bound holds at every
eventual segment. QED.

## Theorem RC2 (the corridor narrowed at M = 2)

A funded segment satisfies FR1(b): 41^O 2^N <= 124^O; under the ramp
it also satisfies 3O <= 2N - 3. Both are exact integer statements,
and the narrowing is pure integer arithmetic on the pair:

- Kill table. For every N <= 26 and every ramp-admissible O — that
  is, 0 <= O <= floor((2N - 3)/3), where O = 0 is dead by FR1(b)'s
  own inequality (it reads 2^N <= 1) — the strict inequality
  41^O 2^N > 124^O holds. No funded ramp-admissible cell exists below
  N = 27.
- O-floor. For fixed O the funded form only worsens as N grows (2^N
  is increasing), so each O is settled at its minimal ramp-admissible
  N = ceil((3O + 3)/2). For every 1 <= O <= 16 the minimal cell
  already fails funding; hence O >= 17.
- First cell. At (O, N) = (17, 27): 124^17 >= 41^17 2^27 holds
  exactly, and the ramp is tight — 3*17 = 51 = 2*27 - 3. This is the
  first surviving cell.
- Ladder and margins. Near the minimum the survivors are sparse:
  (17, 27), (19, 30), (21, 33) survive both constraints; (18, 29) and
  (20, 32) fail funding at their minimal admissible N. The near-miss
  margins are committed exact integers — at (O, N) = (15, 24) the
  funded form misses by 41^15 2^24 - 124^15 =
  894587120087883508034087944192; at O = 16, N = 26 it misses by
  41^16 2^26 - 124^16 = 1154537616164860343122899341672448.
- FR3's aliveness cell dies. FR3's certificate-level M = 2 aliveness
  was the density-2/3 block compare 124^2 = 15376 > 13448 = 8*41^2 at
  the cell (O, N) = (2, 3). That cell is ramp-dead: 3*2 = 6 > 3 =
  2*3 - 3. The corridor therefore narrows from "any density-2/3 word"
  to segments of at least 27 steps with at least 17 odd steps and
  cone-pinned heads. QED.

## Forced consequence (integral orbits)

On a divergent integral T-orbit in the pure-(III) regime at depth cap
M = 2: eventually every segment has M_seg <= 2 (FR2(a)), so RC1
prices EVERY eventual segment at 2N - 3O >= 3, funded or not; RC2
gives every eventual FUNDED segment O >= 17 and N >= 27; every
segment head is cone-pinned by RC1(i)/(ii) (first step even; an
offset-2 odd is an isolated depth-1 arrival; no length-2 run before
offset 3); and funded segments recur infinitely often by FR1(c). The
M = 1 face is impossible (FR3); the live floor M = 2 carries a
27-step minimum gauge. QED.

## What the arithmetic does not do

The pair (funded form, ramp) admits (17, 27) — the exact arithmetic
of this claim cannot close the corridor, only narrow it. Whether an
integral orbit realizes a funded M_seg <= 2 segment is not addressed
here (L295's fence: none exists in natural batteries; engineered
witnesses inhabit (19, 30)). At M >= 3 the same cone gives the first
depth-M entry 3M <= 2k, but the deficit against FR3's cap is not
computed — the corridor there is wide, and a bounded per-segment
deficit cannot close it; the honest expectation is a per-M minimum-N
gauge, not a kill.
