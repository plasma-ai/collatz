---
name: research/spine_potential/record_incidence/evidence
title: "Exact evidence for restricted record incidence"
desc: "Portable finite certificates for the counting consumers and scoped obstructions."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Exact evidence for restricted record incidence

[[research/spine_potential/record_incidence/_index|..]]

[[research/spine_potential/record_incidence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/record_incidence/evidence/main.py
```

The full run takes about a minute on an ordinary workstation. It uses the
standard library and the repository's Checker, with integers and
Fractions for all decisive comparisons. `--only` selects an explicitly
named leg; no reduced run is presented as full coverage. Output is printed,
not written into the corpus. Every failed obligation exits nonzero,
including under Python `-O`. These are author checks, not independent review.

## Exact inputs and construction

The four small digit-charge JSON files in `assets/` retain actual sources,
endpoints and rational weights from finite synthesis searches. The replay
needs neither an optimizer nor its success log. It computes each numeral
feature and each weighted coordinate inequality afresh.

`retained.json` holds the two complete joint windows and sixteen points of
the sharp family. `strata_windows.json` holds exact word and interval witnesses,
including all twelve critical-window panels for n=14,18 and
K=1,2,7,28,100,300. The program reconstructs the panels and their translated
maxima, then replays them by an independently implemented progression
refinement. Independence here concerns the two implementations, not authorship.
`fourier_spacing.json` retains the sixteen exact point sets and pair spacings;
the checker reconstructs the residues and moments. These are mathematical
inputs and witnesses, not cached success receipts.

## Coverage

| Leg | Exact mathematical checks | Limit |
| --- | --- | --- |
| consumers | Both joint counts 2 and 12, sixteen sharp points, growth and branch-count inequalities at 770 states, nine finite joint consumers | Does not prove an upper count |
| digits | Six complete rational binary and ternary periods, cyclic block counts through width ten, width-nine minima 1302 and 15, positive shadows at repetitions 1,2,4,8,16 | Infinite averaging and rank reduction are in the proof |
| charges | Four positive rational certificates with 15,27,7,18 paths; the coupled list has 324 features | Excludes only the four specified nonnegative cones |
| sparse | Both sparse identities, exact signed adjacent rows and all 930 positive partitions of 59 literal prefixes, including primitive products | Does not verify the imported Subspace Theorem or its ineffective threshold |
| counts | Every word through length 16; all AB/BA cubes through eight slots; twelve complete n=14,18 panels; separate replay, four toy energy identities and 51 finite one-sided consumers | No extrapolation of finite discrepancies |
| fourier | Eight induction bases and sixteen pair-sum certificates at n=24,32,48,64,96,128,256,512, before and after elementary peeling | Post-peeling separation is finite evidence only |

The closed claims' own `evidence/main.py` files select their relevant legs
from this owner. Universal conclusions depend on their full written proofs.
The run does not contact a source, require a private workspace, fetch data,
or read transient research output. Required files resolve relative to this
owner and the repository root.
