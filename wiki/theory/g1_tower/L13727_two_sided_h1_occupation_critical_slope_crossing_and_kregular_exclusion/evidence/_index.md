---
name: theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence
desc: |
  Pure-Fraction and 110-dps mpmath.iv verification for L13727:
  full LP dual inequality checks (< 0.588 and < 0.6772), 500-cell exact
  Fraction coalescing bounds (< 186/125, < 3/2, < 4899/1000, < 133/5),
  two-run (< 0.794) and d-colored (< 0.336, < 1) bounds, exact Fraction
  multi-plateau Hankel and 4-species Pade valuations + live 160-hop
  cylinder inversion (> 2^126075), and 8-regular control mean 10/7.
tags: []
sources: []
created: 2026-12-08T15:15:00Z
updated: 2026-12-08T21:50:00Z
---

# theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/_index|..]]

[[theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/main.py|main.py]]: Pure-`Fraction` and 110-dps `mpmath.iv` verification driver for L13727.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
outward-bounded arithmetic (certified rational `ln`, `f`, `ent`, and `soft`
enclosures) and 110-dps `mpmath.iv` interval arithmetic without bare
`assert`s to verify:

1. **Clause (a) full LP duals and strip-collision bounds:**
   - Exact $D = 29/50 > -3\log_3 z$ check ($z = 8087/10000$, $z^5 + z^2 < 1$,
     $3^{29} z^{150} > 1$);
   - All five negative variable coefficients ($t_1, t_2, f, A, u$) and exact
     objective bounds ($11759/20000 < 147/250$ at $P = 29/50$,
     $13183/25000 < 147/250$ at $P = 0$) plus the nonpositive-$J_2$ split at
     $t = 1/25$;
   - Both zero-import elementary occupation branches (strip alternative
     $< 2/3$ with all four variable inequalities, and primitive-line
     alternative $< 1693/2500$ with $t, f$ inequalities, plus
     $\kappa = 1999/1000$ nonpositive-bracket check).
2. **Clause (b) critical `10/7` crossing formulas (live evaluated):**
   - Exact 500-subinterval pure-`Fraction` outward check across $h \in [0, 1]$
     of the short-hop coalescing maximum with exact derived
     $k_0 = (3 + 2\alpha)/5$ certifying `< 186/125 = 1.488` ($R = 671/500, \xi = 1/8$)
     and `< 3/2` ($p = 1/28 + 10^{-8}, R = 67/50, \xi = 11/100, \delta = 1/5000$);
   - Pure-`Fraction` bounds `< 4899/1000` (slope-alone, $R = 8019/5000$) and
     `< 133/5` (universal, $R = 67/4$), plus unchanged-ledger volume wall
     $\ln R\ln(4/M) > 1$ and $57$ unit-carry coprimality checks across
     $b \in \{1, -1, 5\}$;
   - 110-dps `mpmath.iv` checks of two-run `< 0.794` ($R = 1127/1000$) and
     $d$-colored $\ln(4 d)\ln(1 + 5 v / 2)$ (`< 0.336` at $d = 1$, `< 1` at
     $d = 15$).
3. **Clause (c) multi-plateau Hankel Padé, 4-species Padé, and 160-hop replay:**
   - Exact `Fraction` Hankel matrix cofactors, central zeros, exact
     scale-normalized residual valuations ($301, 845, 933, 2535$) AND exact
     $Q_0$-normalized valuation ($939$ at $J = 15, n = 3$) across
     $b \in \{1, -1, 5\}$, plus frozen-vs-true difference valuations
     ($m = 2, 3, 4$), $q$-exponent upper bound ($n = 1..54$), and 110-dps
     leading coefficients (`1.056139577443...` at $g = 1$,
     `0.868887081131...` at $g = 17/16$);
   - Exact `Fraction` 4-species changing-intercept Padé central zeros and
     valuations ($1875$ at $I = 8, n = 1$; $12763$ at $I = 16, n = 3$) across
     $b \in \{1, -1, 5\}$, plus $2^{1920} > 3^{1190}$;
   - Live exact 160-hop canonical cylinder inversion modulo $2^{126077}$
     ($S = 126{,}076$, $T = 88{,}718$) certifying all three residues
     $> 2^{126075}$ (leading 12-bit prefixes $5641, 2550, 3633$) for
     $b \in \{1, -1, 5\}$.
4. **Clause (d) identities and 8-regular control:**
   - Shortcut affine composition, native-bank composition, 3D two-carry
     identity, and exact 8-regular control $e_j = 1 + 3 v_8(j + 1)$ sum
     $(10\cdot 8^m - 3)/7$ for $m = 1..4$.

## What the run cannot show

The driver certifies all rational LP duals, 500-cell crossing inequalities,
exact Hankel/4-species Padé formulas, and the 160-hop cylinder inversion;
the Evertse–Ferretti and qualitative Subspace Theorem deductions are proved
on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13727_two_sided_h1_occupation_critical_slope_crossing_and_kregular_exclusion/evidence/main.py
```
