---
name: theory/models_computation/source_elimination/L12341_positive_center_preimage_limit
title: "Positive-center preimage limit at an actual cut"
desc: "All positive-center preimage parameters fail to pay two fixed ordinary originals at their first actual cut, with a guarded positive control."
tags: []
sources: []
id: L12341
statement: >-
  For j=25 or
  j=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
  define N=181549864782+188286357654*j and
  R=(2^(N+36)-452462283127)/3^23+1. At the actual shifted first
  cut Hs=3R/2, no native inverse word E^b O (EO)^v O^w with even
  b>=2 and v,w>=0 has endpoint Q<R. The inverse letters are
  E(H)=2H-1 and O(H)=2H/3, read in written order with the complete
  integer divisor at each O. Every final O normalization in this
  language is included.
status: proved
tier: 0
depends_on: [L11642]
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:35Z
---

# Positive-center preimage limit at an actual cut

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12341_positive_center_preimage_limit/_proof|_proof]]: All positive-center preimage parameters fail to pay two fixed ordinary originals at their first actual cut, with a guarded positive control.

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


## Scope

The cut is the source's actual first cut. All b,v,w are quantified.
No other actual cut or incoming language is excluded. At j156 the same
family with b2,v1,w5 pays, in agreement with
[[theory/models_computation/source_elimination/L12339_four_even_payment_guards/_index|the second four-even guard]].

## Roadmap

The [complete proof](_proof.md) has author standing, tier0; no open
proof obligation is asserted inside its scope. The universal supplier
remains open in [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the complete target sketch]].
No independent verification, keystone grade or Collatz conclusion is claimed.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|The shared evidence specifies the source, cutoff certificates and positive/control fixtures]].
The finite tests use the proved height bounds; generated output is not
an input to the check.
