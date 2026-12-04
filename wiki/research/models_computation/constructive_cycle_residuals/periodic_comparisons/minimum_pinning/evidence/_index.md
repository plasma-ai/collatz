---
name: research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence
desc: "Exact replay of full pinned catalogues, literal witnesses, cofactor counterexamples and fixed-mean returns."
tags: []
sources: []
created: 2026-10-29T17:48:34Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/_index|..]]

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/main.py
```

Default and `--quick` have identical coverage. Expected runtime is under
two minutes on an ordinary workstation, single threaded and below 4 GiB.
Python integers and `Fraction` provide exact arithmetic; `tools.Checker`
reports failure with nonzero exit. Explicit guards remain active under
`python -O`. The driver writes no cache and reads no private paths.
It reuses the neighbouring periodic-comparison source reconstruction,
inverse decoder and literal compiler. This is author evidence, not an
independent derivation or a proof of ordinary-source forcing.

The seven groups check the raw A+8 counterexamples and all four native
controls plus terminal repetitions; full normalized catalogue agreement
with every binary word through length 12 on eight subjects and both pins;
all finite comparison hits through 160 on four sources with both pins
and both bands, including first witnesses and least compiler prices;
all 35 compositions at (5,8), the specified 200-source (17,27) sample,
and the three prime-fibre counts; source-prefix identities and reused
literal vectors, three coupled-prime joins and the terminal-shadow
family through t=30; the full 15-letter cofactor counterexample and
every start in four exact fixed-mean return catalogues; and the original
K15601 source through comparison length 80, with the reduced-catalogue
interface checked on six shorter subjects through length 30.

The inputs in `assets/` are complete source words, binary comparison
words, literal vectors with their costs, exact original numerators and
native return witnesses. They were obtained by the stated exact
constructions. Every finite coverage count is recomputed over its
specified domain and checked against the retained record. They are
mathematical fixtures, not captured stdout or success certificates.
The large source is read from its existing retained near-critical word;
`long_source.json` names that corpus path and its uncancelled numerator.
No full A+8 scan on that large source is claimed.

Infinite assertions use the arguments on the owning mathematical pages.
The finite catalogues alone do not imply uniform positivity, parameter
independence, ordinary return termination or target exclusion.

`assets/README.md` and `util/README.md` describe the files in those
folders.
