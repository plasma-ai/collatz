---
name: theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance
title: "Complete entrance-pair distance and integer spacing"
desc: "Exact cut and first-meeting formulas retain both incoming paths, and integer spacing bounds pairs with small weighted distance."
id: "L5418"
statement: "Use the lower support S_A^- and J(A) of L5416, retaining only endpoints with an upper exit. Put H=2A, K=log_2 H, and let N_s count those surviving endpoints. Compress each path to odd vertices, stopping before the first ordinary upper exit. For same-exit endpoints b,c let d_A(b,c) sum omega(v)=2^(-floor(log_2 v)) over the two odd prefixes before their first common odd vertex, and let Z(A) be the sum over ordered same-exit pairs. If h(v) counts these sources reaching v and g(v) counts all sources with v's upper label, then Z=2 sum_v omega(v)h(v)(g(v)-h(v))<=(K+1)(J-N_s)/2. For 0<eta<=1/4, J<=(3A/4)(1+4A eta)(1+2A eta)+Z/eta. Consequently J<=(25/4)A(1+Z)^(2/3)."
status: "proved"
tier: 0
lean: Collatz.L5418.claim
depends_on: ["L5405", "L5412", "L5413", "L5416"]
created: "2026-10-26T20:59:22Z"
updated: 2026-11-24T18:27:42Z
---

# Complete entrance-pair distance and integer spacing

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_proof|_proof]]: Exact argument, quantifiers, and limitations for the claim.

***

The distance charges the two incoming paths before their first meeting.
The common suffix costs zero. Source-ancestry pairs, for which one incoming
path is empty, are included. There is no depth cutoff or unresolved tail.

**Dependency role.**
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|The unit-entrance reduction]]
provides the exact source set in a factor-two integer band and its complete
future labels. The distance identities and spacing proof do not require
any predecessor-floor exponent.

An equivalent first-meeting formula retains accumulated incoming length;
the proof gives it explicitly. Replacing its nonlocal complement \(g-h\)
by an immediate sibling count is false, already at \(A=128\).

The
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|three-branch floor]]
supplies a stronger direct consumer for \(Z\) than the optimized spacing
inequality alone. Its required
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|masked upper estimate]]
is still open.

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

No mathematical obligation remains in the stated reduction.

**Standing.** Author-recorded, tier 0. The proof is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L5418.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
proof uses the Lean proofs of L5405, L5412, L5413 and L5416. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. Independent
verification is not claimed.
