---
name: theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence
desc: |
  Exact integer and 256-bit ball-arithmetic certificate for L13583:
  flint.nmod_poly correlation tables at block lengths 8, 16 and 20,
  exact integer moments and arb upper bounds, cross-check against
  L13537 at b = 16, and exact integer Lagrangian dual certification over
  2765 multiplier intervals and 4000 density cells certifying
  R_(87/50)(63092/100000) <= 532916705751/10^12 and nu < 9273/10000.
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|..]]

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/evidence/main.py

Exit status 0 means every check passed. The default full run takes about
two minutes; `--quick` takes under ten seconds. All transcendental
constants are enclosed in 256-bit `flint.arb` ball arithmetic and
rounded strictly outward once into integer units of `10^-12`. All
correlation polynomials are computed modulo the prime `998244353 > 2^20`
via `flint.nmod_poly` with zero rounding error, all moments are exact
arbitrary-precision Python integers, and the dual certification runs in
exact 64-bit integer arithmetic with explicit pre-operation overflow
guards (`max intermediate < 10^18 < 2^63 - 1`; heuristic float64 is used
only to propose candidate nonnegative slopes `mu`, never trusted for
bounds). Run outputs are written only under ignored `output/` and
compared byte-for-byte with the retained files in `assets/`.

**What is checked.**

1. **Constants and elementary inequalities (256-bit `flint.arb` and exact
   rationals).** Encloses `log2 3` between `1584962500721/10^12` and
   `1584962500722/10^12`, certifies `alpha_up * p_0 < 1`,
   `9/10 < rho_0 < 1`, `2 * alpha_low * (8/25) > 1`,
   `alpha_up * (8/25) < 1`, `6/5 > 1/g_L`, the step-2 bounds
   `2^9 > 1`, `2^18 > 2^10`, `2^19 > 3^10`, `e^2 < 8`, the rational
   comparisons `10000/9273 > 14/13`, `13/14 > 9273/10000`,
   `727/9273 > 1/13`, and NumPy signed floor division semantics.
2. **Exact correlation tables (`flint.nmod_poly` mod `998244353`).**
   Computes `T_(b')[d, m]` for `b' = 8, 16, 20` and verifies
   nonnegativity, exact symmetry `T[d] == T[-d]`, exact binomial column
   sums `binom(2 b', m)`, and direct `O(2^(b'))` spot counts (all 256
   shifts at `b' = 8`, 53 shifts at `b' = 16` and `b' = 20`).
3. **Block-lifting and cross-check.** Verifies `L13533` clause (b)
   `A_(k,16)(z) <= A_(k,8)(z)^2` in exact integers at `z = 1, 4, 1/4`
   for all 12 finite orders, and checks all 610 shared `(z, k)` moment
   rates at `b' = 16` against `L13537`'s retained
   `assets/moment_rates_16.txt` identically.
4. **Exact moments and retained `b = 20` table.** Computes exact Python
   integer moments and 256-bit `flint.arb` upper bounds on `F_(k,b')(z)`
   for `b' = 8` (329 tilts, 12 orders), `b' = 16` (61 tilts, 10 orders),
   and `b' = 20` (6 tilts, 12 orders), writes `output/moment_rates_20.txt`,
   and checks byte-for-byte equality with `assets/moment_rates_20.txt`.
5. **Exact integer dual certification.** Verifies contiguity of the
   5-zone partition of `[0, 6/5]` into 2765 multiplier intervals, runs
   the exact integer Lemma 1.3 cell bounds over all 4000 density cells
   and all 2765 intervals, checks `max_int64_intermediate < 10^18`,
   certifies `R_bar = 532916705751/10^12` (worst interval
   `[1851/4000, 18511/40000]`, `mu = 39787/100000`) and
   `nu = 46363840400337/50000000000000 < 9273/10000`, writes
   `output/certificate_summary.json`, and checks byte-for-byte equality
   with `assets/certificate_summary.json`.

**What `--quick` checks and skips.** With `--quick`, items 1 and 5 run
in full, and item 2/4 recompute `b' = 8` (all 256 shifts and all 329
tilts) live. To avoid the ~85 s `b' = 16, 20` table and moment
computation, `--quick` reads `L13537`'s retained `moment_rates_16.txt`
and this claim's `assets/moment_rates_20.txt` (checking their exact
dimensions and menus) and skips item 3's `b' = 16` recomputation. Only
the default full run recomputes `b' = 16` and `b' = 20` from scratch.

**Retained files under `assets/`.**

- `assets/moment_rates_20.txt`: the 72 certified upper bounds on
  `F_(k,20)(z)` in units of `10^-12` (format `z k bound_units`), for the
  6 tilts of `Z_20` and the 12 finite orders.
- `assets/certificate_summary.json`: the exact rational and integer
  summary of the certified parameters, worst multiplier interval, worst
  slope `mu`, `R_bar`, `nu`, maximum `int64` intermediate, and `b = 20`
  certified rates.

**What the run cannot show.** The claim's visit bound holds with a
non-effective constant `C` inherited from `L13533` clause (c) and the
Subspace theorem; no finite computation can test asymptotic statements
or determine `h_0` or `C`. The program certifies the finite Proposition
1.4 input that the proof consumes.
