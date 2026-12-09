---
name: theory/g1_tower/L12299_literal_h1_approximation_controls
title: Literal deep-checkpoint controls for approximation and real mass
desc: Explicit nonrational literal formal H1 words have sublinear odd runs; one has finite real mass but weak truncation precision, while another has logarithmically divergent real mass within a polynomial prefix envelope.
tags: []
sources: []
id: L12299
statement: |
  Put rho=2/3, alpha=log2(3), beta=alpha-1, A0=0, and define the
  literal even-letter series by c_(i^2)=2^Ai-2^A_(i-1), i>=1,
  with every other coefficient zero. Each of the choices
  Ai=floor(i^2/2) and Ai=floor(beta*i^2-log2(i)) gives a
  nonrational formal parity word satisfying H1: at all sufficiently
  late times attaining the future maximum of 3d_t-2t, the remaining
  odd-run depth d_t tends to infinity. Its run lengths divided by
  elapsed time tend to zero. For the first choice F(rho) converges
  in the reals. Writing Cstar=-F(rho) in Q_2 and S_i for the real
  rational truncation through i^2, v2(Cstar+S_i)=(i+1)^2+Ai and
  log2 H(S_i)=alpha*i^2+O(log i), so their ratio tends to
  (3/2)/alpha<1. For the second choice the real prefix sums grow
  as Theta(log n), despite being O(n^(1/6)). For the first choice,
  the scaled real tail beta_k=(3^k/2^(k+E_k))(S_infinity-S_prefix_k)
  tends to zero at run starts k=i^2 but tends to infinity at
  k=(i+1)^2-1 immediately before the next even block. These are
  formal controls, with no asserted ordinary positive integer source.
  They do not refute an approximation or finite-mass theorem using
  additional arithmetic of one actual divergent integer source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:45:00Z
updated: 2026-12-09T08:08:24Z
---

# Literal deep-checkpoint controls for approximation and real mass

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12299_literal_h1_approximation_controls/_proof|_proof]]: Decreasing anchor scores prove H1 for two square-support literal words; exact leading valuations and harmonic real atoms distinguish their approximation and tail behavior.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
establishes the infinite statements. The
[[theory/g1_tower/L12298_native_source_root_division/evidence/_index|shared exact evidence]]
checks finite instances directly from the formulas, including the reduced
odd denominators and the anchor comparisons.

The first family prevents inferring proportional all-odd runs or strong
rational-truncation approximation from deep checkpoint depths alone.
It does not rule out coupled approximants or other repetitions. The
second prevents replacing an actual-source finite-real-mass premise by
formal H1, literal coefficients and an unspecified polynomial prefix
envelope. Neither family is asserted to be an orbit of a positive integer.

These are controls for
[[research/spine_potential/g1_tower_kill_l527/native_root_repairs|the approximation and real-tail repairs of native source-root selection]],
not counterexamples to L527.

## Roadmap

The stated formal H1 control families are closed at author standing (tier 0; no independent review or Lean formalization). Developing coupled approximants and real-tail controls for actual positive integer H1 orbits in [[research/spine_potential/g1_tower_kill_l527/native_root_repairs|the native root-repairs analysis]] remains open.
