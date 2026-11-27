---
name: theory/models_computation/annular_gluing/L9299_five_run_price
title: "Cubic payment for five expanding runs and a falling tail"
desc: "An infinite-parameter source cutoff and exact coefficient elimination prove weighted carry and cubic price on the five-run class."
tags: []
sources: []
id: L9299
statement: "Let p>1 be a positive odd integer whose native odd 3n+1 orbit has an initial body consisting of at most five runs w_j^k_j, where w_j=1^(ell_j-1),b_j, ell_j>=2, b_j>=2, k_j>=1, and 2^(ell_j-1+b_j)<3^ell_j. If the following steps have valuations >=2 until first descent, that descent is finite and, writing its time sigma, endpoint q and normalized carry E_sigma=C_sigma/3^sigma, both E_sigma<=2(p-q)-1 and p^3-(2^A_sigma/3^sigma)*q^3>=p*sigma hold."
status: proved
tier: 0
depends_on: ["L9290", "L9297", "L9298", "L9288"]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# Cubic payment for five expanding runs and a falling tail

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9299_five_run_price/_proof|_proof]]: A logarithmic source clock, original-weighted carry packing, and exact coefficient elimination pay the whole restricted excursion.

[[theory/models_computation/annular_gluing/L9299_five_run_price/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

The burst lengths, repetitions, exit valuations and falling-tail valuations
are unbounded. The body may be empty. The following-tail hypothesis means
no valuation-1 step occurs between the end of the body and its first descent;
if no descent were to occur, all later valuations would be >=2.
The falling-tail contraction itself forces descent.

**Dependency roles.** [[theory/models_computation/annular_gluing/L9297_burst_source_clock/_index|L9297 bounds native run lengths and duration]]; [[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_index|L9298 supplies the actual carry bounds and the small-source packing improvement]]; [[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290 supplies CP for all native originals below 2^20]]. The additional native WC check below 2^20 is retained with this claim's entry point.

The [proof](_proof.md) also uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published exponent-133/10 bound]]
to reduce the infinite source range before exact finite coefficient comparison.
The source proof is not rederived here; its recorded rider is unchanged.

The [[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|finite cubic consumer]] pays all internal prefixes and terminal liabilities of each such excursion at the actual inherited scale. Successive qualifying record-low excursions therefore draw from one initial 4m^3 bank. The theorem supplies no coverage of arbitrary excursions or infinite censored paths.


## Standing and verification

Author-recorded proof and exact executable checks, tier 0. No independent review or Lean verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9299_five_run_price/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The stated restricted result is complete at author standing. The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] identifies the open extensions; they are not conclusions of this claim.
