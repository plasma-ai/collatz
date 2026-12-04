---
name: theory/models_computation/source_elimination/L10055_signed_binary_survivors
desc: "Exact signed coordinates for the two-block survivor, positive finite lifts and a repetition bound that leaves infinite integer survival open."
tags: []
sources: []
id: L10055
statement: "Put p=243, q=128 and M(256j+delta)=486j+delta for integers j and delta in {-1,1}. The stopped map v -> ceil(243v/128) on v modulo 128 in {18,87} is conjugate, by sigma=230v+213, to M restricted to invariant class 213 modulo 230. An unbounded positive integer M orbit exists in some class if and only if there is a real xi>0 with ||xi*(243/128)^n||<1/243 for every n>=0. Every finite switch word has arbitrarily large positive integral lifts in class 213. For any infinite positive M orbit other than 1, write sigma_n=256j_n+delta_n and let s_n indicate a sign switch. Repeated length-m switch windows at i<k satisfy 128^m | j_k-delta_k*delta_i*j_i and 128^m <= j_k-delta_k*delta_i*j_i < 2*(j_0+1/115)*(243/128)^k. Its unsigned switch complexity therefore has liminf P(s,m)/m >= log(128)/log(243/128)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10055_signed_binary_survivors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10055_signed_binary_survivors/_proof|_proof]]: Exact signed coordinates for the two-block survivor, positive finite lifts and a repetition bound that leaves infinite integer survival open.

***

The [proof](_proof.md) gives both directions of the nearest-integer
correspondence, including zero-error and positivity cases. It also proves
native finite realizability and the signed repetition bound. These are
author-recorded statements, tier 0.

The class-213 restriction is the exact integer coordinate used by
[[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_index|the open GE_bin target]].
Excluding positive unbounded M orbits in all classes would imply that target;
no reverse implication between the exclusions is proved. In particular, this
claim proves no infinite positive survivor and excludes no such survivor.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part survivors`.
It checks finite native lifts, exact signed repetition identities and the
counterexample to scalar minimum-height supermultiplicativity. The universal
statements rest on the written proof, not on those finite tests.

## Roadmap

The stated correspondence and bound are proved at author scope. The
[[research/models_computation/native_quotient/_integer_survivors|missing global restriction on one positive integer]]
would have to force a repetition earlier than the displayed bound permits,
or give another all-height exclusion. Local folding and finite integrality
do not provide it.
