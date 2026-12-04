---
name: theory/models_computation/source_elimination/L10036_negative_cycle_defect_height
desc: "Negative-cycle defect height and complete additive-center exclusion."
tags: []
sources: []
id: "L10036"
statement: "Let S(x)=(3x-1)/2 on odd x and x/2 on even x, extended natively to rationals with odd denominator by numerator parity. Put sigma(5)=1,sigma(7)=2,sigma(10)=3. If a positive integer L reaches the cycle {5,7,10}, its invariant defect D(L)=3b-2t-sigma(S^t(L)) satisfies D(L)<=-1 and L^3<1000*3^(-D(L)). If a positive reduced rational a/3^p, p>=1, reaches that cycle with total defect D>=0, then a/3^p<10+2^floor((p-1)/2). For c=(17*2^30-5*3^23)/3^23 and every integer delta>=1, the native 3x+1 rational center c-delta does not reach {-5,-7,-10} with nonnegative defect. Consequently, if M>=34 and n=2^M/3^23+c and n-delta are positive integers, their native affine iterates relative to P0=2^M/3^23 cannot have both equal homogeneous coefficients and equal centers at any pair of clocks at most M. This does not exclude later or unequal-affine literal meetings."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:49:27Z
---

# theory/models_computation/source_elimination/L10036_negative_cycle_defect_height

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10036_negative_cycle_defect_height/_proof|_proof]]: Negative-cycle defect height and complete additive-center exclusion.

***

Let S(x)=(3x-1)/2 on odd x and x/2 on even x, extended natively to rationals with odd denominator by numerator parity. Put sigma(5)=1,sigma(7)=2,sigma(10)=3. If a positive integer L reaches the cycle {5,7,10}, its invariant defect D(L)=3b-2t-sigma(S^t(L)) satisfies D(L)<=-1 and L^3<1000*3^(-D(L)). If a positive reduced rational a/3^p, p>=1, reaches that cycle with total defect D>=0, then a/3^p<10+2^floor((p-1)/2). For c=(17*2^30-5*3^23)/3^23 and every integer delta>=1, the native 3x+1 rational center c-delta does not reach {-5,-7,-10} with nonnegative defect. Consequently, if M>=34 and n=2^M/3^23+c and n-delta are positive integers, their native affine iterates relative to P0=2^M/3^23 cannot have both equal homogeneous coefficients and equal centers at any pair of clocks at most M. This does not exclude later or unequal-affine literal meetings.

The [_proof](_proof.md) gives the argument. Standing is author-recorded, tier 0; no independent verification or kernel construction is claimed.

**Research use.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/_index|Native transfer and selection]] explains how this result changes the local selector and what remains open.

## How to verify

Read the proof and run the shared exact checks from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/main.py
```

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/native_transfer/evidence/_index|The evidence contract]] distinguishes complete finite reductions and retained witness checks from the universal prose arguments.

## Roadmap

The stated local result is closed at author scope. Universal original-price payment remains open in the linked research sketch.
