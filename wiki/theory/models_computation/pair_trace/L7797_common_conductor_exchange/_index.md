---
name: theory/models_computation/pair_trace/L7797_common_conductor_exchange
desc: "An adjacent parity exchange is a common-modulus rotation with exact wrap, fine phase and joint Fourier multiplicity."
tags: []
sources: []
id: L7797
statement: |
  On the nonzero ternary states and pullbacks E,O of L7795, put C=EO-OE.
  At a state (r,q), the EO and OE terminal representatives have common
  modulus Q=3q and are respectively p=4^{-1}(3r+2) mod Q and
  u=4^{-1}(3r+1) mod Q, in 1,...,Q-1.
  After the same suffix of length t and v odd branches their representatives
  satisfy p_w=u_w+3^v d-3^v Q chi_w, where
  d=2^{-(t+2)} mod Q in 1,...,Q-1 and chi_w=1_{u_w+3^v d>3^v Q}.
  They share a fine residue a modulo 3^v. If v>0 then a>0.
  Writing u_w=3^v j+a and epsilon=a/3^v, their f difference is
  L(((j+d) mod Q+epsilon)/Q)-L((j+epsilon)/Q).
  For any multiplicity N(j) of these actual ordered pairs with common
  Q,t,v,a, v>0, this signed sum equals
  Q^{-1} sum_{l=1}^{Q-1} Nhat(-l)
  (exp(2 pi i l d/Q)-1) Lhat_epsilon(l),
  with negative-exponential discrete Fourier transforms.
  The v=0 term retains its two actual nonzero endpoints separately.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:17:10Z
---

# theory/models_computation/pair_trace/L7797_common_conductor_exchange

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7797_common_conductor_exchange/_proof|_proof]]: Affine proof of the common-conductor rotation and its exact Fourier representation.

***

The [proof](_proof.md) derives the modular transport from the affine branch
maps and finite Fourier inversion. Definitions agree with
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|the harmonic marking construction]];
no conclusion of that claim is needed for the exchange identity.
No estimate of the nonzero Fourier modes is included.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/_index|exact finite evidence]]
checks 3937 prefix/suffix pairs, including 2379 wraps, and retains a
counterexample to unit discrepancy of the coarse multiplicities.
Finite testing supplements the algebraic proof; it gives no all-depth
multiplicity bound.

## Roadmap

Use the identity in the
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/exchange|ordered positional transport]]
to control the signed residual current. Complete coarse cycles cancel,
but incomplete cycles and the all-even suffix remain unpaid.
