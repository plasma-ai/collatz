---
name: theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence
desc: |
  Verification suite for L13695 checking the N = 2 infinite Pell family,
  smooth curve genus invariants, exhaustive exact H_Q(c^-1) <= gamma_0^N and
  gamma_1^N sweeps for L13656, OffLines on live orbits, squarefreeness of
  3^19 - 2^19, and geometric-mean (uv)^(N/2) < 2^(1+G_0) v^N control.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence

[[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_index|..]]

[[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence/main.py|main.py]]: Executable verification suite for `L13695`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a1)–(a2) (`N = 2`, `N = 3`, `N >= 4`):** Replays 10 consecutive odd Pell pairs `(u_k^2 -> v_k^2)` live on Collatz (`d_0 = G_0 = 1`), verifies smooth curve invariants (`N = 3: 2g + n = 5 > 2`, `N = 4: g = 3 >= 2`), and checks the geometric-mean bound `(u*v)^(N/2) < 2^(1 + G_0)*v^N` and `max(u, v) >= 3` guard.
2. **Clause (a3) (`L13656` odd-run-to-valley):** Verifies `gamma_0 = 3^(3/5)*2^(11/20) = 2.830344... < 3`, `ln(3/gamma_0) > 1/18`, simultaneous constants `1.47984...` and `1.421629... < 1.48`, exhaustive exact `H_Q(c^-1) <= gamma_0^N` across residue classes, `OffLines` on live orbits `z in {1..127}`, and squarefreeness of `3^19 - 2^19 = 1161737179`.
3. **Clause (b) (`L13656` 2-run mantissas):** Verifies `gamma_1 = 3^(7/20)*2 = 2.937801... < 3`, `ln(3/gamma_1) > 1/49`, `ln 2 + (7/10) ln 3 < 1.47`, exhaustive exact `H_Q(c^-1) <= gamma_1^N` across `(r_0, r_1, r_2)` residue classes, and `OffLines` on live 2-run mantissa transitions.

**What the run cannot show.** The provisional statements-only imports `L13656`, `L13649`, `L13637`, `L13665`, and `L13653` have unreleased proofs and are assumed as premises.
