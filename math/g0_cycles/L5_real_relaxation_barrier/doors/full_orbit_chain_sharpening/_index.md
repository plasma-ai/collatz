---
name: g0_cycles/L5_real_relaxation_barrier/doors/full_orbit_chain_sharpening
desc: |
  Door (open): extend the barrier to proofs that also use the full
  real orbit chain -- prescribed parity word, all rotations of the
  forced real solution required above the floor. At record rungs the
  dip branch is empirically closed (the whole rotation orbit lies in
  one octave); generic tight rungs remain open, and a banded-barrier
  consumer statement was drafted but never entered a chain.
tags: []
sources: []
status: open
created: 2026-07-23T17:10:00Z
updated: 2026-07-23T17:10:00Z
---

# g0_cycles/L5_real_relaxation_barrier/doors/full_orbit_chain_sharpening

[[g0_cycles/L5_real_relaxation_barrier/doors/_index|..]]

***

**Status: open.**

**The question.** The barrier proved here retains only the product
identity, the floor, and true size bounds. The stronger barrier with
the full real *orbit chain* retained — a prescribed parity word v,
with all n rotations of the forced real solution
x(σ^i v) = rho(σ^i v)/(2^n − 3^k) required ≥ B — is not proved.
Either outcome is progress: if balanced (Sturmian-like) words keep
all rotations comparable, the barrier extends to proofs using the
full real chain structure; if some rotation always dips below every
floor for large k, *that* dip is itself a new exclusion mechanism.

**Empirical state.** At record rungs (the upper-convergent pairs
where near-misses concentrate) the dip branch is closed: exact
computation across record rungs shows the whole rotation orbit of
the forced real solution converging into a single octave
[x*/(2 log 2), x*/log 2], with max/min → 2 exactly — no dip
anywhere. So for Sturmian words at record rungs the barrier
empirically extends to full chain-and-size templates, with explicit
constants (real-satisfiable whenever x* ≥ 2B log 2). The octave law
at record rungs is L86, the rung-word octave law. Generic tight
rungs (partial-quotient spikes) remain open — exactly where a
bounded-partial-quotients hypothesis would live.

**A drafted consumer, never landed.** A banded-barrier statement was
drafted on top of the octave empirics: real-relaxation witnesses on
upper-convergent rungs with x_min confined to an explicit factor-2
octave band, so that any integrality-consuming mechanism must
discriminate *position inside the octave*. The draft entered no
chain (it awaited the octave law reaching verified status) and is
recorded here as the door's next concrete step, not as a claim.
