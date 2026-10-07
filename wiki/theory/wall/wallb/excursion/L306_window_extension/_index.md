---
name: theory/wall/wallb/excursion/L306_window_extension
desc: |
  L306 (the window extension): L297's per-length window
  certificates executed l = 13..20. Windows 13/14 empty (branch
  (i)); windows 15..20 nonempty (2/1/3/3/3/13 members), the first
  live branch-(ii) instances, every deep state clearing t(l) by
  exact integer comparison -- so X_+(l) >= 2l for l <= 20 and
  B_1^+(r) = 2r certified r <= 20. Second route: direct backward
  BFS, budget 40, min E = 2r at +1 and r at -1, cell-by-cell.
  Margins compress to ~1.79 -- the l >= 21 watch. Proved.
tags: []
sources: []
id: L306
statement: |
  Setting as on L297 (the shared tools package fixes charter C,
  shortcut T, and Syracuse; step counts are never compared across
  maps): the odd full-extraction map U_c, excursions of length l
  with deep end u, excursion floors X_c(l), walk floors B_1^c(r),
  the VF1 threshold t(l) = 4^l/(2 3^l), the VF2 window W(l) of
  length-l excursions with letter sum E <= B_cert(l), and B_cert
  as in VF2. Walk words print anchor-first, in WALK order.

  THEOREM (window extension, l = 13..20). In the census of all
  excursions with length <= 20 and letter sum <= 42 = B_cert(20)
  (118,629 excursions; complete for every window at l <= 20 since
  B_cert is monotone), executing VF2's dichotomy at each l:
  (i) W(13) and W(14) are EMPTY, with X_+(13) = 28 > B_cert(13) =
  26 and X_+(14) = 30 > B_cert(14) = 29, so X_+(l) >= 2l there;
  (ii) W(15)..W(20) are NONEMPTY (member counts 2/1/3/3/3/13) --
  the first live branch-(ii) instances -- and EVERY member's deep
  state clears t(l) by the exact integer comparison
  deep * 2 * 3^l >= 4^l, so m(l) >= t(l) and X_+(l) >= 2l.
  With the l <= 12 certification of L297, EX0's corollary gives
  B_1^+(r) = 2r CERTIFIED for all r <= 20. B_cert(13..20) =
  26, 29, 31, 33, 35, 37, 39, 42, each >= 2l - 1.

  SECOND ROUTE (independent of all window machinery). Direct
  backward BFS from 1 including loop edges, budget 40 -- complete
  for any undercut E <= 2r - 1 <= 39 at depth r <= 20 -- returns
  min E = 2r EXACTLY at every r <= 20; the SAME code at c = -1
  returns min E = r (the all-ones ride of the L284 baseline
  realized), so the (2r, r) output pair is a sign read from one
  implementation. The two routes agree cell-by-cell.

  MARGIN DATA (exact rationals; in-window minima only -- m(l)
  itself may be attained out-of-window above t(l), and only
  m(l) >= t(l) is claimed). Min in-window deeps l = 15..20 =
  123, 169, 219, 159, 379, 283. The margins deep/t(l) sit near
  3.2-3.4 except l = 18 and l = 20: the minimum over the six live
  windows is exactly 61599857751/34359738368 (~1.7928), attained
  at l = 18 ALONE; the l = 20 margin 986759985483/549755813888
  (~1.7949) displays to the same two decimals but is a distinct
  fraction. Two-decimal displays of these margins differ between
  flooring (3.28/3.38/3.29/1.79/3.20/1.79) and rounding
  (3.29/3.39/3.29/1.79/3.21/1.79); the exact fractions govern.
  The compression from the l <= 12 band (max 459/32) to ~1.79 is
  the l >= 21 watch.

  SUPERSEDED IN RANGE (resolved at L314): the watch
  reads TRUE -- certification extends exactly one more cell, to
  r <= 21, and B_1^+(r) = 2r FAILS from r = 22
  (L314).
  This page's own claims are finite and unaffected.

  FENCES. Everything here is finite l <= 20 / r <= 20; no all-r
  claim is made or implied. The c = -1 leg is the direct route's
  sensitivity pair, NOT a minus-side certification.
status: proved
tier: 0
depends_on: [L297]
created: 2026-07-24T00:52:00Z
updated: 2026-10-07T20:42:36Z
---

