---
name: theory/wall/wallb/d1/L532_corridor_saturation/_proof
desc: |
  Proof of L532 (corridor saturation at depth 4): the ramp caps at
  M = 4 and 5 by exact finite DP over the constraint set; the kill
  table, twice-tight floor (7, 11), ladder and dead margins by
  exhaustive integer comparison; openness above the floor by the
  floor certificate raised to powers plus a constructive extremal
  word family; and the eternal floor by the cone-equality lemma
  (no run of length 5 fits below offset 12), the uncapped cone cap
  at N = 13, and monotonicity of the ramp cap in M.
tags: []
sources: []
created: 2026-07-24T17:50:00Z
updated: 2026-10-07T20:41:04Z
---

# theory/wall/wallb/d1/L532_corridor_saturation/_proof

[[theory/wall/wallb/d1/L532_corridor_saturation/_index|..]]

***

Setting: q = 3; T-steps; segments, interior offsets 1..m with
m = N - 1, and M_seg as on
[[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]. The DEPTH-M CONSTRAINT
SET is L299's with the run cap at M: an interior parity word on
offsets 1..m is legal iff the offset-1 point is even (FR0), every
maximal 1-run has length L <= M, and a run of length L entering at
offset k has 3L <= 2k (RL1's entry gates). O_max^M(N) denotes the
maximum number of 1s over legal words of length m = N - 1;
O_max^inf(N) is the same maximum with NO run cap (entry gates
only) -- the cone cap. FUNDED is the FR1(b) cell arithmetic
41^O 2^N <= 124^O. A cell (O, N) is ramp-admissible at depth M iff
O <= O_max^M(N); N is ALIVE at depth M iff some O <= O_max^M(N)
funds. Every committed sign decision below is an exact integer
comparison; the finite DP is itself a proof for each fixed N (the
constraint set at length m is finite, and the DP -- place a 0, or
place a gated run and a following 0 -- enumerates it exactly).

## 1. The two ramp caps and the mechanism boundary

The evidence computes O_max^M(N) by exact DP for N <= 60 at every
M in {3, ..., 12} and at M = inf, and cross-checks the M = 3
column against L299's closed form floor((3N - 6)/4) (exceptional
cell N = 3) at every N <= 60 -- an independent validation of the
DP against a proved theorem. Two facts of record from the DP,
consumed below: O_max^4(11) = O_max^5(11) = 7, and the columns
M = 4 and M = 5 first differ at N = 17 (m = 16) -- depth-5 runs
change nothing below m = 16. The general-M SHARP closed form for
all N (the earlier record's max-plus ramp study) is NOT filed in
this corpus; nothing below consumes it. Within the DP range, at
4 <= N <= 60 for M = 4 and 7 <= N <= 60 for M = 5, the
caps display the deficit pattern (M+1) O <= M(N-1) - c(M) with
c(4) = 5 and c(5) = 8, tight at the floor: 5*7 = 35 = 4*11 - 9 and
6*7 = 42 = 5*11 - 13 -- displays, not inputs. The display fails at
N = 2, 3 at both depths and at N = 6 for M = 5, where
O_max^5(6) = 3 gives 6*3 = 18 > 17.

## 2. Kill below the floor, the floor, the ladder (exact tables)

**(a) Kill (N <= 10, both M).** For every N <= 10 and every
0 <= O <= O_max^M(N), M in {4, 5}: 41^O 2^N > 124^O exactly (O = 0
dead by 2^N > 1). Exhaustive integer comparison (evidence).

**(b) The floor (7, 11), twice tight.** 124^7 >= 41^7 2^11 exactly,
with margin 124^7 - 41^7 2^11 = 51909916686336; the cell is
ramp-TIGHT at BOTH depths (O_max^4(11) = O_max^5(11) = 7); and
O = 7's minimal ramp-admissible N is exactly 11 at both depths
(min{N : O_max^M(N) >= 7} = 11 for M = 4, 5) -- the floor closes on
itself twice. With L296's (17, 27) at M = 2 and
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]'s (9, 14) at M = 3,
every priced floor of the program is ramp-tight at its own depth.

**(c) The ladder and the dead margins.** For N = 11..17, alive is
exactly {11, 14, 15, 16, 17} and dead exactly {12, 13}, at BOTH
depths, by exact comparison at the per-N minimal funded O against
the DP cap. The ramp caps at N = 12 and 13 coincide at both depths
(O_max = 7 and 8), so the dead margins coincide too:

41^7 2^12 - 124^7 = 346946836221952 (N = 12),
41^8 2^13 - 124^8 = 9517440447225856 (N = 13).

**(d) The O-floor.** Every O <= 6 fails funding at its minimal
ramp-admissible N, and deadness is monotone upward in N (2^N grows
while the other factors are fixed) -- O >= 7 is forced at both
depths.

## 3. Open above the floor

**Funding lemma (floor-certificate powers).** If 11 O >= 7 N then
(O, N) funds: raising 124^7 >= 41^7 2^11 to the O-th power gives
124^{7O} >= 41^{7O} 2^{11O} >= 41^{7O} 2^{7N}, and seventh roots
preserve order on positive integers, so 124^O >= 41^O 2^N. The
witness O = ceil(7N/11) therefore funds for every N.

**Admissibility lemma (constructive extremal family).** For every
m >= 6 the word

w_m = 0 1 0 1 1 0 (1 1 1 1 0)^* truncated to m offsets

is legal at every M >= 4: its runs are L = 1 at k = 2 (3 <= 4),
L = 2 at k = 4 (6 <= 8), and L <= 4 runs entering at
k = 7, 12, 17, ... (12 <= 14 at the first and the gate only
loosens after; truncation only shortens the final run, and a
shorter run at the same entry keeps its gate). Writing
m = 6 + 5t + r with 0 <= r < 5, w_m carries exactly
O(w_m) = 3 + 4t + r ones, and 3 + 4t + r >= (4m - 9)/5. Hence
O_max^M(N) >= (4N - 13)/5 for every N >= 7 and every M >= 4.

**Openness.** For N >= 22: (4N - 13)/5 >= (7N + 11)/11 iff
44N - 143 >= 35N + 55 iff 9N >= 198 iff N >= 22 (two-sided: it
fails at N = 21), so O_max^M(N) >= ceil(7N/11) and the witness is
ramp-admissible and funds -- N is alive at every M >= 4. For
N = 14..21 the evidence checks the witness against the exact DP
caps at M = 4 and 5 directly (and continues the witness table to
N = 40 quick / 60 full). With the ladder (2c):

**alive = {11} union {N >= 14} at both M = 4 and M = 5.**

## 4. The eternal floor (every M >= 4)

**Cone-equality lemma.** No legal run of length L >= 5 fits inside
m <= 11: the entry gate forces 3L >= 15, so k >= 8, and the run
occupies through offset k + L - 1 >= 8 + 5 - 1 = 12. Hence for
N <= 12 the legal word sets at every M >= 4 and at M = inf all
coincide, and O_max^M(N) = O_max^inf(N) for all N <= 12, M >= 4.
(The evidence sweep confirms the equality across M = 4..12 and
M = inf for every N <= 12, and exhibits the falsifier boundary:
the M = 4 and M = 5 columns first differ at m = 16.)

**N = 12 and N = 13 die at EVERY depth.** O_max^inf(12) = 7 and
O_max^inf(13) = 8 (exact DP with no run cap), while the minimal
funded O is 8 at N = 12 and 9 at N = 13 -- both cells are dead
against the CONE cap, hence dead at every M (finite or not).

**Monotonicity.** O_max^M(N) is nondecreasing in M: the depth-M
constraint set is contained in the depth-(M+1) set (a run cap only
loosens). So N >= 14 aliveness inherits upward from M = 4 (funding
is M-free), N <= 10 kill transfers from M = 4 to every M >= 4 by
the cone-equality lemma (the caps are EQUAL there, not merely
comparable), and N = 11's cap is 7 at every M >= 4 (equality
again) with the floor cell funding.

**Theorem (corridor saturation).** For every M >= 4 the corridor
is the SAME: alive = {11} union {N >= 14}, floor (7, 11). The
narrowing program saturates at depth 4 -- the floors move
(17, 27) -> (9, 14) -> (7, 11) and then never again. In
particular NO per-segment deficit of ANY size closes the corridor
at any depth M >= 4: the corridor is already M-stationary, and its
openness is the floor cell's own certificate raised to powers
(sec. 3), exactly the mechanism
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]'s corridor door
records one depth earlier. QED

## 5. FR3's density faces die on the ramp

The minimal density-M/(M+1) face cells FUND pre-ramp but are
ramp-DEAD:

- (O, N) = (4, 5) at M = 4: 124^4 = 236421376 > 90424352 =
  41^4 2^5, but O_max^4(5) = 2 < 4;
- (O, N) = (5, 6) at M = 5: 124^5 = 29316250624 > 7414796864 =
  41^5 2^6, but O_max^5(6) = 3 < 5.

The fourth and fifth instances of the program's pattern: the
density-2/3 cell (2, 3) died at M = 2 (L296) and the density-3/4
cell (3, 4) at M = 3
([[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]](f)).
