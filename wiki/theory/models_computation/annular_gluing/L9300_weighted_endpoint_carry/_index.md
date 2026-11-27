---
name: theory/models_computation/annular_gluing/L9300_weighted_endpoint_carry
title: "Weighted carry at a finite first descent"
desc: "An open endpoint-dependent carry bound that repairs false constant and one-drop caps."
tags: []
sources: []
id: L9300
statement: "For every positive odd integer p>1 with a finite first descent at time sigma to q<p under the odd 3n+1 map, the normalized carry E_sigma=C_sigma/3^sigma satisfies E_sigma<=2(p-q)-1."
status: open
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# Weighted carry at a finite first descent

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9300_weighted_endpoint_carry/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

This is WC. It is restricted to finite first descents, so it says nothing
about an original with no smaller iterate. With d=p-q>=2, WC gives

    p^3-(p+E_sigma)q^2
      >=p^2+d[(p-d)(3d-2)+d(d-1)]>p^2.

Together with sigma<=p it therefore implies the
[[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|finite cubic price CP]].
The duration assertion is separate and fails at p=27 and 31; their
actual CP still holds. WC is not classified as a weaker keystone for C.

The [[theory/models_computation/annular_gluing/L9299_five_run_price/_index|five-run theorem]]
proves WC on its restricted unbounded class. The exact native scan finds
no failure among all 8388607 odd originals 3<=p<2^24. Its maximum
E_sigma/(p-q) occurs at 63 to 61 and equals
48215861999407177/33354363399333138. The only sigma>p cases in
that range are (27,37) and (31,35).

The stronger bound E_sigma<=p-q is false on that 63-to-61 excursion.
The fixed bound E_sigma<3 fails at 71 to 61, and E_sigma<7 fails on
the native word (1^6 5)^10 2^3. These exact witnesses and the rational
failure of WC are retained in the structured-payment analysis and code.
For a complete fixed word with alpha=3^t, b=2^A, carry C and
Delta=b-alpha>0, the missing least-source inequality is

    C/alpha <=2(Delta*p-C)/b-1.

It is upward closed on compatible positive lifts of this same word.
No bound for its least positive integer source, uniformly over arbitrary
alternating words, has been established.


## Standing and verification

Open. The retained finite tests do not settle the quantified statement; no tier is assigned.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9300_weighted_endpoint_carry/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] states the missing native-source input and the tested repairs. Arbitrary censored paths remain a separate obligation.
