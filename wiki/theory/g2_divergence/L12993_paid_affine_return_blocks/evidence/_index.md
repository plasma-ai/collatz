---
name: theory/g2_divergence/L12993_paid_affine_return_blocks/evidence
title: "Exact affine-block evidence"
desc: "Two portable exact witnesses, an original-row checker, and complete finite tests of return and affine source producers."
tags: []
sources: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T06:39:33Z
---

# Exact affine-block evidence

[[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|..]]

[[theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/main.py|main.py]]: ...

***

`assets/affine_blocks.json` retains the two exact schedules, their common
source and initial row, the observed return-center basis and the affine
coefficients. They are finite witnesses obtained by complete paid-bank
selection; the inputs are independently recomputed from their primitive
originals by the author checker in `util/witness.py`. This is separate from
the discovery algorithm, not an independent examination or a tier promotion.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/main.py
```

The default takes about two minutes and rebuilds every declared finite
producer test. `--quick` takes a few seconds and checks all costs, support,
freshness and terminal obligations of both retained schedules; it omits the
absence censuses and the ancillary anchor/tail probes.

The replay also checks the O>0 return-core formula and both endpoint
leadings on the two actual basis segments. Its separate all-even control
4,2,1 has O=0 and Delta=-3: the original value is 4, both endpoint
leadings are 1, and the formula without the O>0 hypothesis would give 3.

The domain is the stated positive source through149, with the actual
convergent future used by the anchor-envelope probe through its first1 at658.
All arithmetic is exact integers and `Fraction`; required dependencies are
the standard library, `tools.Checker`, and the retained L12992 arithmetic and
complete-bank helpers. Required inputs resolve by corpus paths. Assertions
are explicit exceptions and remain active under `python -O`.

The driver runs the probe implementations in dependency order, stops on a
failed leg, and writes regenerated JSON and logs only to ignored `output/`.
The optional direct producer `util/variable_weight_blocks.py --full-support
--replant` requires the preliminary generated outputs; the owning entry
point supplies them. No generated output is itself an accepted witness.
The distinction between all schedules and continuations of selected earliest
histories is retained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/affine_return_blocks|finite-domain account]].

These checks establish finite facts. Neither successful blocks nor empty
restricted banks prove the cofinal H2 supplier, an actual exit, or L528.
