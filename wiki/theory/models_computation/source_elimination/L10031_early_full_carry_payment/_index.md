---
name: theory/models_computation/source_elimination/L10031_early_full_carry_payment
desc: "A cheaper full-carry entrance at original clock four, with the full normalization and excursion retained."
tags: []
sources: []
id: "L10031"
statement: "Let j>=0, A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5 and R=n+1. Set J=79740531530516, M=3^31 and C=1058673301032856. Whenever j=J modulo M, W=(2^50*R-C)/3^32 is a positive even integer. With r=v3(W) and Q=W*(2/3)^r, Q is positive, even, prime to 3 and below R, and T^4(n)=T^(54+r)(Q-1). The inverse path before normalization has maximum shifted value (8192R-1919)/9. For j=326211293769454532 one has r=0, so the actual meeting clocks are 4 and 54."
status: "proved"
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10031_early_full_carry_payment

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10031_early_full_carry_payment/_proof|_proof]]: A cheaper full-carry entrance at original clock four, with the full normalization and excursion retained.

***

Let j>=0, A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5 and R=n+1. Set J=79740531530516, M=3^31 and C=1058673301032856. Whenever j=J modulo M, W=(2^50*R-C)/3^32 is a positive even integer. With r=v3(W) and Q=W*(2/3)^r, Q is positive, even, prime to 3 and below R, and T^4(n)=T^(54+r)(Q-1). The inverse path before normalization has maximum shifted value (8192R-1919)/9. For j=326211293769454532 one has r=0, so the actual meeting clocks are 4 and 54.

The [proof](_proof.md) is author-recorded, tier 0. There is no independent
adversarial verification and no claim to a proof of the Collatz conjecture.

**Dependency roles.** L5511 supplies the positive canonical family and its original/terminal clocks. The new inverse word, integral guard, price, excursion and complete normalization are proved here.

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
