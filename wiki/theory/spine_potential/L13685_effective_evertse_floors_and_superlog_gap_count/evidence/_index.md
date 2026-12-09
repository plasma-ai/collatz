---
name: theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence
desc: |
  Exact int, Fraction, and asymptotic verification suite (24 checks)
  for L13685: L13512 parameters and optimal R(k) domination, L13521
  block transitions, small-start (b/q)^s recursion, (2*rho + 1)-term
  gap identity, (k + 1)-group k-block removal, dual integrality controls
  (4/7 and infinite x_h family), disjoint-starts octave cascade (> 1/19),
  and L13534/(MG_2) ceilings.
tags: []
sources: []
created: 2026-12-08T05:15:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence

[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|..]]

[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence/main.py|main.py]]: Executable verification suite for `L13685`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence/main.py

Exit status 0 means all 24 checks passed. Both the default run and
`--quick` complete in under one second using exact Python `int`,
`Fraction`, and floating-point asymptotic verification. The program
reads no external files and writes no files.

**What is checked.**

1. **Clause (a) effective `L13511`/`L13512`/`L13521` (8 checks).**
   Verifies exact `L13512` parameters `(theta, rho, n_prec)`, the exact
   `log_2 E(R+1, R+2, 1, n_prec)` formula across `R = 1..500`, optimal
   `R(k)` domination `(3R + 73) log_2(32R + 64) + 40 < (7/8) log_2 k` at
   `ln k in {10^5, 10^6, 10^9, 10^12}`, `L13521` `u = x + 5` block
   identities across `x = 1..1000`, and the extremal small-start `(b/q)^s`
   bound at `q = 8, b = 81, D = h = 10^6, x_0 = 8^6`.
2. **Clause (b) all-window gap floor, `k`-block removal, and super-log cascade (11 checks).**
   Verifies the exact `(2*rho + 1)`-term gap identity and `< 2` integer
   gap multiplier across 8 Collatz seeds (`N = 120`), the `(k + 1)`-group
   `k`-block removal identity, `|c_i|` product bound, and `eps/10`
   precision tail closure (Clause `(b2)`), the negative and dual-integrality
   rational controls (`a = -1`, `4/7` failing Step 1, 11-period `1^41 0^24`,
   and the infinite non-integer family `x_h` for `(18, 29), (30, 48), (42, 67), (71, 113)`),
   the exact `log_2 log_2 B(2*rho + 1, 2*rho + 2, 1, 15)` exponent identity,
   the `lambda = 4` octave entrance bound `511/306 < 3`, and the
   disjoint-starts leading constant `0.053060... in (1/19, 1/18)`.
3. **Clause (c) sharp scaling obstructions (5 checks).**
   Verifies `L13512(L13653) < L13534` across `ln t in {10^4, 10^8, 10^16}`,
   the linear `c = 40 < 41.0146...` threshold against `L13534`'s `1/400`
   constant, and the trivariate `(MG_2)` kept-band `r = 15` base exponent.

**What the run cannot show.** The provisional statements-only imports
`L13653`, `L13637`, and `L13674` (and `L13677(b)`) are assumed as
hypotheses; this script checks the algebraic, combinatorial, and
asymptotic steps of the deduction from them.
