---
name: theory/models_computation/source_elimination/L12432_whole_excursion_inverse_limits
title: "Two inverse-language limits over a whole excursion"
desc: "Native least-exponent cutoffs exclude two incoming languages at every OOE-block cut in a fixed actual excursion, with the original price retained."
tags: []
sources: []
id: L12432
statement: >-
  For j=25 or
  j=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
  put N=181549864782+188286357654*j,
  R=(2^(N+36)-452462283127)/3^23+1 and
  H_t=2^(N+2-3t)*3^(2t)-4. For every integer 0<=t<=N/3,
  no native inverse E^b O^q at H_t, b,q>=0, has endpoint Q<R.
  For every integer 1<=t<=N/3, no native inverse EO E^c O^q
  at H_t, c,q>=0, has endpoint Q<R. The letters E(H)=2H-1 and
  O(H)=2H/3 are read in written order and require their full integer
  divisors. The physical H_t-1 is the actual source value at clock34+3t.
status: proved
tier: 0
depends_on: [L11642]
created: 2026-10-29T10:33:00Z
updated: 2026-10-29T10:41:35Z
---

# Two inverse-language limits over a whole excursion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12432_whole_excursion_inverse_limits/_proof|_proof]]: Native least-exponent cutoffs exclude two incoming languages at every OOE-block cut in a fixed actual excursion, with the original price retained.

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


## Roadmap

The [complete proof](_proof.md) first excludes words that do not cross the
scaling reserve, then bounds all remaining actual cuts and odd counts by
monotone least-exponent certificates. It keeps the unchanged original price.
The result is author-recorded tier0, with no asserted open proof obligation
inside these two languages. It supplies no independent tier, strictly
weaker keystone or Collatz conclusion.

The remaining universal merger supplier is open in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the complete target sketch]].
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_templates|relational repair test]]
explains why one alternative native merger fails its binary-reserve guard.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|The shared evidence reconstructs the two cutoff families and every remaining candidate price]].
No cached output is an input. The unbounded conclusion also uses the
written reserve, positivity and height bounds.
