---
name: theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence
title: Exact fixed-original burst and center evidence
desc: Reconstructs positive originals, full depth cutoffs, finite floor failures, symbolic preload classes, center contacts and native controls.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact fixed-original burst and center evidence

[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/_index|..]]

[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/main.py
```

Expected runtime is a few minutes. The default run is the full declared
domain; no quick mode is offered. It uses the repository Python environment
and exact integer/Fraction arithmetic, with no Lean or external input.
The driver uses `tools.Checker`; helper failures are explicit exceptions
and remain active under `python -O`. Output is disposable and written
only below `output/`. It is never read as a saved success certificate.

The exact shortcut primitives and positive-completion construction are
reused from the retained L4673 evidence `util/core.py` and `util/families.py`.
No private scratch path or search log is an input.

| Leg | Required coverage |
| --- | --- |
| `finite_witnesses` | Reconstruct the 785- and 962-step pairs in both ternary classes; replay every literal parity, affine coordinate and forward-floor cut; compute full D by a universal future cutoff; check the 632-to-785 charge counterexample, actual shadow transients, and 44 reset witnesses. |
| `preload` | Derive the 33-clock rational phase; compute exact exponent classes for R=1 through 6; preserve full binary guards and signed carry reset bounds; materialize R=1 in both original classes and check its full-depth exits. Larger preloads stay symbolic. |
| `centers` | Check all 768 edges in the nonnegative-h chart and the six full primitive center bounds; compute the fixed negative center and preload constant; replay signed and quinary native cycles and 140 pair steps. |
| `defect_family` | Check the varying-depth family at R=1,2 in both ternary classes, using closed-form pd and floor certificates. |
| `periodic_partners` | Check the two finite multiplicative groups and the complete declared length/weight word domains; reject any partner satisfying the lattice guard. |
| `finite_menu` | Reconstruct all 611 eligible continuations of the declared broader menu, including positive carry during growth; verify all 482 literal floor exclusions with exact upper bounds. |

The assets are finite mathematical inputs selected by explicit constructions
and finite continuation searches. A witness replay replaces its discovery
search. The original integers are reconstructed from the retained full words
where available and compared with the retained originals. The reset fixtures
retain literal original integers and required endpoint/floor obligations.
None of these inputs is a divergent orbit or a global minimum certificate.

The symbolic arguments, not the six sample exponent classes, prove the
all-parameter family and preload charge. The negative-center theorem is an
elementary arithmetic statement; the six centers test its proposed use.
No computation supplies low-height centers or complete future return gaps
for an arbitrary divergent H2 source. All standing is author-recorded.

`assets/README.md` and `util/README.md` describe the files in those
folders.