# theory/wall/wallb/excursion/L306_window_extension

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L306_window_extension/_proof|_proof]]: Proof of L306: census completeness one budget level up (any
window candidate at l <= 20 has E <= B_cert(l) <= B_cert(20) =
42, by monotonicity), then VF2's dichotomy executed per length --
branch (i) at l = 13, 14, branch (ii) at l = 15..20 by exact
integer floor comparison -- composed with L297's l <= 12 cells
through EX0's corollary; the direct-BFS second route closes by
budget completeness.

[[theory/wall/wallb/excursion/L306_window_extension/evidence/_index|evidence/]]: Machine evidence for L306: the (20, 42) census (118,629
excursions), branch (i) at l = 13, 14 and branch (ii) at
l = 15..20 with exact-integer floor clearance, planted-violator
and inflated-bound controls through the same predicate object,
exact margin fractions (min 61599857751/34359738368 at l = 18),
and the direct-BFS second route both signs (2r at +1, r at -1).
Runtimes: full ~2 s, --quick ~0.5 s; both exit 0.

***

**Significance.** The first execution of VF2's branch (ii) anywhere:
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|the ledger]]'s finite
windows stop being vacuously empty and start carrying live members whose deep
states must clear the value floor. The certification frontier moves from r <= 12
to r <= 20 by eight one-length checks, each independent of the others, and the
two-route agreement (window census vs direct BFS) makes every cell
double-witnessed. The margin table is the honest face: the value floor holds
with room, but the room compresses toward 1 -- the compression named here is the
watch that [[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]] resolves by
crossing.

**Conventions.** Map: the odd full-extraction (Syracuse-type) U_c at
q = 3, both signs c = +-1, as fixed by the shared tools package and
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]]'s setting;
letters are 2-adic valuations of 3u + c; walk words
print anchor-first in WALK order. All floor comparisons are exact
integer or rational arithmetic; decimal margins are displays only.

**Scope.** Finite: l <= 20, r <= 20, census budget E <= 42. In-window
minima only. No minus-side certification is claimed from the
sensitivity leg.

**Area frame.** [[theory/wall/_index|The wall chapter's watch discipline:
certification advances eight independent cells while the honest face is
the margin table — the value floor holds with room that visibly
compresses toward 1, and the compression is filed as the watch the
diagonal-break row resolves by crossing]].

**Standing.** Proved at the stated ranges; the evidence suite re-runs
the census, both branch conclusions, both controls (a planted
in-window violator against the same predicate object that clears the
live windows, and an inflated-bound re-cut of the empty l = 13
window), and both BFS routes. The suite's regression gate against
L297's census is continuity, not independence: its primitives compute
the same objects as the ledger suite; the numbers were independently
reproduced by three disjoint routes (forward deep-end sweep,
state-deduped level DP, trial-division predecessors) before the claim
was relied on.
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]], which
consumes this page's census machinery and margin watch, extends the
certification one cell to r <= 21 and refutes B_1^+(r) = 2r from
r = 22; the finite cells certified here are unaffected. On 2026-10-07
the statement's flooring display was corrected from 3.28 to 3.29 at
l = 17 (219 * 2 * 3^17 / 4^17 = 28281695697/8589934592 ~ 3.2924,
recomputed from the stated deep 219; evidence leg W6), and the
proof's branch (ii) step was repaired to derive m(l) >= t(l) from
VF2's budget bound (an excursion with deep end < t(l) has
E <= B_cert(l), so none lies outside the window;
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]] VF2
(ii)) in place of the irrelevant E > B_cert(l) >= 2l.

## Roadmap

- [x] Proved at the stated ranges: windows 13/14 empty, windows
  15..20 the first live branch-(ii) instances with every deep
  state clearing t(l) exactly -- B_1^+(r) = 2r certified r <= 20.
- [x] Double-witnessed: the window route and the direct backward
  BFS (budget 40, both signs) agree cell-by-cell; the (2r, r)
  output pair is a sign read from one implementation.
- [x] The margin watch (~1.79 at l = 18, 20) is resolved by L314:
  certification extends exactly one cell to r <= 21 and the floor
  law fails from r = 22; this page's finite claims are unaffected.
- [ ] Tier 0: author-recorded; no independent verification record is
  retained.

**Next:**

1. Independent fresh-context verification to earn tier 1; the
   census numbers were already reproduced by three disjoint routes
   before being relied on, which is the natural attack surface
   to repeat fresh.
2. The frontier is not here: pushes on the diagonal belong to L314
   and its successors -- this page's claims are finite and closed.
