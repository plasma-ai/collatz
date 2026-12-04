---
name: research/g0_cycles/native_boundary_occupation/evidence
title: "Executable evidence for native boundary occupation"
desc: "Exact finite reductions and controls for L11491\u2013L11498, with no cached-success premise."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Executable evidence for native boundary occupation

[[research/g0_cycles/native_boundary_occupation/_index|..]]

[[research/g0_cycles/native_boundary_occupation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py
```

The default run checks every retained finite obligation, using Python arbitrary
precision integers and `Fraction`, with the repository `Checker`. It launches
one helper at a time and fails on any helper failure or changed expected result.
Typical runtime is approximately two minutes, depending on the machine.
`--quick` is explicitly reduced coverage: it omits the all-scale anchor merge
and the two largest fixed jumps. It cannot establish those conclusions.

The required exact inputs are the palette, core set, fixed exponents, and
cycle entrances printed in the claims and encoded in the helpers. All complete
cycle rows, point guards, and witnesses are recomputed and checked. No source
PDF, cached JSON, private file, or historical revision is read. Disposable
products go only to ignored `output/`. Failures remain active under Python's
optimization flag; no theorem check relies on a bare assertion.

| Helpers | Checked obligations |
| --- | --- |
| exact_anchor_cap, anchors | Rational exponent cap arithmetic, independent small direct scan, complete merge through 2^60015, maximum ambiguous row and count |
| t1_constants | Terminal cores, run-end rational gaps, short-word cases, and direct basin through 304641 |
| mixed_71_certificate | Every source/output transition, chart coefficients, content, strict cap, and failed literal-unit guards |
| repair_graph, denominator_supplier | Complete winding equations and closed-walk verdicts on named controls; all cycles below the two offset source caps |
| jump_guards, jump_guard_crosscheck | All divisor candidates at six fixed jumps and independent point enumeration in the 64 by 64 box |
| block_slide_gap, dual_slide_probe | Complete finite ends after the Rhin reductions, including every word at the two exceptional types |
| word_trades, block_slides, homogeneous_trades | Actual cyclic-cut moves, exact residual divisibility, native closure, and whole maxima |
| supply_probes | Arbitrarily high unit mean family instances and explicit boundary-free CRT prefixes |
| mean_attachment, unrestricted_attachment | Relaxed control schedules, positive weights, both affine coefficients, and winding determinant clearing |

The analytic reductions and the imported Bugeaud–Laurent and Rhin theorems
must be read in the proof pages. The program does not verify the published
proofs, independent mathematical review, the all-source output supplier, or
L526. A finite control at another sign, multiplier, or offset is used only
for the implication it actually tests.
