---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence
desc: |
  Aggregated verify legs for the FLOOR import: exact dyadic summation
  with every pre-threshold block paid, the exceptional-census Chernoff
  constants, a structurally disjoint reverse-lift reproduction of the
  word/residue census, and the 3n-1 twin control. Standard library
  only; each leg documents a failing input.
tags: []
sources: []
created: 2026-07-30T05:41:20Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/_index|verify/]]: The four verify legs adopted from the sealed
independent pass: dyadic summation, Chernoff census constants, the
structurally disjoint reverse-lift reproduction, and the 3n-1 twin
control. Each directory holds check.py plus a convenience output and
an executed failing input.

***

Run `main.py` from this directory (or anywhere — paths resolve relative to
the file): it executes the four verify legs with their pinned arguments and
requires each leg's printed verdict line. Exit 0 = green. Standard library/_index.md
only; total runtime is a few minutes on commodity hardware, dominated by the
reverse-lift sweep.

The four legs were authored inside an independent, sealed verification pass,
structurally disjoint from the frozen dossier's own audit script; they are
adopted here as this page's runnable record. Each leg's directory preserves a
convenience `output.txt` (committed outputs carry zero evidentiary weight —
re-run to verify) and a `negative_control.txt` showing an executed failing
input with exit status 1.

1. `verify/b1_bound_summation/check.py --start-j 29 --partial-end 400` —
   the exact dyadic summation of the window bound GT(6): every block below
   the census threshold `2^29` is paid explicitly (no silent head drop), the
   partial segment plus the exact closed tail reconstructs the full tail,
   and the full reciprocal-set-sum majorant is an exact integer ceiling.
   Failing inputs: `--delta2-num 200` (the certificate is specialized to
   `δ2 = 199/200`) and `--start-j 28` (the power bound is not licensed
   below the threshold).
2. `verify/b2_chernoff/check.py --min-depth 29 --max-depth 200` — the
   exceptional-census constants: the binomial-tail Chernoff certificate and
   the exponent bookkeeping giving `g(k) ≤ 3·k^{199/200}` for `k ≥ 2^29`,
   certified at every depth in the swept range with exact arithmetic.
   Failing input: `--threshold-num 10` (removes the certified `1/20`
   upper-tail displacement).
3. `verify/d1_reverse_lift/check.py --max-depth 12 --max-k 128 --max-x 512`
   — the structurally disjoint reproduction: reverse parity-word lifts
   (never the author's forward affine carriers) reproduce the word/residue
   census counts and the floor-translation cover, including an independently
   verified ceiling-mutation witness. Failing input:
   `--branch-shift-multiplier 2` (the two lifts stop splitting parity).
4. `verify/r5_twin/check.py --sign -1 --max-n 300 --max-depth 12
   --census-power 18` — the twin control: the same census machinery run on
   the `3n−1` side, showing the arithmetic sparsity theorem is sign-twin
   safe (the import's sign is spent downstream in the cell semantics, not
   in the window bound). Failing input: `--sign 0` (rejected by argument
   validation).
