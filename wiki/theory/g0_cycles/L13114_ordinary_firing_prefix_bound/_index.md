---
name: theory/g0_cycles/L13114_ordinary_firing_prefix_bound
desc: "Every legal firing prefix of an admitted positive charge retains at least the ordinary source carry."
tags: []
sources: []
id: L13114
statement: |
  Let e_i>=1 and positive odd integers x_i satisfy
  2^e_i x_(i+1)=3x_i+1 cyclically. Write p_i=2^e_i,
  (Lv)_i=p_i v_i-3v_(i-1), and y_i=x_(i+1).
  Let C be an integer vector with C>=1 and v=L^(-1)C integral.
  A legal firing at i subtracts p_i chips at i and adds three at i+1,
  and is permitted only when the current charge at i is at least p_i.
  Every legal prefix with firing counts n satisfies
  0<=n<=v-y, hence L^(-1)(C-Ln)>=y.
  In particular, if min x=m>1 is anchored at zero, a reached
  Mersenne charge C'_i=2^H_i-1 with legal literal exponents can lower
  that minimum only if H_0>=2. No stable such charge can lower it.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T08:02:20Z
---

# theory/g0_cycles/L13114_ordinary_firing_prefix_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13114_ordinary_firing_prefix_bound/_proof|_proof]]: An integral stabilizing script bounds every legal prefix; terminal height at a minimum is too small.

***

**Standing.** Complete author argument, tier 0; no independent examination.
The [proof](_proof.md) gives the integral least-action bound and the exact
stable-carry decoder. It excludes terminal stabilization as a strict-minimum
constructor, not the source cycle or partial scripts with higher heights.

The [[research/g0_cycles/source_context_carries/carry_firing/_index|carry-firing
sketch]] states the remaining selector. Its [shared evidence](../../../research/g0_cycles/source_context_carries/carry_firing/evidence/_index.md)
replays finite native controls; the uniform bound follows from the proof.

## Roadmap

The stated firing-prefix bound is complete. Useful partial checkpoints
with larger height require a separate selection argument.
