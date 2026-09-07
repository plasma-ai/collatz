---
name: research/g0_cycles/conditional_cycle_length_floor_l4/doors
desc: |
  Doors of L4: the hardened Corollary-29 re-execution (open; the
  only independent discharge of the program-reliance leg), the
  next-m-increment push (walled: the per-m iteration stalls at
  m = 92 even at the raised floor), and the kernel-verified floor
  ladder (open: replace the program-reliance floor premise with a
  kernel theorem).
tags: []
sources: []
created: 2026-07-23T17:03:15Z
updated: 2026-09-07T06:00:46Z
---

# research/g0_cycles/conditional_cycle_length_floor_l4/doors

[[research/g0_cycles/conditional_cycle_length_floor_l4/_index|..]]

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/hardened_cor29_rerun/_index|hardened_cor29_rerun/]]: Door (open): discharge the program-reliance leg of L4 by a hardened
re-execution of Hercher's Corollary-29 computation -- race-free,
exact or outward-rounded arithmetic. No cheap certificate exists
(the proof object is the whole pruning tree); the run is bounded
above by the published five-week single-machine scale and is
embarrassingly parallel.

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/kernel_verified_floor/_index|kernel_verified_floor/]]: Open door: replace the program-reliance convergence floor in this
claim's premise with a kernel-verified one. A chunked
kernel-decide pattern (census checker + proved soundness chain +
strong induction, no mathlib, no native_decide) has been built to
H(2^20) (recorded, not re-run here); its projected ladder reaches
a kernel floor near 2^48 — below the unverified 2^71/2^74 sweeps,
but of strictly higher warrant grade than any floor this claim can
cite.

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/next_m_increment/_index|next_m_increment/]]: Door (walled at current floors): push m >= 92 to m >= 93 by
re-running the per-m iteration at the raised floor. The re-run was
performed and the iteration stalls at m = 92 even at
X_0 = 2^71 - 1, a factor ~1.7 below the Simons--de Weger ceiling;
the walling claim is L119, the Hercher ladder stall. Reopening
requires floor growth of verification-record scale.

***

One folder per door; each door page carries its own status (open |
walled | dormant).
