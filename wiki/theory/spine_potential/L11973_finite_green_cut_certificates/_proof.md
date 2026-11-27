---
name: theory/spine_potential/L11973_finite_green_cut_certificates/_proof
desc: "Complete author argument for L11973 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11973_finite_green_cut_certificates/_proof

***

[[theory/spine_potential/L11973_finite_green_cut_certificates/_index|Claim L11973]]. All standing is author tier 0.


All checks run from the research owner's `evidence/main.py`.
The retained inputs are the rational coefficient lists in
`assets/retarded_witnesses.json` and the four files named in
`assets/stopped_witnesses.json`. They are mathematical certificates,
not stored claims of solver success. Every band path, boundary
mass, and finite prefix is reconstructed from its original integer.

## Arithmetic and the complete base

At scale S=2^100, for each factor f_t(x) with o odd inputs compute
r=floor((3^o S^4/2^t)^(1/4)) by integer square roots. Verify
r^4*2^t<=3^o*S^4<(r+1)^4*2^t. Thus r/S and (r+1)/S are rigorous
lower and upper enclosures. Positivity makes all subsequent sums
and rational weighted comparisons monotone in the chosen bounds.

For every original 1<=x<512, follow its actual orbit to 1 and add
the full tail

```text
g(1)=(1+b)/(1-(3/4)^(1/4)),     b=(3/2)^(1/4).
```

The maximal first-hit ages for K=0,...,8 are
0,5,11,13,70,71,75,81,91. Integer-root upper sums give G(K)<70
for every band; the largest bound is about 42.748268 at K=7.
Every type's mass is nonnegative and at most this whole-band bound,
so the base also pays the typed budgets in L11974. The base uses
neither a convergence assumption beyond these explicitly followed
511 integers nor a censored cycle tail.

## Boundary packets

Here are rounded-up decimal descriptions of the exact rational
upper bounds checked against the stated budgets. The checker uses
the rationals, not these decimal approximations.

| Original | K,H | Clock rule | Prefix upper | Complete price upper | Budget | Originals at or above birth band |
|---|---|---|---:|---:|---:|---:|
| beta_K | 9,85 | common per column | 38.097851 | 133.601605 | 400 | 1 |
| beta_K | 12,90 | common per column | 37.277559 | 391.824021 | 400 | 16 |
| beta_K | 9,75 | separate per integer | 36.966817 | 218.274733 | 400 | 11 |
| beta_K | 12,75 | separate per integer | 35.087434 | 261.168346 | 400 | 108 |
| beta_K restricted to R | 9,85 | separate per integer | 11.808768 | 31.470827 | 128 | 1 |
| beta_K restricted to R | 12,75 | separate per integer | 10.835676 | 98.804902 | 128 | 39 |

For the common-clock packets, the coefficient sums are exactly
244433/1000000 and 479177/500000. The boundary maxima are 1367
and 75248, with 26 and 724 originals outside {1,2}. The K=9
references are all J<=7, so that packet plus the finite base gives
an unconditional bound for that one band. The K=12 packet includes
the same band at clock 71 and other references J<=11; it is a
member of the simultaneous earlier-time induction family.

The four stopped packets contain 17,48,12,33 columns. The full
packets have 90 and 1326 originals outside {1,2}, with maximum
states 17860 and 125252. The residual packets have 20 and 384
outside {1,2}, with maximum states 1367 and 125252. References can
come from higher bands; each is charged its full budget 400.
These packets alone do not prove complete bounds for all referenced
bands. They certify the finite boundary, prefix, and price clauses.

For every packet the checker verifies all coefficients are positive,
every reference integer has exactly one clock below H, every
reference prefix upper bound is at most 400, and every boundary
coordinate has original upper mass at most reference lower mass.
For the price it adds the original prefix upper bound to
sum_i a_i(400-reference_prefix_lower). This is a rigorous upper
bound on the full price. A residual source retains coefficient
2^(-K); its quarter-band support is never renormalized.

The witness construction used numerical column selection, but its
optimality and tolerances are not premises. Integer paths and
rational enclosures independently verify the supplied columns.
No all-band construction or prescribed growth law for H is proved.
