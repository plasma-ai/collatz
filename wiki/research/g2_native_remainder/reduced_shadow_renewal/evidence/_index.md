---
name: research/g2_native_remainder/reduced_shadow_renewal/evidence
title: Exact evidence for reduced shadows and priced renewals
desc: Deterministic rational and integer reconstructions of the actual coupling, all-length restart obstruction and explicitly bounded recoding games.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for reduced shadows and priced renewals

[[research/g2_native_remainder/reduced_shadow_renewal/_index|..]]

[[research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

Default and quick modes have identical coverage. Expected runtime is
under two minutes and memory below 4 GiB. The implementation uses exact
integers and Fractions, the repository's Checker and evidence parser,
and local helpers under `util/`. Required input paths are resolved from
the script, not the working directory. No network or private input is
needed. Every failed obligation produces a nonzero exit, including under
Python optimization. Disposable detail is written only to ignored
`output/details.json`.

The entry point checks:

- All 512 nine-symbol source cylinders through 56 literal clocks,
  giving 28,672 fully reduced updates, both actual branches, exact
  agreement valuations, guarded exits, negative literal count and
  integral-shadow controls.
- The three unchanged sharp cancellation witnesses and direct r28/r448
  state pairs with the output's clock $t-1$ retained.
- The forcing sum and product, and all 7,035 declared reset splits for
  each of the five ordinary outputs 14, 224, 47120, 58100 and
  4333054444307495012356700.
- The 61-symbol witness in `assets/restart_code.txt`: its least ordinary
  lift, one smaller output, all 427 source letters and the complete
  original floor, exact count deadlines, height inequalities proving
  the all-length exclusions, and the minimum local repair price.
- Every eligible nonrepeating seven-step half-floor prefix in the five
  outputs; shifted count cones on three specified 200-symbol guards;
  the four advertised literal trackers and each one-time phase price.
- All bounded-history self-recoding scales $0<A/q^d<1$ on the normalized
  length-three class at depths 1–3, length-eleven class at depth 1, and
  binary length-seven class at depths 1–2, retaining identity and
  forward shift as positive controls.
- All 127 and 16,383 slopes on the depth-one and depth-two games with
  21 five-one deposits; the designated slope through depth eight;
  and the entire constant rational graph on $n/115$, $-729\le n\le-96$.
- All eleven constant-input candidates for slope $13/128$ and ordinary
  late-switch witnesses at depths 1, 2, 4, 8, 16 and 32.

The canonical 61-symbol input was found by a finite carry search.
Only the word is necessary evidence: the original, all states and every
inequality are reconstructed directly from it. A discovery beam or
cached success report is not an input. The all-length exclusion needs
the analytic shorter-height/longer-count argument of L9165; the all-depth
recoding obstructions need the proofs of L9163 and L9164. The finite
grids do not replace those arguments or classify all recodings.

These are author checks. The
[[research/g2_native_remainder/reduced_shadow_renewal/_index|owning argument]]
keeps the source-dependent renewal, nonrepetition, arbitrary-H2
extraction and original entry price open. The unchanged
[[research/g2_native_remainder/transported_defects/evidence/_index|transported-defect evidence]]
owns the complete 17/291/1612-edge graphs, full smaller banks, signed-three,
native-five, rational and formal-word controls. No existing claim's
standing is changed by these checks.

`assets/README.md` and `util/README.md` describe the files in those
folders.
