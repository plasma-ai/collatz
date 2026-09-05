---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60
desc: |
  Door (open): extend the corner-cell exclusion from 2^58 to 2^60.
  The census is already certified (47,934,314,122 candidates) and
  the certificate discipline is unchanged; what is missing is the
  kill scan over one contiguous subrange of about 2^30 integers plus
  a re-audited whole-slice accounting. Pure compute at roughly 46x
  the 2^58 workload; no new mathematics.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60

[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|..]]

***

**Status: open.**

**The approach.** Run the identical DIP/BUDGET certificate scan over
the 2^60 candidate census. The census itself (47,934,314,122
candidates) is certified from the same edges and keep test as the
2^58 slice, and the whole-slice accounting identity holds on the
scanned portion; the only gap is a contiguous subrange of
1,073,741,855 integers that was never scanned. Completing it is a
compiled-engine workload — the candidate count is 46x the 2^58
census, and scan cost scales roughly quadratically in the slice
height — with no new mathematics: the certificates, the depth cap
analysis (n <= K - 172), and the constants all transfer verbatim.

**Why it matters.** Each rung pushes the corner-cell exclusion floor
by a factor 4 in habitable height. The full habitable window is
about 2^73.9 above the floor (the closing price of L230), so rungs
alone do not close the cell — see the sibling full_window door —
but 2^60 is the next fully-priced step and its completion cost is
known.
