---
name: theory/g0_cycles/L2182_finite_window_monotonicity
desc: >-
  L2182: no finite-window additive binary potential, even with a bit-length
  term and a finite-image correction, increases strictly along every
  sufficiently large positive odd Collatz step.
tags: []
sources: []
id: L2182
statement: >-
  Let W>=1, let w be any real function on {0,...,2^W-1} with w(0)=0,
  and define F(n)=sum_(j>=0) w(floor(n/2^j) mod 2^W) for positive
  integers n. Let a be real, R a real-valued function on the positive
  integers with finite image, G(n)=a*bit_length(n)+F(n)+R(n), and
  U(n)=(3n+1)/2^v_2(3n+1) for positive odd n. If G(U(n))>=G(n) for
  every odd n>=B for some finite B, then a=0 and there exists a real
  function h on {0,...,2^(W-1)-1} such that
  w(b)=h(b mod 2^(W-1))-h(floor(b/2)) for every b. Consequently no
  choice of these data satisfies G(U(n))>G(n) for every sufficiently
  large odd n.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:28:35Z
---

# theory/g0_cycles/L2182_finite_window_monotonicity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2182_finite_window_monotonicity/_proof|_proof]]: Repeated exponent-two inverse chains compare every periodic binary mean to the uniform mean; a directed-graph potential forces a coboundary.

***

The [proof](_proof.md) uses ordinary integer inverse chains, elementary
binary-period equidistribution after division by powers of three, and
the finite directed graph of overlapping binary windows. It applies
to every finite width and every lower threshold, with arbitrary real
weights. It assumes neither Collatz convergence nor the absence of cycles.

**Standing.** Complete author-recorded proof, tier 0; no independent review
or formalization. The proof is noncomputational and has no external theorem
premise. Its arithmetic and graph arguments, including the constant binary
patterns and the length-term repair, are explicit.

**Scope.** This rules out a particular proposed uniform certificate in the
[[research/g0_cycles/shared_integer_values/certificate_limits|shared-value
argument]]. It excludes no integer orbit and does not settle L526.
The monotonicity premise concerns every sufficiently large odd integer.
A condition restricted to candidate cycles by additional shared-value
constraints is outside that premise, as are unbounded non-additive
automaton values and a window width growing with the input.

Finite leading-bit, trailing-bit or automaton-state corrections are included
through R. Arbitrary bounded corrections also give the nonexistence of a
uniformly positive increment; finite image is retained for the stated
pointwise-strict conclusion.

## Roadmap

The stated certificate obstruction is complete at author standing. The
remaining cycle argument needs joint integer constraints or a certificate
outside this class; no such uniform construction is provided here.
