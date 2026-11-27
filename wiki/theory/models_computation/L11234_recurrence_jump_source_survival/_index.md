---
name: theory/models_computation/L11234_recurrence_jump_source_survival
title: "Recurrence-jump survival of a centered source direction"
desc: "A jump in finite recurrence order prevents rank loss through a chain of source quotients; a cofinal height supplier remains conditional."
tags: []
sources: []
id: "L11234"
statement: "Let h_0,...,h_(2J) be nonzero rationals whose minimum rational forward-recurrence order has a strict jump to J+1. Let p>q>0, R!=0 and b_0 be rational, lambda=p/q, and qb_(i+1)=pb_i+Rh_i through i=2J. For 0<=K<=J put N=2J+2-K and H_K=(h_(r+i))_(0<=r<K,0<=i<N). Then H_K has rank K, and adjoining the two rows (b_i)_(i<N) and (lambda^i)_(i<N) gives rank K+2. If P_K projects orthogonally off the rows of H_K and u_K=P_K(b_i)_(i<N), then u_K is nonzero throughout this chain, P_(K+1)D_Lu_K=u_(K+1), and qP_(K+1)D_Ru_K=pu_(K+1), where D_L and D_R delete the last and first coordinate respectively. An infinite positive ordinary binary-GE path would have unbounded such jump indices. Along those indices, a cofinal spanning-height supplier below the exact conductor would exclude that path; no such height supplier is asserted."
status: "proved"
tier: 0
depends_on: ["L11231", "L11233"]
created: 2026-10-29T09:00:00Z
updated: 2026-10-29T09:02:59Z
---

# Recurrence-jump survival of a centered source direction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11234_recurrence_jump_source_survival/_proof|_proof]]: Finite recurrence jumps supply nonzero quotient directions, with the arithmetic height obligation retained.

[[theory/models_computation/L11234_recurrence_jump_source_survival/evidence/_index|evidence/]]: Exhaustive small binary ranks, complete native row prices and the larger-alphabet height control.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the rank statement, exact quotient correspondence, cofinal native jump
indices and a conditional arithmetic consumer. It gives no uniform
bound on useful integer-row height. No independent examination or Lean
proof is held.

The algebraic statement applies to nonzero rational correction words.
The cofinal consumer separately requires one positive ordinary integer
source, the binary alphabet and the exact native conductor. A quotient
direction that survives need not have an inexpensive integer lift.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/theory/models_computation/L11234_recurrence_jump_source_survival/evidence/main.py`.
The evidence checks all eligible binary words through J=5 up to global
sign, six fully priced native rows, and the stated larger-alphabet
control. These finite checks do not supply the uniform height estimate.

## Roadmap

[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231 supplies the exact useful-value and inverse-lift price]].
[[theory/models_computation/L11233_finite_native_ge_root_credit/_index|L11233 supplies bounded-source credit]].
The remaining link is an affordable useful row at the same original
source. The present result permits recurrence-jump horizons to be used
without assuming that a projected source survives a dimension loss.
