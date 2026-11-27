---
name: theory/g1_tower/L3717_ordered_character_corrections/evidence
desc: Exact complete Gram, recursive, resolvent and polynomial-approximation witnesses, ordinary-source reset identities and periodic and word-scope controls.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3717_ordered_character_corrections/evidence

[[theory/g1_tower/L3717_ordered_character_corrections/_index|..]]

[[theory/g1_tower/L3717_ordered_character_corrections/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3717_ordered_character_corrections/evidence/main.py
```

Allow two minutes, one thread and 4 GiB. The optional `--quick` uses the
same full finite domain. The driver writes nothing and all failed
obligations remain failures under `python -O`. `assets/cases.json` holds
the exact ordinary sources, cuts, correction families, coefficients where
needed and expected rational values. They are mathematical witnesses
recomputed from the source, not saved success output.

The driver checks 30 full-cone Gram fits, two complete recursive scalar
steps, four growing weighted-moment certificates and five finite normalized
positive-real approximants. It forms the complete multiplier and product
columns before the Gram solve, checks the exact normal equations and retains
every terminal row. For the fits with cuts at most 28 it also multiplies
the solved multiplier by the original graph directly. Larger fits use their
full product columns and coefficient Gram; no support truncation is used.

Representative strict rational upper bounds on the directly computed
complete energies are:

| Source, cut, marking and correction | Complete energy less than |
|---|---:|
| 27, 12, Bohr mixed profiles | 7.387477 |
| 65535, 23, Bohr mixed profiles | 10.259255 |
| 65535, 23, switching mixed profiles | 9.780819 |
| 3, 6, two recursive scalar steps | 6.561696 |

The source 65535 test contains its depth-sixteen odd run, its complete
six-step halving return and the next odd state. The source 3 test contains
its depth-two run and complete return. The Bohr reset at 65535,23 has
seed energy 16. The first two weighted resolvent levels certify complete
rational-correction energies below 14.216949 and 13.171559. These are
bounds for the rational correction; the finite approximants have their
own directly recomputed energies and explicit approximation error.

The source identity battery covers all positive character prefixes from
sources 1 through 30, cuts 1 through 12, and maps `(a,c)=(3,1),(3,-1),(5,1)`:
974 prefixes. It checks both reset energies, the exact signed mixed-block
witness at source 97, and both markings of the signed period-three and
quinary period-seven cycles at every cut through four periods, including
short cuts.

`assets/scope_cases.json` also retains the exact finite inputs for two
scope diagnostics: the staircase parity residues through length 4096 and
its 27 exceptional short periodic windows, and mixed lag ratios for the
complete distinct transient from `2^200-1`, at lags 1 through 12. The
sparse-gap depth-word cuts are computed by block arithmetic. These are
formal-word or finite-prefix diagnostics, not an ordinary integer H1
counterexample or an asymptotic source theorem.

The written [proof](../_proof.md) establishes the analytic construction;
these are author checks of its finite implementations and source identities.
No independent review or cofinal H1 energy bound is recorded.
