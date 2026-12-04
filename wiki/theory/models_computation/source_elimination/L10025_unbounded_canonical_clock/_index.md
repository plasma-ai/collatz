---
name: theory/models_computation/source_elimination/L10025_unbounded_canonical_clock
desc: "Canonical normalization is unbounded even on one fixed paid binary guard."
tags: []
sources: []
id: "L10025"
statement: "For j>=0 let A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, h=n/3-2 and r=v3(h+1). On j=68 modulo 2^27, the canonical head Q_h-1, Q_h=(h+1)*(2/3)^r<R, meets n at respective clocks N+67+r and N+67. The donor has A+40+r odd letters, hence excess 24+r relative to A plus the source terminal odd count 16. For every integer m>=1 there is an ordinary j>=0 in this same guard with r>=m. Thus this particular paid entrance has no uniform bound on its full canonical excess. For distinct j,jprime, v3((h_j+1)-(h_jprime+1))=v3(j-jprime)."
status: "proved"
tier: 0
depends_on: ["L10021"]
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10025_unbounded_canonical_clock

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10025_unbounded_canonical_clock/_proof|_proof]]: Canonical normalization is unbounded even on one fixed paid binary guard.

***

For j>=0 let A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, h=n/3-2 and r=v3(h+1). On j=68 modulo 2^27, the canonical head Q_h-1, Q_h=(h+1)*(2/3)^r<R, meets n at respective clocks N+67+r and N+67. The donor has A+40+r odd letters, hence excess 24+r relative to A plus the source terminal odd count 16. For every integer m>=1 there is an ordinary j>=0 in this same guard with r>=m. Thus this particular paid entrance has no uniform bound on its full canonical excess. For distinct j,jprime, v3((h_j+1)-(h_jprime+1))=v3(j-jprime).

The [proof](_proof.md) is author-recorded,
tier 0. There is no independent adversarial verification. This does not exclude a different entrance with smaller excess.

**Dependency role.** [[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021 supplies the native entrance and the full binary meeting guard]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/_index|shared exact evidence]] states the finite domains,
required inputs and the distinction between computation and uniform proof.

## Roadmap

The stated claim is proved at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|Pointwise original-priced selection]] remains open.
