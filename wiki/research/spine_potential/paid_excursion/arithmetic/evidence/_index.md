---
name: research/spine_potential/paid_excursion/arithmetic/evidence
desc: "Exact original cofactor trajectories, integer carry systems, rational certificates, bank identities and finite cycle controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:08:13Z
---

# research/spine_potential/paid_excursion/arithmetic/evidence

[[research/spine_potential/paid_excursion/arithmetic/_index|..]]

[[research/spine_potential/paid_excursion/arithmetic/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/arithmetic/evidence/main.py
```

The deterministic checker uses Python integers and fractions, the standard
library and `tools.Checker`. It runs sequentially in less than 1 GiB and
normally takes seconds. The optional `--quick` keeps exactly the same
coverage. Every failed obligation raises or returns a failing exit status
even under `python -O`. No numerical optimizer or compiler is required.
The generated report goes only to ignored `output/results.json`; cached
success output has no evidentiary role.

## Mathematical scope

| Check | Exact scope |
| --- | --- |
| Least-start identity | All 21844 compositions through seven letters of {1,110,111010,111100}, with full carries, least positive starts and literal parity |
| Two-branch admission | Every positive t<2^15, both native words, endpoint condition, disjoint inverse formulas and negative fixed controls |
| Infinite valuation banks | Independent finite sum plus exact tail on 2048 inputs; renormalized sums and A increments on the same domain |
| Bank failures | Eight geometric counterfamilies through s=128, additional legal B futures, incompatible scalar-renormalization edges, quadratic source costs through exponent 128 |
| Atom limits | 25344 exact rational-height inequalities and four CRT isolation examples; these do not replace dominated convergence |
| Original phase controls | Eleven exact finite optima, four original selected-mass cuts, repeated odd cores of source 27, and failing bank edges charged at all eleven originals |
| Future and coding controls | Every legal t<=256 and horizon 1 through 16 for the future recurrence, fixed t=7 and moving t=2^H costs, and 256 steps of the separate rational-input control |
| Binary carry graphs | Complete reachable graphs for widths 1 through 6, positive uniform flow, connectivity, and exact rational cycle-equation ranks |
| Finite optimization certificates | Entire integer systems at widths 4,5,6 regenerated from their specification; every rational primal inequality; matching prefix-cycle lower certificates with actual integer inputs |
| Marked numeral collisions | Three binary, two ternary and two joint profile witnesses, reading each entire canonical numeral |
| Repeated B family | Eight repeat counts through 128, with every native parity step and original/endpoint retained |
| Cofactor witnesses | Four complete original trajectories, every live prefix, source decomposition, alignment, odd count, exact post-run word, endpoint and rational ratio bracket |
| Prior source prices | All aligned live times of the eleven old finite optima and eight excursion sources through 2000 steps; forced initial admission and complete 47-step tail of the smooth exponent-18309 source |
| Finite lap extraction | All 1625 nonzero binary words of length at most ten with 3^o<2^p, giving positive 3x+d cycles; live selection, selected-source cost, alignment and record decomposition |
| Native cycle arithmetic | 15488 unit-interval count/product checks, exact exponent comparison, and native minus/five controls |

The complete finite cofactor replay and integer comparisons certify
[[theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_index|L9015's explicit witness]].
The analytic statements of L9013 and L9014 and the conditional implication
L9016 have separate proofs. Their infinite quantifiers are not certified
by these finite tests. In particular the 3x+d examples test lap identities;
the native-three rank hypothesis and coprimality argument are not applied
to those maps. No universal source price, rank price, cycle bound without
its hypothesis, or solution of L529 is certified.

## Retained inputs and provenance

`assets/cofactor_witnesses.json` holds the four exact witness parameters,
odd counts, post-run words, hexadecimal endpoints and rational brackets,
plus the existing smooth-source tail. Each is regenerated from its
unchanged source; neither the endpoint nor a small residue substitutes for
that original. The witnesses are finite selected inputs, not a claim of
search completeness. Their discovery need not be repeated.

`assets/binary_certificate_k4.json`, `assets/binary_certificate_k5.json`
and `assets/binary_certificate_k6.json` retain the integer constraint
systems, rational primal vectors and literal prefix-cycle witnesses.
Numerical optimization was used to discover candidate primals; only the
exact rational inputs and independently regenerated constraints are read
by this checker. It needs no floating solver output.

The old controls are read by repository-relative path from
[[research/spine_potential/paid_excursion/evidence/_index|the original paid-excursion evidence]].
Their exact inputs and original-mass calculations remain there. Modules
under `util/` implement the stated checks; they write no retained assets.
The [[research/spine_potential/paid_excursion/arithmetic/_index|research owner]]
explains which route each check tests and the open arithmetic link.
