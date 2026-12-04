---
name: theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance
desc: "A closed uncountable set avoiding four nonidentity germ shapes, with identity entrances and ordinary integers kept separate."
tags: []
sources: []
id: "L10030"
statement: "There is a closed uncountable set of Y in 9+16*Z_2 such that the synchronous native shortcut iterates of Y-10 and 3^d*Y-c never have identical affine expressions in Y at any equal relative clock, for every integer d and c in {1,5,7,10}, except the identity germ (d,c)=(0,10). No finite union of clopen guards, each certifying a finite-clock formal merger with one of these nonidentity germs, covers every ordinary nonnegative j under Y=3^(121033243190+125524238436*j). This does not assert an ordinary positive infinite survivor, exclusion of unequal-clock meetings, or exclusion of a cheaper entrance to the identity germ."
status: "proved"
tier: 0
depends_on: ["L10026"]
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10030_nonidentity_germ_avoidance/_proof|_proof]]: A closed uncountable set avoiding four nonidentity germ shapes, with identity entrances and ordinary integers kept separate.

***

There is a closed uncountable set of Y in 9+16*Z_2 such that the synchronous native shortcut iterates of Y-10 and 3^d*Y-c never have identical affine expressions in Y at any equal relative clock, for every integer d and c in {1,5,7,10}, except the identity germ (d,c)=(0,10). No finite union of clopen guards, each certifying a finite-clock formal merger with one of these nonidentity germs, covers every ordinary nonnegative j under Y=3^(121033243190+125524238436*j). This does not assert an ordinary positive infinite survivor, exclusion of unequal-clock meetings, or exclusion of a cheaper entrance to the identity germ.

The [proof](_proof.md) is author-recorded, tier 0. There is no independent
adversarial verification and no claim to a proof of the Collatz conjecture.

**Dependency roles.** The avoidance and finite-cover arguments are proved directly. L10026 is used only for the explicit positive paid lift showing why the identity exception cannot be discarded.

## How to verify

Read the argument and run the shared exact evidence:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/evidence/_index|evidence description]] states the exact finite
domains and separates the tests from the uniform proof.

## Roadmap

The stated claim is proved at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/_index|Pointwise original-priced selection]] remains open.
