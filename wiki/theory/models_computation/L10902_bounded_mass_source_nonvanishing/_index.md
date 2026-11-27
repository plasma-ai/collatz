---
name: theory/models_computation/L10902_bounded_mass_source_nonvanishing
title: "Bounded-mass nonvanishing at one ordinary source"
desc: "Small residuals force forward or backward zero propagation; the bounds retain a fixed mass cap and the original source price."
tags: []
sources: []
id: L10902
statement: |
  Put p=243,q=128,R=115 and lambda=p/q. Suppose positive integers
  y_j satisfy q y_(j+1)=p y_j+R epsilon_j for all j>=0, with
  epsilon_j in {0,1}. For any nonzero c in Z[X], put
  P_c=sum max(c_i,0), M_c=sum max(-c_i,0), m=max(P_c,M_c),
  z_j=sum c_i y_(i+j) and e_j=sum c_i epsilon_(i+j).
  If m<q, then z_j is nonzero at every j; under that same mass
  hypothesis, e_j=0 for a<=j<a+J implies
  q^J<=|z_a|<m lambda^(a+deg c)(y_0+1), for a>=0,J>=1.
  If P_c+M_c<q and e_j=t for a<=j<a+J, then
  q^J<=|z_a+t|<=m lambda^(a+deg c)(y_0+1).
  On any finite available endpoint string, m<p and z_b=0 imply
  z_j=e_j=0 for every 0<=j<b. The threshold m<p for this last
  backward implication is sharp among finite native positive sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Bounded-mass nonvanishing at one ordinary source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10902_bounded_mass_source_nonvanishing/_proof|_proof]]: Small residuals force forward or backward zero propagation; the bounds retain a fixed mass cap and the original source price.

***

The statement in the metadata uses one fixed ordinary integer source,
not a sequence of unrelated congruence representatives. The homogeneous
mass cap permits at most 254 nonzero coefficients; it does not supply a
growing-term selector. The affine version requires a total-mass cap,
not just the two separate signed caps.

The direct source-factor fixture has signed mass 243. It refutes
unrestricted nonvanishing but does not establish optimality of the
forward threshold 127. The interval of masses 128 through 242 is not
settled by the forward argument.

## Roadmap

The bounded-mass implications and their prices are proved at author
standing. [[theory/models_computation/L10903_light_binary_window_selection/_index|The light word-only supplier is false]],
so the remaining route needs a source-specific hypothesis or a paid
growing-mass direction. [[research/models_computation/source_sensitive_nonvanishing/quotient_lifts|The mixed-sign quotient proposal]]
states that open replacement.

**Verification.** Author-recorded, tier 0. No independent examination or
Lean proof is claimed. The [proof](_proof.md) gives the mathematical
argument. The finite inputs and checks are retained in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the shared exact evidence]]. From the repository
root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`.
The executable checks supplement the argument; they do not construct an
infinite positive ordinary source.
