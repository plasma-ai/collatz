---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence
desc: |
  Machine evidence for L369: certified integer constants (the floor,
  floor(T' 2^220) bit-for-bit, 200 tie-audited band edges), the
  candidate census on two independent enumeration geometries with
  exact whole-slice accounting, complete DIP/BUDGET kill runs at
  2^50 and 2^54, and the positive and mutation controls. The bounded
  scanner (2^50, 2^54), its complete h55 input record (2^55) and the
  symbolic partitions of all three slices are author-recorded
  products inside the held 2^58 exclusion.
tags: []
sources: []
created: 2026-07-23T18:04:40Z
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence

[[theory/g0_cycles/L369_corner_slice_2e58/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded_scanner/]]: Exact C/GMP DIP/BUDGET scanner and separate Python checker for the complete
2^50 and 2^54 corner slices, with the complete 2^55 witness record under
h55_inputs/. Retained per-candidate witnesses replay forced orbits; distinct
enumeration geometries check exact coverage and whole-slice accounting. No
2^58 or 2^60 kill scan is included.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|symbolic_certificates/]]: Forced-prefix DIP/BUDGET partitions of the complete retained 2^50, 2^54
and 2^55 corner slices, with a binary-refinement producer, separate exact
checker and planted-fault controls. All three residual occupancies are
zero; 161, 37027 and 122317 certificate objects represent 332, 581384 and
3841302 candidates. Author-recorded checks inside L369's held 2^58
exclusion; no larger exclusion or tier is asserted.

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/main.py` (`--quick` omits the 2^54 slice kill); exit
0 = green. `main.py` rebuilds the constants and censuses and re-kills
the 2^50 and 2^54 slices from scratch; it reads none of the retained
products in this directory. The bounded scanner, its h55 input record
and the symbolic certificates each carry their own rerun commands on
their pages. All three are author-recorded checks inside the 2^58
exclusion L369 holds at tier 0; none raises it or changes the tier.
