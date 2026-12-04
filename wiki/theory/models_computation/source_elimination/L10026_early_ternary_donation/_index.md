---
name: theory/models_computation/source_elimination/L10026_early_ternary_donation
desc: "A native four-step merger with an exact ternary discount, including j=25 modulo 27 in the prescribed family."
tags: []
sources: []
id: "L10026"
statement: "For every positive n=27 modulo 48 put R=n+1, m=8n/3+1, r=v3(m+1) and Q=(m+1)*(2/3)^r. Then Q is a positive even integer prime to 3, T^4(n)=T^(7+r)(Q-1)=(27n+23)/16, and Q<R if and only if r>=3, equivalently n=1275 modulo 1296. On that guard Q<64R/81. For the prescribed family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, j>=0, all n satisfy n=27 modulo 48, and this donor is cheaper than R if and only if j=25 modulo 27. Its canonical head reaches 3^A-10 at clock N+39+r with A+24+r odd letters; the original reaches that chart at N+36 with A+23 odd letters."
status: "proved"
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10026_early_ternary_donation

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10026_early_ternary_donation/_proof|_proof]]: A native four-step merger with an exact ternary discount, including j=25 modulo 27 in the prescribed family.

***

For every positive n=27 modulo 48 put R=n+1, m=8n/3+1, r=v3(m+1) and Q=(m+1)*(2/3)^r. Then Q is a positive even integer prime to 3, T^4(n)=T^(7+r)(Q-1)=(27n+23)/16, and Q<R if and only if r>=3, equivalently n=1275 modulo 1296. On that guard Q<64R/81. For the prescribed family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, j>=0, all n satisfy n=27 modulo 48, and this donor is cheaper than R if and only if j=25 modulo 27. Its canonical head reaches 3^A-10 at clock N+39+r with A+24+r odd letters; the original reaches that chart at N+36 with A+23 odd letters.

The [proof](_proof.md) is author-recorded,
tier 0. There is no independent adversarial verification. The conclusion is an induction leaf on its exact guard, not universal payment.

**Dependency role.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the prescribed positive originals and their native chart entry]].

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
