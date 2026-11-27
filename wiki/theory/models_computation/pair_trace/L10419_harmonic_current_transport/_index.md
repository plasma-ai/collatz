---
name: theory/models_computation/pair_trace/L10419_harmonic_current_transport
desc: "The full marked endpoint primitive is exactly isometric under ideal fair transport, with a literal signed carry correction."
tags: []
sources: []
id: L10419
statement: |
  Use L7795 on the positive shortcut root tree (2,3).
  For n>=1, 0<=k<n and a length-n word with h odd letters put R=3^{n+1},
  t=3^{n-h}r and D_{n,k}=(n-k)binom(n,k)2^{n-k}.
  Set mu_{n,k}(t)=sum_{w:t_w=t}binom(h(w),k)(2h(w)-n-k).
  It has mass zero and M_{n,k+1}-M_{n,k}
  =-log(3)/2+D_{n,k}^{-1}sum_t mu_{n,k}(t)L(t/R).
  For a finite zero-mass signed state measure nu, let
  N(nu)=integral_0^1 (P_nu(x))_+ K(x) dx,
  where P_nu is its cumulative phase mass and K(x)=sum_{j>=0}(x+j)^{-2}.
  If B splits each phase alpha equally to alpha/2 and (alpha+1)/2,
  then N(B nu)=N(nu). The actual fair map J=(E+O)/2 satisfies
  N(J nu)<=N(nu)+(1/2)sum_{r,q}nu_-(r,q)Delta(r,q),
  with Delta=L(alpha_O^0)-L(alpha_O),
  alpha_O^0=(r/q+1_{r even})/2 and alpha_O=alpha_O^0+1/(6q).
  All actual phases and multiplicities are retained.
status: proved
tier: 0
depends_on: [L7795]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:52:28Z
---

# theory/models_computation/pair_trace/L10419_harmonic_current_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_proof|_proof]]: Exact full marked primitive, ideal fair isometry and signed carry correction.

***

The full boundary and all odd counts are combined before a positive part is taken. This supplies exact propagation, not the unpaid parity forcing.

**Dependency roles.** [[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|L7795 defines the marked means, states and positive harmonic loss]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
