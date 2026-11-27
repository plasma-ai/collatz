---
name: theory/g0_cycles/L2485_cyclic_torsion_quotient
desc: >-
  L2485: a finite torsion order realizes the full closure denominator at arbitrary count pairs.
tags: []
sources: []
id: L2485
statement: >-
  For a positive label word of length K and sum E, let D=2^E-3^K,
  g=gcd(K,E), k=K/g, e=E/g, and choose integers u,v with ue+vk=1.
  Set T=Z[z,t]/(z^g-1,t^k-2z^(-u)) and A=t^e-3z^v. Then T is
  free of rank K and |det multiplication by A|=|D|. Evaluation at
  eta=2^e 3^(-k), tau=3^u 2^v modulo D induces T/(A)=Z/(D).
  With S_j the word prefixes, kS_j-ej=r_j+kh_j, 0<=r_j<k,
  h_min=min h_j, and P=sum_j 2^(h_j-h_min)t^r_j z^((j+u r_j)/k),
  one has P(tau,eta)=2^(-h_min)3^(1-K)N modulo D, where
  N=sum_j 3^(K-1-j)2^S_j. In particular D divides N exactly when
  P belongs to the principal ideal (A) in T.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2485_cyclic_torsion_quotient

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2485_cyclic_torsion_quotient/_proof|_proof]]: Argument for L2485, with its hypotheses and limitations explicit.

***

The [proof](_proof.md) keeps the full denominator at noncoprime
counts. Negative z powers are interpreted using z^g=1, and all modular
powers of two and three are units. **Standing:** author-recorded, tier 0.

When g=1 the order is the Eisenstein order Z[t]/(t^K-2). When g>1 it
has several rational components, and [[theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing/_index|L2492]] refutes nonvanishing of
its norm even for a primitive positive word. Ideal membership therefore
cannot be replaced by a nonzero global norm without an additional argument.

## Roadmap

The quotient and evaluation formula are proved. The
[[research/g0_cycles/shared_integer_values/cyclic_norms/neutral_coordinates|neutral-coordinate analysis]] gives the
coprime norm bounds and their failures. [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] supplies a different
nonvanishing construction for every count pair.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
