---
name: theory/g1_tower/L10752_complete_complement_content/evidence
desc: Exact full-gcd, adjacent-swap, specialized-root and resultant checks for balanced complement periods.
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:14:38Z
---

# theory/g1_tower/L10752_complete_complement_content/evidence

[[theory/g1_tower/L10752_complete_complement_content/_index|..]]

[[theory/g1_tower/L10752_complete_complement_content/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L10752_complete_complement_content/evidence/main.py
```

All obligations remain active under `python -O`. The driver uses exact
integer and rational arithmetic; logarithms only describe output.
Expected runtime is seconds. Dependencies are the repository tools and
SymPy, with the shared affine implementation under
`wiki/theory/g1_tower/L10752_complete_complement_content/evidence/util/periodic.py`.
Disposable JSONL output goes to ignored `output/`; cached success is
not evidence. The all-order statements rest on the written proof, not
the bounded tests. No actual infinite H1 orbit or universal supplier
is tested or assumed.

The default run passes 3,406 obligations. It includes 679 abstract
complete-gcd comparisons, 828 complete swap comparisons, 420 specialized
residual cases across multipliers 3 and 5, and 366 specialized resultant
divisibility checks at h=2,4,8,16,32,64. Whole-word comparisons use
d=8,12,24 and complement levels 1 through 7. The first resultant
values and the balanced eight-symbol counterexample are exact inputs
embedded in the helper. The specialized-root checks retain multiplicity,
including the factor 27 for the five map. These are finite checks of
the written formulas, not numerical estimates of the all-order bound.
