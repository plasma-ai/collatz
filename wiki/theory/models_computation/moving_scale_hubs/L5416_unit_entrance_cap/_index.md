---
name: theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap
title: "Removing chain multiplicities from the entrance-pair problem"
desc: "A global excess-mass bound reduces selected energy to pairs of distinct lower entrances, with a direct boxed predecessor floor on those pairs."
id: "L5416"
statement: "For dyadic A>=4 use L5413's selected first-boundary weights w_A, complete future selector pi_A, and energy U(A). Set N=3A/4, k=floor(log_3 N), alpha=log_3 4, S_A^-={b<A/2:w_A(b)>0}, g_a^-=#{b in S_A^-:pi_A(b)=a}, and J(A)=sum_(a>=2A)(g_a^-)^2. Then J(A)<=U(A)<=2k^2(J(A)+3A)+8N^alpha. If b=2 mod 3 reaches 4A and X=(A/2-1)/2^40>=64b, then J(A)+J(2A)>=c^2(X/b)^(41/32)/(2*9330^2*(2+floor(log_2 X))^2), with c=236623599/222935164968095780060."
status: "proved"
tier: 0
lean: Collatz.L5416.claim
depends_on: ["L5400", "L5405", "L5412", "L5413", "L5414"]
created: "2026-10-26T20:59:22Z"
updated: 2026-11-23T20:33:20Z
---

# Removing chain multiplicities from the entrance-pair problem

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_proof|_proof]]: Exact argument, quantifiers, and limitations for the claim.

***

The set \(S_A^-\) contains actual distinct integers in \([A/4,A/2)\).
Its weight is one per boundary value; \(J\) counts ordered pairs, including
the diagonal. The cap inequality is the bridge back to the multiplicities
of original selected starts. The complete upper-exit condition is retained.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|The annular chain theorem]]
supplies the inverse-core bound and the exact weights.
[[theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_index|The supported-entrance construction]]
places boxed predecessors in this actual lower support.
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|The boxed floor]]
supplies their distinct integer count at its retained author standing.

For one fixed unbounded orbit the displayed lower bound is
\(c_b A^{41/32}/(\log A)^2\) at every sufficiently large adjacent
dyadic pair. Thus a cofinal adjacent-pair upper bound of smaller order
would prove boundedness. The concrete
[[theory/models_computation/moving_scale_hubs/L5422_unit_entrance_pair_bound/_index|unit-pair power estimate]]
remains open.

The excess above the cap is paid globally before following future labels.
No operator norm over arbitrary replacement weights is used.

**Standing.** Author-recorded, tier 0. The proof is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L5416.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
proof uses the Lean proofs of L5400, L5405, L5412, L5413 and L5414. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.

## How to verify

The proof is in [_proof.md](_proof.md). The
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
recomputes the finite witnesses and exact arithmetic. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

The computations do not establish an asymptotic upper bound or an independent
verification tier.

## Roadmap

No mathematical obligation remains in the stated reduction. It is
author-recorded, tier 0; independent verification is not claimed.
