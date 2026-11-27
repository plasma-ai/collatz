---
name: theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence
desc: "Exact ordinary prefix witnesses, ternary forcing equations and native sign and multiplier controls."
tags: []
sources: []
created: 2026-10-27T23:52:00Z
updated: 2026-10-28T00:08:26Z
---

# theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence

[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_index|..]]

[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/evidence/main.py

Default and --quick run the same checks. No data are read from scratch
or generated output. The program checks n=1,...,8, all displayed source
and target steps, every initial quotient cut, the exact difference formula,
the first three integer examples, quotient forcing on ordinary adjacent
rows, and all eight native cycles named in the proof. The binary endpoint
test checks the displayed obstruction at a bounded selection of integer
endpoints; the proof supplies its unrestricted inequality.

It also retains the synchronized quotient diagnostics from the proof:
all cuts and three depths of S1,S2,V7 (174 seeds per word), the smaller
q59, affine-nine and module-eight controls, and the explicit negative
correction identity. The exact words and complete finite loops are in
main.py. No longer trajectory cap is used as a mathematical input.

These are author checks. They certify neither a closed ordinary
countercycle nor any universal cyclic target supplier.
