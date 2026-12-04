---
name: theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak
desc: "No fixed excursion cap covers cheaper donors at source cut four, even within an actually paid binary re-entry guard."
tags: []
sources: []
id: "L10032"
statement: "For the L5511 family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, and every integer P>=7, infinitely many ordinary j>=0 with j=326211293769454532 modulo 2^117 have this property: if a positive canonical head Q-1 with Q<R reaches T^4(n), some shifted value x+1 on that donor prefix exceeds P*R. The same originals have an actual affordable power-head merger at source clock N+157 and donor clock A+134. One can select an unbounded sequence of such j with A<2^(70P), so any donor to that early cut has peak/R>(log2 A)/70, or no donor to that cut exists. No conclusion about nonpayment at later source cuts or about a source-dependent growing peak allowance is asserted."
status: "proved"
tier: 0
depends_on: ["L5511"]
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak/_proof|_proof]]: No fixed excursion cap covers cheaper donors at source cut four, even within an actually paid binary re-entry guard.

***

For the L5511 family A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5, R=n+1, and every integer P>=7, infinitely many ordinary j>=0 with j=326211293769454532 modulo 2^117 have this property: if a positive canonical head Q-1 with Q<R reaches T^4(n), some shifted value x+1 on that donor prefix exceeds P*R. The same originals have an actual affordable power-head merger at source clock N+157 and donor clock A+134. One can select an unbounded sequence of such j with A<2^(70P), so any donor to that early cut has peak/R>(log2 A)/70, or no donor to that cut exists. No conclusion about nonpayment at later source cuts or about a source-dependent growing peak allowance is asserted.

The [proof](_proof.md) is author-recorded, tier 0. There is no independent
adversarial verification and no claim to a proof of the Collatz conjecture.

**Dependency roles.** L5511 supplies the positive integral original family and its native terminal clock. The comparison-orbit proof, valuation guards, quantitative construction and finite native re-entry replay are supplied here.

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
