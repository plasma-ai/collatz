---
name: theory/g0_cycles/L2827_minus_linked_period_minima
desc: "Five size-compatible minus-linked native half cycles are least-period, so minus cancellation cannot replace plus cancellation in a shorter-cycle supplier."
tags: []
sources: []
id: L2827
statement: |
  The five exponent words specified in the proof, at respective native
  forcings d=59,499,149,3607,1091, have primitive odd periods
  K=6,10,26,34,82 and clocks A=10,16,42,54,130. Every phase is at
  least 3d. Each has an equal-count half cut w=uv with
  (2^(A/2)-3^(K/2)) dividing C(u)+C(v), but no equal-count cut has
  (2^(A/2)+3^(K/2)) dividing C(u)-C(v). At each forcing d there is
  no positive integer cycle of primitive odd period below K other
  than the distinguished fixed point x=d. Here the map is
  x -> (3x+d)/2^v2(3x+d), and C is the ordinary exponent-word carry.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:53:02Z
---

# theory/g0_cycles/L2827_minus_linked_period_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2827_minus_linked_period_minima/_proof|_proof]]: Literal witnesses and exact minimum budgets prove the five native least-period assertions.

***

**Standing.** Author-recorded proof with exact finite evidence, tier 0.
No independent examination or Lean warrant is claimed.

The [[theory/g0_cycles/L2827_minus_linked_period_minima/_proof|proof gives a complete finite minimum bound]]
and checks every possible smaller-period cycle, including exceptional
fixed points. The word "nontrivial" here means other than x=d; it does
not mean nonconstant, since other fixed points can exist at native
forcing.

The [[research/g0_cycles/nonaffine_words/native_traces/_index|half-source analysis uses these examples to distinguish the two cancellations]].
They refute a size-compatible supplier using only the minus factor.
They do not satisfy the plus-linked supplier's hypotheses and do not
refute its ordinary instance.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/native_traces/evidence/_index|evidence scope]]
separates these complete finite exclusions from the exploratory supply tests.

## Roadmap

The stated native obstruction is complete at author standing. Ordinary
coverage remains open in the linked half-source analysis.
