---
name: theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier
title: "The annular transport needs its actual input"
desc: "Finite Mersenne excursions and the boxed floor force polynomial squared operator norms even on the positive first-dip support."
id: L5414
statement: "Use w_A and ell_(2A) from L5413. Let I_A={b<A/2:w_A(b)>0, ell_(2A)(b)>=2A}, and let P_A send a real vector z on I_A to the upper-exit vector (P_A z)(a)=sum_(b in I_A, ell_(2A)(b)=a) z(b). Put G(A)=||P_A||_(2 to 2)^2, theta=41/64, sigma=log_3 2 and nu=theta(1-sigma). There are c>0 and dyadic heights A_t tending to infinity such that max(G(A_t),G(2A_t))>=c A_t^nu/log A_t. Consequently G(A)<=C A^delta eventually at all dyadic heights is false for every delta<nu and finite C. In particular no such arbitrary-input bound can supply the energy-loss exponent delta<41/32-log_3 4 required by the annular estimate."
status: proved
tier: 0
lean: Collatz.L5414.claim
depends_on: ["L5400", "L5405", "L5412", "L5413"]
created: 2026-10-26T18:54:43Z
updated: 2026-11-23T20:33:20Z
---

# The annular transport needs its actual input

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_proof|_proof]]: Mersenne excursions force large supported low-boundary fibres without assuming divergence.

***

The witness orbits make an explicitly finite excursion. No divergent
orbit, density transfer, or random inverse tree is assumed.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|The boxed floor]]
counts ordinary predecessors uniformly in its root.
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|The finite inverse construction]]
puts them into positive first-dip support at one of two heights.
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|The annular partition]]
defines the operator and the exponent budget.

This refutes a bound for **every** input vector, even restricted to
the actual positive support. It does not refute a small amplification
for the particular vector \(w_A\), or an upper bound for \(V_A\).
The large operator norm may be concentrated on a small part of that
vector's total mass.

**Standing.** Author-recorded, tier 0. The proof is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L5414.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
proof uses the Lean proofs of L5400, L5405, L5412 and L5413. No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration
are retained, so the tier stays as recorded. No independent review is
claimed.

## How to verify

Check the finite Mersenne excursion, the construction into a supported
lower boundary value, and the fibre formula for the operator norm. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
checks actual support and routing on small graphs and explicit large
integer paths. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The [[research/models_computation/moving_scale_hubs/_index|remaining estimate]]
must use the actual first-dip weights and their common future labels.
The arbitrary-input operator shortcut is unavailable.
