---
name: theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13727:
  H1 occupation dual rows (< 0.588) and elementary strip bound
  (< 0.6772), critical 10/7 crossing formulas (< 1.488, < 0.794, < 1,
  < 0.336), multi-plateau Hankel coefficients and 2^1920 > 3^1190,
  unit-carry coprimality, and 8-regular control mean 10/7.
tags: []
sources: []
created: 2026-12-08T15:15:00Z
updated: 2026-12-08T15:15:00Z
---

# theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|..]]

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/main.py|main.py]]: Verification driver for L13727.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Exact dual-row values `11759/20000 = 0.58795 < 147/250`
   and `13183/25000 = 0.52732 < 147/250`, plus elementary
   `1693/2500 = 0.6772 < 17/25`.
2. **Clause (b):** 110-dps enclosures of the short-hop coalescing
   maximum `< 186/125 = 1.488` across $h \in [0, 1]$ ($R = 671/500, \xi = 1/8$),
   two-run crossing `< 0.794` ($R = 1127/1000$), and $d$-colored
   monotone formula $\ln(4 d)\ln(1 + 5 v / 2)$ (`< 0.336` at $d = 1$,
   `< 1` at $d = 15$).
3. **Clause (c):** 110-dps enclosures of the multi-plateau Hankel
   leading coefficient (`1.056139577443...` at $g = 1$,
   `0.868887081131...` at $g = 17/16$), exact integer inequality
   $2^{1920} > 3^{1190}$, and unit-carry coprimality
   $\gcd(3^{q + 1} + 2 \cdot 4^q, 6) = 1$ for $q = 1..30$.
4. **Clause (d):** Exact 8-regular control sequence
   $e_j = 1 + 3 v_8(j + 1)$ verifying exact mean convergence to `10/7`
   across $N = 8^4 = 4096$ terms.

## What the run cannot show

This driver verifies all numerical enclosures, crossing formulas,
and control identities in L13727; the full 160-hop cylinder inversion
modulo $2^{126077}$ and the Evertse–Ferretti / qualitative Subspace
Theorem deductions are proved on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/main.py
```
