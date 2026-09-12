---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60
desc: |
  Door (open): extend the corner-cell exclusion from 2^58 to 2^60.
  The census is certified (47,934,314,122 candidates), but the
  reported gap has no retained exact endpoints or checked remainder
  coverage. Completion needs those records or certificates for the
  portion beyond L369. The retained bounded scanner covers 2^50 and
  2^54 only; the whole-rung census ratio is not a measured runtime.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-09-12T04:29:52Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60

[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/_index|leads/]]: Finite certificate approaches to the unclosed 2^60 corner-slice door.
The retained symbolic-prefix lead checks two smaller slices, measures
witness compression and records what a bounded extension must supply.

***

**Status: open; exact completion inputs are unavailable.** The retained
material reports a gap of 1,073,741,855 integers, but gives no exact
endpoint pair or endpoint inclusion convention, and no complete surviving
scan/accounting record for the purported scanned remainder. The length
does not identify a runnable interval or establish the remainder's coverage.
These inputs must be recovered before a bounded completion can be specified.

**The approach.** Run the identical DIP/BUDGET certificate scan over
the 2^60 candidate census. The census itself (47,934,314,122
candidates) is certified from the same edges and keep test as the
2^58 slice. The source reports whole-slice accounting on a scanned
remainder and a contiguous gap of 1,073,741,855 integers, but the
endpoint and remainder records needed to check that report are missing.
The
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded compiled scanner and separate certificate checker]]
provide complete 2^50 and 2^54 cases only; they supply no larger-rung
kill or remainder-coverage result. Completing the 2^60 scan is a
compiled-engine workload using the same certificates, depth guard
(n <= K - 172), and constants. The whole-rung census is about 46 times
the 2^58 census; after reusing L369's exclusion, 46,891,826,020
additional candidates still need coverage unless checked remainder records
establish more. A census ratio does not determine certificate depths,
throughput, or the cost of completing an unidentified gap.

**Why it matters.** Each rung pushes the corner-cell exclusion floor
by a factor 4 in habitable height. The full habitable window is
between 2^72 and 2^73 above the floor at L230's specified closing
ceiling. Reaching that ceiling would close m = 92 under the hypotheses
of its window reduction; see the
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|exact endpoint and
census calculation]]. The 2^60 rung is a smaller extension whose complete
certificate workload has not been measured by the retained small cases.
