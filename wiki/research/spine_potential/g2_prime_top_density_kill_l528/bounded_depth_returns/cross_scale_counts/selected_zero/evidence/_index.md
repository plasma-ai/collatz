---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence
title: "Evidence for selected-zero matching counts"
desc: |
  Complete CRT reconstruction, literal triples, fixed phase assignments
  and native controls check the finite scope of the selected-zero route.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T15:02:25Z
---

# Evidence for selected-zero matching counts

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/main.py|main.py]]: ...

***

This entry point checks the finite statements in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/finite_guards|the guarded-witness account]]
and the algebra supporting
[[theory/g2_divergence/L4962_p5_selected_zero_consumer/_index|L4962's conditional consumer]]
and
[[theory/g2_divergence/L4964_p5_selected_inverse_transport/_index|L4964's inverse transport]].
It does not verify the open uniform estimate L4963, P5 exclusion,
unrestricted H2, or L528. Passing is author evidence, not an independent
review or a change of tier.

## Reproduce

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/main.py
```

The full check uses one thread, Python integers and rational fractions,
and no random search or network. It ordinarily takes under two minutes
and less than 4 GiB. It writes no files. Inputs are resolved from the
entry point's location, not the current directory. The standard
`--quick` option reduces the band cap to 31 and omits the full mixed
grid; it prints that reduced coverage and does not certify the full
range. Checks remain active under `python -O`.

## Inputs and exact checks

The canonical
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/_index|affine-cylinder generator]]
is loaded by path. It enumerates complete first-crossing words, lifts
their exact CRT cylinders to ordinary band integers and retains
positive endpoints and terminal depths. It is the only mathematical
implementation dependency outside this evidence folder. The checker
uses the repository's `Checker` and `evidence_parser` reporting helpers.

The full entry point performs seven check groups:

1. Weighted matching polynomials against literal triples on small
   graphs; zero and native controls; finite affine and interval tests.
2. Original future and past sets through band 60, their K_b+1 and K_b+2
   filters, all 764 nonempty pure ternary cells, their one-, two- and
   three-digit tests, and the finite empty 2K_b and 3b past comparisons.
3. All 1480 nonempty mixed cells through B=54 and the adaptive
   zero-allowance path test at every B. The fourteen-edge local
   failure is checked by literal ordered-triple enumeration.
4. Thirteen specified past-digit permutations. The actual polynomials
   and all three common-digit children are reconstructed; every
   altered value stays in its band with its current depth, and the
   recorded full-past failures are retested.
5. The three inverse-transport graphs, with 14,390,2700 edges,
   including full original memberships, transformed budgets and
   intervals, role-wise injectivity, normalized quotients and
   original-family closure failures.
6. The 34-edge extended-past witness. Every original and extended
   membership and every literal triple count is recomputed, including
   the q=3,9,27 polynomial coefficients.
7. The original nonzero band-40 control and the band-46 double collision.

The retained `assets/models.json` contains mathematical witnesses and
expected finite results: the thirteen phase assignments, their actual
and altered counts, transport graphs and budgets, the two small edge
lists, cell counts, and block summaries. The entry point reconstructs
the complete cylinders and checks these inputs; it does not treat a
cached success record as evidence. Phase assignments witness achieved
relaxations, not global maxima of the relaxed optimization problem.

The [scope account](../scope_limits.md) gives the exact qualifications
on the Fourier, telescoping, finite affine and spread controls. No
independent-residue law, sampled orbit census, asymptotic extrapolation,
or imported fixed-ratio spread theorem is used.
