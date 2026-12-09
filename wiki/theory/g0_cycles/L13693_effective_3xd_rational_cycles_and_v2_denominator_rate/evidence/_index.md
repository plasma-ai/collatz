---
name: theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence
desc: |
  Verification suite for L13693 checking 3x + d telescoping r-run identities and
  d-cancellation in [Z_k]_{S_d}, high-precision epsilon algebra, sharp 3x + d
  controls (d = 2^100 - 3 and d = 2^100 - 3^50), cycle-resolution inequalities,
  exact (V2) rate ln log_2 3 = 0.4605607..., monotone rad(6q) majorant, and
  L13505 / L13496 / L13628 comparisons.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|..]]

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence/main.py|main.py]]: Executable verification suite for `L13693`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (b) `3x + d` telescoping & `d`-cancellation:** Verifies exact 4-run telescoping sums `sum Z_k = 2^N a_{r-1}` and `[Z_{i+1}]_{S_d} <= 2^{G_i} - 1` across 6 odd twists (`d in {1, 5, 7, 25, 125, 105}`), plus 80-digit `Decimal` verification of `(1 + r*eps)/(1 - (1 + (r+1)*b)*eps) == lam`.
2. **Clause (b) sharp controls, cycle resolution, & monotone majorant:** Verifies giant-gap control `d = 2^100 - 3` (`G_0 = 99`) and large-`K` 1-circuit cycle `d = 2^100 - 3^50` (`K = 50`), `log_2(1 + 120/ln 2) < 7.45`, `K < A ln K + B => K < 8 A^2 + 2 B`, and `rad(6q) <= 6 Q_den` across non-monotone radical pairs.
3. **Clause (c) `(V2)` rate & Clause (d) audit:** Verifies `sqrt(Q) = 1.47306... < alpha` and `ln log_2 3 = 0.4605607...`, `L13505(b)` polynomial vs exponential `abc`/`Subspace` gap (`> 1000` bits at `K = 10^6`), and `L13496/L13628` via `L13678` flat-cycle exponent jump `609961/92190000 > 1/152`.

**What the run cannot show.** The provisional statements-only imports `L13653`, `L13637`, and `L13655` have unreleased proofs and are assumed as premises.
