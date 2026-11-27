---
name: research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence
title: "Evidence for fixed-source functional equations"
desc: "Exact finite source, section, dilation and valuation checks, with complete bounded censuses and separately labeled numerical Fourier calibration."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: 2026-10-30T00:52:49Z
---

# Evidence for fixed-source functional equations

[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/functional_survivors/evidence/main.py

The default run uses exact integers, rationals and python-flint. Its two
largest residue levels contain about two million nodes. Expected runtime
is several minutes and memory below 3 GiB. `--quick` omits the three
larger source trees and restricts the dimension-one panel to k<=5;
it keeps the fixed witnesses. All mathematical checks use `tools.Checker`
and remain active under optimization. Failed obligations exit nonzero.

The exact scope is 120 independently compared small source-count cases;
twelve native scalar chart realizations; four truncations of source
891711488; source/endpoint and class-sum identities; finite Cartier ranks
on the actual infinite 3/2 source 1; 128 branch-cluster matrices, six
actual native windows and six periodic controls; 466 section-bank cases;
forty dilated terminal identities; and 1309 distinct missed-contact
row/window cases. Abstract factor sets in a matrix are not asserted to
be native paths. Finite prefixes are never extended as ordinary paths.

The complete dimension-one panel covers all binary words of length 2k
with kernel dimension one, R=k=2,...,8, at all three ratios. It has
245001 ratio/windows and 20554 positive rational source readings, none
integral. It does not supply an eventual height estimate. The retained
nonunit-slope control is read from the canonical exact input at
`wiki/research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/assets/nonunit_reading.json`;
its unchanged states and budget are reconstructed, not read from a log.

`assets/survivor_bounds.json` retains exact finite census specifications,
late counts and a longest-source witness. The driver reconstructs all
nodes and actual weighted counts from the recurrence. These are bounded
scalar source populations, before additional native congruence classes.

The six complete-period cosine samples and six wrapped-frequency checks
use floating-point arithmetic and are numerical calibration only. The
Fourier bounds and moment formulas are proved on the claim page, not
certified by these floating comparisons. No finite evidence proves an
infinite-path exclusion, all-orders rank theorem or useful-height rate.
Disposable results go only to ignored `output/results.json`.
