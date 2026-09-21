---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60
desc: |
  Door (open): extend the corner-cell exclusion from 2^58 to 2^60.
  The census is certified (47,934,314,122 candidates), but the
  reported gap has no retained exact endpoints or checked remainder
  coverage. Completion needs those records or certificates for the
  portion beyond L369. The retained finite products cover the 2^50,
  2^54 and 2^55 slices, all inside L369's held 2^58 interval; the
  whole-rung census ratio is not a measured runtime.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-09-17T07:43:54Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60

[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/_index|leads/]]: Finite certificate approaches to the unclosed 2^60 corner-slice door.
The retained symbolic-prefix lead checks three smaller slices (h50, h54,
h55), measures witness compression and records what a bounded extension
must supply.

***

**Status: open; exact completion inputs are unavailable.** The retained
material reports a gap of 1,073,741,855 integers, but gives no exact
endpoint pair or endpoint inclusion convention, and no complete surviving
scan/accounting record for the purported scanned remainder. The length
does not identify a runnable interval or establish the remainder's coverage.
These inputs must be recovered before a bounded completion can be specified.
Inside the repository they are absent: at revision `429109d0d`, a search of
every commit reachable from it for the gap figure, written with and without
thousands separators (`git log -S` on the raw figure over that history, and
`git grep` for both forms at that revision), finds it in prose at six places
(this page twice, the L369 card, its proof, its bounded-scanner contract and
the corner-slice collection page), none with an endpoint pair, an inclusion
convention or a remainder record, and otherwise only as an unrelated
`check_x` value in an L205 Terras certificate output present from the
initial import `f58f5409a` until `c0603fda6` removed it. The search keys on
the figure, so a record stating the endpoints without the length would
escape it, and absence outside the repository is not certified.

**The approach.** Run the identical DIP/BUDGET certificate scan over
the 2^60 candidate census. The census itself (47,934,314,122
candidates) is certified from the same edges and keep test as the
2^58 slice. The source reports whole-slice accounting on a scanned
remainder and a contiguous gap of 1,073,741,855 integers, but the
endpoint and remainder records needed to check that report are missing.
The
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded compiled scanner and separate certificate checker]]
provide complete 2^50 and 2^54 cases; the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete h55 input record retains an exact DIP/BUDGET witness for each of its 3,841,302 candidates]];
the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|symbolic finite-prefix producer and separate checker partition the 2^50 and 2^54 slices with zero residual]];
and the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/_index|retained h55 manifest partitions the 2^55 slice with zero residual]],
which
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/combined_result|both the producer and the separate checker accept]].
These three finite products (h50, h54, h55) are author-recorded checks that
confer no tier; all lie inside the 2^58 exclusion L369 holds at tier 0.
[[theory/g0_cycles/L721_clipped_fixed_word_partitions/_index|L721 records
their fixed-word object and letter minima]] and
[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_index|L722 records
the terminal-tail minima, constructed at h50 only]], both author-recorded
proofs at tier 0. None of these raises the exclusion height or supplies a
larger-rung kill or remainder-coverage result. Completing the 2^60 scan is a
compiled-engine workload using the same certificates, depth guard
(n <= K - 172), and constants. The whole-rung census is about 46 times
the 2^58 census; after reusing L369's exclusion, 46,891,826,020
additional candidates still need coverage unless checked remainder records
establish more. A census ratio does not determine certificate depths,
throughput, or the cost of completing an unidentified gap. A larger
computation, the `2^60` kill or any whole-band certificate scan, needs a
declared mathematical decision and an exact acceptance contract (inputs,
coverage property, checker independence, witness retention) before it runs.
The input to that decision is a coverage and cost specification for the
dominant bands `r = 22` and `r = 23`, which hold 37,989,354,192 of the rung's
47,934,314,122 first-order candidates and whose missing link the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/_index|scalability
lead names as finite cost transfer in the dominant bands with exact endpoint
occupancy]].

**Why it matters.** Each rung pushes the corner-cell exclusion floor
by a factor 4 in habitable height. The full habitable window is
between 2^72 and 2^73 above the floor at L230's specified closing
ceiling. Reaching that ceiling would close m = 92 under the hypotheses
of its window reduction; see the
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|exact endpoint and
census calculation]]. The 2^60 rung is a smaller extension whose complete
certificate workload has not been measured by the retained small cases.
