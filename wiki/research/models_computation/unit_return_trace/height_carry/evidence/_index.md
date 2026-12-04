---
name: research/models_computation/unit_return_trace/height_carry/evidence
title: "Height and carry evidence"
desc: "Exact count certificates, wide witness inputs, and actual-height carry-chain checks."
created: "2026-10-28T05:30:00Z"
updated: 2026-12-04T04:00:12Z
---

# Height and carry evidence

[[research/models_computation/unit_return_trace/height_carry/_index|..]]

[[research/models_computation/unit_return_trace/height_carry/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/unit_return_trace/height_carry/evidence/main.py
```

The default rebuilds all stages in dependency order on one thread, in a few
minutes and below 2 GiB. Python integers and Fraction certify arithmetic;
the repository Checker supplies the entry-point verdict. Conditional
exceptions remain active under `python -O`. Generated arrays and diagnostics
go to ignored `output/`. No success flag or scratch file is a premise.
No service or external document is required for these finite checks.

`--only` selects reduced coverage. Count stages require arrays rebuilt by
`rigorous_counts` and `minimum_counts`; the default always recomputes them.
A missing required array fails rather than skipping a stage. Printed real
ratios are diagnostics. Every exclusion decision uses integer comparisons
or certified rational enclosures.

| Stage | Exact coverage |
| --- | --- |
| height_floor | All 512 positive odd starts below 1025, every accelerated edge and termination at 1 |
| rigorous_counts | Endpoint maxima through length 1200 at widths 21/20 and 11/10; small brute comparisons; mixed-product counterexample; all 2274 one-exchange finite cases |
| minimum_counts | Unique-minimum counts through length 1200; direct small-word comparisons; redundant finite approximation scan through 3600000 |
| close_low_range | Fresh 1024-bit enclosure and 126 continued-fraction terms through the first denominator above 10^60; finite length bands, block tail and local-range constants |
| analytic_checks | Local-height drift and packing constants; all 4720 one-exchange agreement tests through length 30; growing-edit scope inequalities |
| check_pair_witness | Both 306-letter assets; direct rotated numerators; local equations, oddness, height >1025; all 46665 pairs each; denominators D and D/929; first word's length-22 test |
| small_prime_test | Exact fixed-strip [-3/2,3/2] counts by (prefix exponent,C mod p) at (306,485,929) and (665,1054,37); all residues occupied |
| slow_drift | Formula-defined 20000-letter word, primitivity, positive closure, minimum >5025, gcd(C,D)=5, and powers supporting local/global range separation |
| structural_tests | All 32737 positive binary rational profiles through length 16; 427 narrow profiles and 347 primitive rank shifts; diagnostic control ranges |
| carry_boundary | Lattices, carry cocycles, digit squares, negative-core paths to zero, centered conjugacy, phase trace, actual upper-face formulas |
| carry_chains | Sparse differentials and maps: d^2=0 and dU=Ud on 3078 cells, including 351 nonzero commuting boundaries; terminal upper-exit and centered-return failures |

The nine finite carry controls are:

| Name | q tuple | m | c |
| --- | --- | ---: | ---: |
| terminal | (4) | 3 | 1 |
| rational 19/5 | (2,2,8) | 3 | 1 |
| rational 5/7 | (2,8) | 3 | 1 |
| production five A | (2,2,32) | 5 | 1 |
| production five B | (2,8,8) | 5 | 1 |
| minus three, one phase | (2) | 3 | -1 |
| minus three, two phases | (2,4) | 3 | -1 |
| minus three, seven phases | (2,2,2,4,2,2,16) | 3 | -1 |
| threshold ten | (2,2,2,2,4,4,2,4,10) | 3 | 1 |

`carry_boundary` tests all their quotient classes. It samples only specified
classes of the enormous long-word quotients; universal incoming flux uses
the written coordinatewise proof. It performs 119432 radix-carry and 179148
centered-conjugacy coordinate checks. It evaluates every nonempty upper-face
set of each finite control, including all 511 sets for threshold ten,
and independently checks coordinate exits.

`carry_chains` exhausts cells at H=0,1,2 for dimensions at most three.
It also tests boundary-focused cells at the actual height ceiling and one
above for every control and both long words. Those samples do not enumerate
all high-dimensional cells; the parametric proof establishes the general
construction. Its cubes are all coordinate cubes, not asserted legal cubes.

The JSON assets are exact input words, total exponents, determinants and
initial numerators. Every derived phase, gcd, valuation and height is
reconstructed. The triangular word and small controls use formulas in code.
No search history is needed.

These finite checks neither solve the universal cycle exclusion nor award
independent standing. The infinite height reductions consume L328's
published-source-qualified measure; this entry point does not prove that
source theorem.

`assets/README.md` and `util/README.md` describe the files in those
folders.
