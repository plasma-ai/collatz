---
name: theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence
desc: |
  Exact Fraction and floating-point verification suite (12 checks) for
  L13696: exact eta_nu = 488527743801/6250000000000, > 35.9% c_A reduction,
  Regime I/II L13528(a) and absorption bounds, Stieltjes vs. dyadic tail
  ratio (> 2.80x), N^(13/12) exponent 40000/51, unconditional L12950
  k_0 = 1481 induction, L13495 H1-modulus grid, and 3x - 1 wall checks.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence

[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_index|..]]

[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence/main.py|main.py]]: Executable verification suite (12 checks) for `L13696`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence/main.py

Exit status 0 means all 12 checks passed. Both the default run and `--quick`
complete in under one second using exact Python `Fraction` and `math`
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) `L13524(d)` sharpening (5 checks).** Verifies exact
   `eta_nu = 488527743801 / 6250000000000 > 781 / 10000`, the odd-density
   threshold `m >= 19627`, the `35.97...%` reduction in `c_A` (and `c_1`),
   `L13528(a)` compatibility with the `24 H^2` start bound, and Regime I /
   Regime II block-partition and `X (log X)^(-A)` summation bounds.
2. **Clause (b) `L13632` Stieltjes tail and running maximum (3 checks).**
   Verifies the exact Tonelli/Stieltjes identity on sample sequences, the
   `> 2.80x` improvement over dyadic summation at `s = 1`, and the exact
   margin `10000/9219 - 13/12 = 17/12292` giving `N_(13/12)` exponent
   `40000/51`.
3. **Clause (c) `L12950` and `L13495` explicit constants (3 checks).**
   Verifies the exact integer entropy inequality `27^567 <= 2^540 * 10^210 * 17^357`,
   the unconditional `L12950` induction for `k >= 1481` and `B_m` exponents
   (`7` and `10000/2343`), and the `L13495` `H1`-modulus threshold
   `L_X(eps, c_r)` across a grid of `(eps, c_r)`.
4. **Clause (d) sweep wall checks (1 check).** Verifies
   `3 / log(4/3) = 10.4281... < 10.46`, the `3x - 1` cycles of lengths `3`
   and `11`, and the `L13535` horizon `L^* = 6.528...`.

**What the run cannot show.** The provisional statements-only import `L13653`
(via `L13678`) is assumed as a hypothesis for Clauses (a), (b), and (c2);
this script verifies the exact arithmetic, inductions, integral identities,
and wall controls of the proof.
