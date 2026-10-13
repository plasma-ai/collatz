---
name: theory/g1_tower/L376_no_u1_return_pw/coverage
desc: |
  The exact coverage law of L376 and its honesty ledger: the
  hyperbola slice tables (the floor, not the fence, is binding —
  coverage grows as sqrt(2^F)), the scaling-free refutation of the
  inflated coverage claim, the kappa staircase with the worst-slot
  and two-worst-slots facts, the reduction-collapse table, and the
  correction history the mint carried.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:24:53Z
---

# theory/g1_tower/L376_no_u1_return_pw/coverage

[[theory/g1_tower/L376_no_u1_return_pw/_index|..]]

***

## 1. The exact coverage law

Contrapositive of clause (a): on any orbit whose values all exceed a
floor 2^F, every mantissa-return anchor pair with O <= Q_57 and
O(N+2) < 2^{F - 53/100}/57 is impossible; E-form O E < 2^F ln2/57.
Coverage is a REGION — a hyperbola in (O, N) — not an O-threshold;
any single-number quote fixes an N|O scaling. Exact slices (largest
killed O per scaling; recomputed by `evidence/main.py` as pure
integer power comparisons):

| floor 2^F | N = O+1 (absolute) | N = ceil(L3 O) (return-natural) | N = ceil((1+L3) O) (conservative) |
|---|---|---|---|
| 2^20 | 111 | 88 | 69 |
| 2^32 | 7,222 | 5,737 | 4,492 |
| 2^40 | 115,580 | 91,807 | 71,888 |
| 2^48 | 1,849,307 | 1,468,925 | 1,150,223 |
| 2^71 | 5,356,171,437 | 4,254,465,179 | 3,331,404,328 |
| 2^88 | 1,939,141,194,748 | 1,540,280,923,803 | 1,206,097,199,021 |

The E-form gains at 2^71: O <= 7,006,096,833 at natural E — 1.65x
the return-natural (N+2) slice, 2.1x the conservative slice (the
gain ratio is sqrt of the slice's (N+2)/E times ln2 2^{0.53}). The
fence is never the binding constraint (Q_57 > 10^100); the floor
is — coverage grows only as sqrt(2^F).

**The scaling-free refutation (standing fact).** Since N >= O + 1
always, a floor of 2^71 reaches at most O <= 5,356,171,437 under
EVERY step-count convention. The earlier record's idea-stage claim
that "anchor pairs with O <= 10^12 die unconditionally against the
2^71 floor" was refuted by ~200x, convention-independently: at
O = 10^12 the needed floor is 2^87..2^88, and the threshold at
minimal N is already 86.09. The failure mode it names is durable:
freezing a threshold computed at one (O, N) scale and sliding it
across floors overstates coverage — carry the table, not a number.

**Refutation-scope honesty (the repaired packaging).** The E-form
and the (N+2)-form have different reaches at extreme scalings: the
E-form kills (O = 10^12, E = 1) at 2^71 — the exact E = 1 reach at
that floor is O <= 28,713,114,150,630,524,990 — while the
(N+2)-form does not reach O = 10^12 there. A refutation phrased
"under every N convention" must quote the form it uses; the
scaling-free bound above is the (N+2)-form statement.

## 2. The kappa staircase (O-adaptive sharpening)

LEMMA PW localizes: for q in [q_k, q_{k+1}) the constant is
a_{k+1} + 2, usually far below 57. The staircase at decades
O = 10^1..10^12 is kappa(O) = 4, 7, 25, 25, 3, 57, 57, 5, 17, 11,
4, 9. Two reads: (i) for most O the threshold drops another 1.2-4.2
bits below the uniform-57 clause (at O = 10^5, N = 10^6 the uniform
clause kills at 2^43 and the staircase at 2^39, threshold 38.66);
(ii) the benchmark O = 10^6 lands in [q_13, q_14) =
[190537, 10590737) — the a_14 = 55 slot, the worst slot of the
entire fence — so the 2^47 headline is the fence's worst case.

**Two-worst-slots (standing fact).** a_46 = 55 ties a_14 over the
10^100 fence: "single worst slot" is false. The tie breaks in the
benchmark slot's favor at the local-constant level, c_13 = 56.394 >
c_45 = 55.753 (certified disjoint brackets); zero downstream numbers
move. The slot-local constants sit within ~1 bit of the true
best-approximation floor, so the fenced-measure lane is closed to
constant-form improvement.

## 3. The reduction collapse (self-floored, no external import)

On the tagged fiber of segments with minimum value >= 2^{rN},
returns die for all N >= N*(r); exact-rational bisection gives:

| r | N* under the depth law | N* under clause (a) | collapse |
|---|---|---|---|
| 1/100 | 21,482 | 2,941 | 7.30x |
| 1/10 | 1,615 | 220 | 7.34x |
| 2/3 | 174 | 24 | 7.25x |

The collapse ratio tends to 14.3/2 = 7.15. The fence is vacuous here
(O <= N <= 2941 far below Q_57), so the fiber statement consumes no
transcendence input and no external floor. Composing instead against
an external sweep floor (~2^71) buys O to ~4.25e9 on the (N+2)-form
return-natural slice (~7.0e9 under the E-form at natural E, sec 1) —
conditional on that import, which this claim does not warrant.

## 4. Correction history (what the mint carried)

The mint crossed with four machine-backed correction items against
its own sources; their surviving mathematical content is stated
above as standing fact (the inflated-coverage refutation, sec 1; the
refutation-scope repair, sec 1; the two-worst-slots fact, sec 2).
The fourth was the fence-degradation ladder: the first partial
quotient of L3 exceeding 55 is a_218 = 100 — not 964 at index ~230
as first drafted — with exceedances (218, 100), (230, 964),
(243, 88), (267, 75) through index 329, and the "966 beyond q_229"
step itself scoped to q_329 (a_330 = 2436, a_528 = 3308). All four
were found by multiple
disjoint routes and moved zero downstream numbers; display riders
(a threshold printed 42.91 that is 42.90; 86.09 display-rounded; the
8,061 harvested validation pairs are occurrences, 118-140 distinct
per fence) travel here so no page of this subtree re-inflates them.
Two corrections of 2026-10-07 follow the refutation review's
Findings 2 and 4: the exceedance list above had omitted (267, 75),
and sec 3 had labeled the ~4.25e9 reach "at natural E" though it is
the (N+2)-form return-natural slice; neither moves a ladder constant
(100 is the maximum through a_229, 964 through a_329) or a table
value.
