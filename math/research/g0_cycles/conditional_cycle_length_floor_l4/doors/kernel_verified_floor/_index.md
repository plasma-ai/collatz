---
name: research/g0_cycles/conditional_cycle_length_floor_l4/doors/kernel_verified_floor
desc: |
  Open door: replace the program-reliance convergence floor in this
  claim's premise with a kernel-verified one. A chunked
  kernel-decide pattern (census checker + proved soundness chain +
  strong induction, no mathlib, no native_decide) has been built to
  H(2^20) (recorded, not re-run here); its projected ladder reaches
  a kernel floor near 2^48 — below the unverified 2^71/2^74 sweeps,
  but of strictly higher warrant grade than any floor this claim can
  cite.
tags: []
sources: []
status: open
created: 2026-07-23T23:01:20Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/conditional_cycle_length_floor_l4/doors/kernel_verified_floor

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/_index|..]]

***

**What it gives this claim.** The m >= 92 clause consumes a
verification floor at program-reliance grade (C++ sweeps; the
program-reliance rider is explicit in _proof.md). No kernel-verified
Collatz convergence floor exists anywhere; this door's route
produces one — "every 1 <= n < N reaches 1" as a genuine kernel
theorem — so the floor premise, at whatever height the ladder is
verified, stops being the weakest link in the warrant chain.

**The landed pattern (recorded, not re-run here).** A standalone
Lean module: census checker plus a proved soundness chain plus a
strong-induction wrapper, no mathlib, no native_decide. A
monolithic depth-20 decide breaches the elaborator budget; the
chunked depth-16 pattern lands H(2^20) in ~14 CPU-minutes,
parallelizable, at measured kernel throughput ~4.3-4.9e3
walk-steps/s/core. Exact orbits in the kernel — nothing
statistical, so the route is exempt from the profile-blindness
walls of this area.

**The ladder and its cost.** H(2^32) at roughly two core-days; H(2^40)
and H(2^48) at successive computational rungs. A kernel floor at ~2^48
does not reach the 2^71 premise of the current m <= 91 closure —
the door's honest gap — but every rung raises the
kernel-conditional variant of this claim, and the chunk pattern is
the same one the Lean phase needs for any census-shaped plank.

**First test.** Package the full 16-chunk H(2^20) plus
census-additivity as one importable module; then H(2^32).
