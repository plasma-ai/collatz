---
name: theory/g2_divergence/L4401_sparse_integer_resolvent_errors
title: Sparse integer errors defeat weak resolvent estimates
desc: One fixed-source integer sequence has every shallow pd restriction and long exact orbit segments, but its nonzero transfer errors have finite weak norms while its parity trace has no regular arc.
tags: []
sources: []
id: L4401
statement: |
  For every integer Q >= 1 there are a positive integer n_Q and a
  pairwise distinct positive integer sequence N_t, with N_0=n_Q,
  whose literal depths d_t=v_2(N_t+1) have cofinally many pd times
  of depth two. Here pd means d_(k+h)<=d_k+floor(2*h/3) for all h>=0.
  The parity trace sum_(t>=0) (-1)^N_t*s^t has no uniformly bounded
  radial L2 norm on any nonempty time arc. For shortcut 3x+1, the
  sequence follows exact orbit segments interrupted at infinitely
  many times k_i by nonzero errors Delta_i=N_(k_i)-T(N_(k_i-1)).
  Every transition preserves v_2(T(N_t)+1)=v_2(N_(t+1)+1).
  Put G=sum s^t*u^N_t and E=(1-s*L)G-u^n_Q. For every nonnegative
  summable weight alpha_q, the all-level error norm D_alpha defined
  in the proof is finite if and only if sum alpha_q*log(q+2) is finite.
  With w(z)=(1+|log z|)^2, the supremum over |s|<1 and roots zeta of
  order dividing 2^Q of integral_0^infinity w(z)*|E(s,zeta*exp(-z))|^2
  dz/z is finite. The construction with Q=3 has n_Q=767.
status: proved
tier: 0
depends_on: [L4270]
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# Sparse integer errors defeat weak resolvent estimates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_proof|_proof]]: A growing pd tape, a finite affine exclusion argument, and exact dyadic error norms with a logarithmic threshold.

[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence/_index|evidence/]]: Exact finite parity, depth, reset, source, and residue-norm checks of the explicit construction, with its infinite conclusions left to the proof.

***

**Standing.** Author-recorded construction, tier 0. The sequence has
deliberately nonzero transfer errors. It is not a Collatz orbit and does
not refute L528 or an estimate that uses the exact zero-error equation.

**Dependency roles.** [[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_index|L4270
supplies the local quadratic right-limit lemma]] used to exclude a regular
arc for a formal tape with a half-step right limit. Its orbit criterion is
not applied to this sequence. The [proof](_proof.md) constructs the tape,
the integer sequence, and the error estimates directly.

**Area frame.** [[theory/g2_divergence/_index|The divergence area distinguishes
formal and inhomogeneous obstructions from actual integer-orbit results]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|localized
transfer sketch uses the construction to test error norms and scalar
projectors]]. It rules out a global finite-norm inhomogeneous bound using
the displayed weak norms. A sufficiently small error threshold depending
on the source, or a stronger error norm, is not refuted.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence/main.py`.
The deterministic finite check reconstructs the first 20,149 values,
including the errors between exact segments. Its finite checks do not
replace the infinite growth, pd, or norm arguments.

## Roadmap

The scoped obstruction is complete at author standing. Error norms uniform
in dyadic resolution, and summable weights with infinite logarithmic
moment, detect this construction. A source-dependent operator estimate in
such a space remains open.
