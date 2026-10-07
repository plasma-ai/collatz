---
name: research/g0_cycles/real_relaxation_barrier_l5/doors/full_orbit_chain_sharpening
desc: |
  Door (open): extend the barrier to proofs that also use the full
  real orbit chain -- prescribed parity word, all rotations of the
  forced real solution required above the floor. At record rungs the
  dip branch is closed by the proved L86 octave law (the whole
  rotation orbit pinned to one octave); generic tight rungs remain
  open, and a drafted banded-barrier consumer is the actionable next
  step.
tags: []
sources: []
status: open
created: 2026-07-23T17:10:00Z
updated: 2026-10-07T21:00:37Z
---

# research/g0_cycles/real_relaxation_barrier_l5/doors/full_orbit_chain_sharpening

[[research/g0_cycles/real_relaxation_barrier_l5/doors/_index|..]]

***

**Status: open.**

**The question.** The barrier of
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] retains only the
product identity, the floor, and true size bounds. The stronger barrier with
the full real *orbit chain* retained — a prescribed parity word v,
with all n rotations of the forced real solution
x(σ^i v) = rho(σ^i v)/(2^n − 3^k) required ≥ B — is not proved.
Either outcome is progress: if balanced (Sturmian-like) words keep
all rotations comparable, the barrier extends to proofs using the
full real chain structure; if some rotation always dips below every
floor for large k, *that* dip is itself a new exclusion mechanism.

**Proved state.** At record rungs (L46's above-side
convergent/semiconvergent ladder, where near-misses concentrate) the
dip branch is closed by the proved
tier-0 [[theory/g0_cycles/L86_rung_word_octave_law/_index|L86]], the
rung-word octave law: its clauses (ii)-(vi) pin the whole rotation
orbit of the rung word's rational cycle to the octave
[x*/(2 ln 2), x*/ln 2] with explicit certified error factors,
x_max/x_min → 2 along the ladder, and the floor corollary with
two-sided thresholds converging to 2 ln 2 B — no dip anywhere. So
for Sturmian words at record rungs the barrier extends to full
chain-and-size templates with explicit constants. Generic tight
rungs (partial-quotient spikes) remain open — exactly where a
bounded-partial-quotients hypothesis would live.

**A drafted consumer, not yet landed.** A banded-barrier statement
is drafted on top of the octave law: real-relaxation witnesses on
upper-convergent rungs with x_min confined to an explicit factor-2
octave band, so that any integrality-consuming mechanism must
discriminate *position inside the octave*. The draft has not
entered a chain; with L86 proved its blocker is cleared, and
landing it is the door's actionable next step — recorded here, not
as a claim.
