---
name: research/g0_cycles/locked_block_exclusion_l368/doors/lock_frontier
desc: |
  Open door: extend and upgrade the lock certification frontier --
  credit the j = 21/22 exact upgrades (parameters exist, no PASS
  record), upgrade j = 24 from interval to exact grade, and push
  discovery past the j = 25 negative (expected depth ~ c 2^j needs
  a backchain cap of ~4e8 and compiled arithmetic).
tags: []
sources: []
status: open
created: 2026-07-23T20:20:00Z
updated: 2026-10-07T20:50:24Z
---

# research/g0_cycles/locked_block_exclusion_l368/doors/lock_frontier

[[research/g0_cycles/locked_block_exclusion_l368/doors/_index|..]]

***

**The approach.** The frontier work is purely computational and cleanly
staged. (1) j = 21/22: death parameters are recorded (k* = 12,793,477
and 11,476,598; L368's proof records no slope for either) but the
exact-grade re-runs were never
credited -- a fresh certified run of the cycle-half certificate at the
recorded parameters closes them. (2) j = 24: upgrade the interval-grade
lock (q = 72,788,200) to exact grade by the same divide-and-conquer
rho construction and integer orbit. (3) j >= 25: pure discovery -- the
j = 25 backchain survived 2.5e8 steps without death; the empirical depth
growth q_j ~ c 2^j prices the next cap at ~4e8 steps. All three need
compiled big-integer arithmetic (a pure-Python step at these scales
costs ~30 ms; the record's route was C with GMP).

**Why open.** The theorem needs none of this -- the exclusion is
j-uniform and unconditional -- but each certified lock feeds the
death-side dichotomy bookkeeping downstream (which blocks carry their
unique attracting cycle), and the honest negative at j = 25 is the only
frontier row that is a question rather than a certificate. The fence
kept on this claim is binding: j = 21/22 are NOT credited until a PASS
record exists.
