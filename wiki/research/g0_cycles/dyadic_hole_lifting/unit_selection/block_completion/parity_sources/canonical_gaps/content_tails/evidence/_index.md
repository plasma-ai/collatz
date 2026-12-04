---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence
desc: "Exact replay of retained canonical recipes, endpoint content, constant pieces and conditional-layout first tests."
tags: []
sources: []
created: "2026-10-27T20:08:00Z"
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/main.py|main.py]]: ...

***

## Command, domain and limitations

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/main.py
```

The default runs the whole declared finite domain; there is no reduced
mode. It uses the installed gmpy2 dependency, one core and serial helper
processes, and typically takes a few minutes. All mathematical decisions
use exact integers or rationals. Descriptive floating summaries have no
role in a check. The main entry point uses tools.Checker, propagates every
helper failure, and runs the helpers under Python optimization. Successful
output is disposable and is never read as a retained certificate.

The replay checks:

- 1691 retained gap recipes on five literal words: periods 15601 with
  inputs 1, 5, 29, and 190537 with inputs 1, 5. It recomputes actual
  canonical membership, values, branches, distinct close norms and affine
  decompositions. The domain is these listed recipes, not a new complete
  scan of every possible pair.
- Both integer endpoint identities on 3382 form occurrences and ten
  wrap forms, plus an independent affine derivation on the ten forms of
  the five named PS witnesses. Reduced binary congruences are checked for
  every j from 1 through 16 whenever the dynamic case applies.
- All 10023 active cyclic form references. Of these, 10018 obey the
  ordinary content bounds; the five large-content exceptions are exactly
  the classified shifted values. One has binary leading valuation 68
  with actual branch (1,7), and a ternary leading valuation reaches 15596.
- A deterministic selection of 1440 canonical forms spread over three
  large sources, full modular shift replay on those sources, and all
  768 words with two climb blocks, two descent blocks and each allowed
  odd or even closing. The modular shift tests use moduli 2^8 and 3^10.
- The repunit equation for 1<=d<=64 and 2<=n<=64, finding only
  (d,n,k)=(1,2,1),(3,2,2). The unbounded classification rests on its proof.
- All 8076 terminal cluster cuts, including 16 zero amplitudes and three
  cuts where both terminal pieces are constant but the whole gap is not
  an alias. There are 935 nonempty trimmed layouts and 292 with positive
  selected binary precision after transport to the common block boundary.
  Every tested possible middle bit response is below four, exactly; none
  reaches the sufficient cutoff eight.
- Four modified PS words with the primitive noncanonical vector
  (17,-81,64), giving dynamic binary contents 54,102,198,390 at widths
  3,5,11,22; and all four literal integer control cycles.

The final runner reports 16 passing grouped obligations. The scope is
finite support for L2326-L2329 and the interface counterexamples, not a
machine proof of an infinite content classification, a probability limit,
the imported S-unit theorem, an effective onset or L526.

## Inputs and reproducibility

The local `assets/recipes.json` records only integer vectors and proposed
prime branches, selected from the five declared 60-label scans in the
parent canonical-gap evidence: 467, 664 and 555 recipes for period 15601
inputs 1, 5 and 29, followed by four and one recipes for period 190537
inputs 1 and 5. `util/inputs.py` validates each against the
literal word on every run; neither saved gaps nor saved success flags are
accepted. Literal source words and the five named presentations remain in
the PS evidence assets, imported by paths relative to this owner. Input
numbers identify retained words; those words are not regenerated from
random seeds. The four content controls modify exactly the displayed
initial (1,1,1,3) blocks of the retained word.

The spread-out sample uses the explicit seed 128603, 80 selected labels
per source, and 240 pairs of presentations per source. It is a regression
domain, not a probability sample used to prove the theorem. All layout
thresholds, cutoff choices and exact formulas are in the retained helper
code. Logs and derived JSON are written only under ignored output folders.

The parent evidence retains the full scans and stable-cylinder checks;
they need not be rediscovered to validate these exact recipe witnesses.

`assets/README.md` describes the files in `assets/`.
