---
name: theory/models_computation/source_elimination/L12340_centered_inverse_template_limits
title: "Complete centered inverse-template limits"
desc: "Finite native-lift certificates exclude nine single-center and specified two-center languages at all their exponent parameters on two fixed originals."
tags: []
sources: []
id: L12340
statement: >-
  For each j in {25,1459496671757834122103436258709470307111638647474261862182822545006511862668855}, let
  N=181549864782+188286357654*j, R=(2^(N+36)-452462283127)/3^23+1
  and H0=2^(N+2)-4. No native inverse word from H0 in any of the
  following languages has endpoint Q<R: (i) O^4 E^(b+1) C^k O^r,
  b,r>=0,k>=1, for any of the nine centered words in the table below;
  (ii) O^4 E^(b+1) C1^k C2^l O^r, b,r>=0,k,l>=1,
  for the two different orders of C_A=EOO and C_B=EEEOOOEOOOO;
  (iii) O^4 E^(b+1) C1^k E^c C2^l O^r, b,r>=0,k,l>=1,
  c in {1,2}, for any ordered pair from {C_A,C_B}, including equal pairs.
  Native E(H)=2H-1 and O(H)=2H/3 require their full integer divisors.
status: proved
tier: 0
depends_on: ["L11642"]
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:35Z
---

# Complete centered inverse-template limits

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_proof|_proof]]: Finite native-lift certificates exclude nine single-center and specified two-center languages at all their exponent parameters on two fixed originals.

***

## Conventions and fixed originals

Use T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Shifted
inverse letters are E(H)=2H-1 and O(H)=2H/3, read in written order.
Native means every division gives an integer with physical state H-1>0.
A canonical rank is positive, even and not divisible by3. Payment always
means Q<R against the unchanged original.

For j in {25,j_star}, define

    j_star=j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    D=3^23=94143178827, C0=452462283127,
    N=181549864782+188286357654*j,
    n=(2^(N+36)-C0)/D, R=n+1,
    H0=2^(N+2)-4, B=(2^(N+7)-209)/81.

These ordinary sources and the actual entrance are established in
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642]].
They satisfy 2^(N-3)<R<2^N, R=12 modulo16, R=1 modulo3,
B=24 modulo27 and 2R<B<2^(N+1). The direct native inverse entry
O^4 E at H0 equals B. The original source reaches H0-1 at clock34.
The exact shared input is
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.

## Center table

| h | inverse C | rho |
| --- | --- | --- |
| -4 | EOO | 8/9 |
| -6 | OEO | 8/9 |
| -16 | EEEOOOEOOOO | 2048/2187 |
| -24 | OEEEOOOEOOO | 2048/2187 |
| -36 | OOEEEOOOEOO | 2048/2187 |
| -54 | OOOEEEOOOEO | 2048/2187 |
| -40 | EOOOOEEEOOO | 2048/2187 |
| -60 | OEOOOOEEEOO | 2048/2187 |
| -90 | OOEOOOOEEEO | 2048/2187 |


The formula for each row is F_C(X)=h+rho*(X-h). The quantified
languages include every final O normalization, every cycle repetition
count and every entrance E exponent. No arbitrary larger inner E run,
other entry or additional switch is covered.

## Roadmap

The [complete argument](_proof.md) has author standing, tier 0; its
quantified scope has no asserted open proof obligation. The universal
original-priced merger selector remains open in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the complete target sketch]].
No independent verification, keystone grade or Collatz conclusion is claimed.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|The shared evidence specifies the exact inputs, finite cutoff certificates and control checks]].
Its generated output is not an input to the check. The finite tests use the
bounds proved in the text and do not turn an arbitrary bounded search
into an unbounded exclusion.
