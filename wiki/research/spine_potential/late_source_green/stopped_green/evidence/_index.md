---
name: research/spine_potential/late_source_green/stopped_green/evidence
desc: "Portable exact finite checks reconstruct guarded paths, full prefix prices, retained rational certificates, and the scoped counterexamples."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T11:06:02Z
---

# research/spine_potential/late_source_green/stopped_green/evidence

[[research/spine_potential/late_source_green/stopped_green/_index|..]]

[[research/spine_potential/late_source_green/stopped_green/evidence/main.py|main.py]]: ...

[[research/spine_potential/late_source_green/stopped_green/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/stopped_green/evidence/main.py
```

The entry point uses the repository's Checker and fails on every
failed obligation, including under Python -O. It runs sequentially
and single threaded, using Python integer and rational arithmetic,
normally in under two minutes and below 3 GiB. No external service,
compiler, Lean build, SciPy, or discovery output is needed for the
exact check. `--quick` runs the same exact domain. Only ignored
`output/` receives disposable fresh results.

| Helper | Checked mathematical scope |
|---|---|
| binary_reduction.py | All 511 finite-base originals with full 1,2 tails; guarded C mergers below 2^16; N<=128 examples; finite-prefix odd-count checks through N=24; type and charge counts K=2,...,12; exact budget bounds. Universal claims use L11974's separate proof. |
| retarded_certificate.py | Both rational ordinary-clock packets, every original boundary coordinate and reference prefix upper bound, complete prices and non-descent witnesses. |
| stopped_certificate.py | All four manifest packets; exactly one earlier clock for each unchanged reference integer; full reference prices; residual normalization 2^(-K). |
| occupation_obstruction.py | Complete K=9 comparison support of 49,149 integers through entry to 1; every visit to Y=39365; all-block obstruction from the finite count and the no-return cycle tail. |
| early_cone.py | Guarded plus/minus lift and sharp capacity at K in {0,1,2,4,8,9,12,16,20,24,28,32}, H in {1,max(1,K),K+1}; summed earlier-clock controls. L11972 proves the all-parameter statement. |
| shortcut_price_obstruction.py | Every depth-12 predecessor along the 275-step original path of 63728127; full sparse-column credits; exact mixture lower price >824. |
| base_green.py | Coarse complete base using the stated L11960 premise and exact delta_1/delta_2 row/prefix separation. The stronger base is checked independently by binary_reduction.py. |
| retarded_controls.py | Original 13,20,27,31,63728127,81809,319804831 prefixes; moving all-odd K through 256; native-minus expanding cycle and fixed point. |

`assets/retarded_witnesses.json` contains the two ordinary-clock
coefficient lists. `assets/stopped_witnesses.json` names the four
stopped packets; their clocks are explicit integers and their
coefficients are rational. These finite certificates were selected
by numerical linear programming and rounded upward. Their provenance
is a selection procedure, not a premise: the exact check reconstructs
all required inequalities independently of the solver. No cached
success output is retained as evidence.

The optional `produce.py` runs bounded column selection and the
finite phase diagnostics. It writes candidates only into ignored
output. It uses numpy and, for column selection, scipy; its floating
results do not certify inequalities or any infinite supplier.
All exact witnesses above are checked without calling it.

`produce.py --shortcut-depth R` reconstructs the separate finite
guarded-predecessor capacity search at a specified depth. The first
tests used R=12,20,28. This is a single-atom capacity search, not an
all-band supplier or a proof of optimality over other stopped laws.
