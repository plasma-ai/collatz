---
name: theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound
title: "All incoming words before a recharge exit exhausts its ternary reserve are too large"
desc: "A signed phase bound and a separate affine-carry estimate exclude every smaller head with at most 7r+1 odd letters at a specified native exit."
tags: []
sources: []
id: L8233
statement: >-
  For T(n)=n/2 on even positive integers and (3n+1)/2 on odd positive integers, let r>=1 and w>0 be odd integers with 2^(11r+3)w=47 mod 9. Put K=7r+1, n=(2^(11r+3)w-47)/3 and z=3^K w-17. The native word OOE(OOOOEOOOEEE)^r sends n to z. Every positive h whose native word reaches z using at most K odd letters satisfies h>n, with no restriction on its even letters. The endpoint z and the odd-letter restriction are essential; later endpoints and longer incoming odd work are not excluded.
status: proved
tier: 0
depends_on: [L8232]
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# All incoming words before a recharge exit exhausts its ternary reserve are too large

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_proof|_proof]]: Proof of L8233, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Dependency roles.** [[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_index|L8232 supplies the signed inverse phase inequality]].

**Scope.** The conclusion prices the entire affine value, not only its leading coefficient. It is confined to this fixed meeting point and does not exclude arbitrary asynchronous induction.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
