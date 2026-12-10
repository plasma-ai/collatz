---
name: theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence
desc: |
  Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for
  L13755: 1,024 exhaustive gaps, multi-hop S-absolute products, guarded and
  unguarded dim-3/5 internal-pd checks, 26-row Pade table and exhaustive
  m <= 4, R <= 31 sweep, diagonal-dominance bounds, end+1 TM determinants
  (1021..3023 bits), multi-row windows + 18-bit witness, Gauss 2-cut
  witnesses, slow-growth H1, and six hostile controls.
tags: []
sources: []
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence

[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|..]]

[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence/main.py|main.py]]: Verification driver for L13755.

***

The verification driver [main.py](main.py) runs pure exact integer, `Fraction`,
`flint.fmpz_mat`, and 256-bit `flint.arb` ball arithmetic (zero bare `assert`s,
zero uncertified floats) to check:

1. **Clause (a1)–(a3) — Carry bound, multi-hop $S$-absolute products, and
   dimension-$3/5$ families:** checks all $1{,}024$ gaps of lengths $1 \le G \le 11$
   against the exact maximum $B(g) \le 3^o(2^{G - o - 1} - 1) + 2^{G - 1} < 2^G (3/2)^o$;
   verifies the $(21/20, 3/2, 1)$ Subspace Theorem witness parameters
   ($3^5 < 2^8$, $21^{16} > 2 \cdot 20^{16}$, $C_0 r^{-176} < \eta/2$) and
   exact multi-hop $S$-absolute products across $7$ raw boxes, rapid growth,
   and negative control $-5$ ($\Pi_i = 2^{-3k}$, persistent hyperplane
   $x_0 + 9 x_1 = 0$); checks the **guarded** dimension-$3/5$ family
   ($G_i = \lfloor 3 d_{i+1}/2 \rfloor - 2\lceil\sqrt{d_i}\rceil$, forced `0`
   every $\lceil\sqrt{d_i}\rceil$ letters) for zero internal pd run starts and
   strictly decreasing $B(c_i)$ across $14$ blocks even on worst-case maximal
   ones between guards, contrasted with the unguarded family's all-ones gap
   internal pd run starts ($14/14$ blocks with $B(e_i + 1) - B(c_{i+1}) > 0$).
2. **Clause (b1) — Raw-row threshold checks:** verifies all $9$ concrete
   single-hop raw examples (`31, 66, 70, 91, 4059, 40, -132, 65, 81`),
   critical-ratio checks, and raw box sharpness witnesses.
3. **Clause (b2) — Adapted Padé forced $v_3(X/G) = J$, $26$-row table,
   exhaustive $m \le 4, R \le 31$ sweep, and diagonal dominance:** certifies
   $(\alpha + 1 - \sqrt{3\alpha + 1})/\alpha > 1/10$ and the diagonal-dominance
   off-diagonal bound $1.67646395... < 7/3 - 1/2$ in 256-bit `flint.arb`,
   recomputes all $26$ tabulated $(R, m)$ pairs checking exact $v_3(X/G) = J$,
   literal prefix order $V$, and exact raw/primitive floors, sweeps every
   $1 \le m \le 4, m \le R \le 31$ (confirming max floor $\le -21$ and analytic
   $R \ge 32$ bound $-370.5 < 0$), and checks the real lower bounds on all
   $1 \le m \le R \le 9$ with $t_R = 1$ or $t_{R+1} = 1$.
4. **Clause (b3) — Two-sided Thue–Morse determinants aligned to `end+1`:**
   checks the corrected paired recurrence $3^{131+4j}/2^{134+4j}$, exact
   `end+1` original bit lengths `1021, 2053, 2429, 3023` and exact
   $(v_2, v_3)$ values `(2, 146), (4, 249), (6, 340), (83, 176)` with ternary
   bit-matrix determinants `-1, -1, -2, 1`, plus exact $v_2 = 2(n - 1)$ at
   $(16, 1, 6)$ and $(16, 1, 8)$ and signed lifts with $q \in \{1, 3, 5\}$.
5. **Clause (b4)–(b5) — Multi-row windows, $i = 4$ $18$-bit witness, and
   Gauss $2$-cut next-bit witnesses:** checks all six multi-row window families
   including exact $i = 4$ multipliers $(-10, 31, -27)$ (raw order $557$,
   intercept $v_3 = 68$, post-$3^{68}$ height $< 2^{539}$, gain $> 18$ bits),
   and tests constructive Gauss coset-$(1, 1)$ next-bit witness extraction and
   $I$-scaled representation in $\mathbb{Z} F_0 + \mathbb{Z} F_1$.
6. **Clause (b6) and hostile controls — Slow-growth `H1` and six rational
   cycles:** certifies $3^5 < 4^4$ and $3 < 32$, slow-growth linear and
   polynomial first-hop gains `65` and `81`, and all six native cycle controls
   (`-5`, `-17`, `23/5`, `187/5`, `3811/29`, `L13737`) with exact native exit
   determinant valuations (`v2 = 0, v3 = 1, 3, 1, 6, 8, 64`) and Padé
   transplants (`2, 4, 2, 6, 8, 65`).

## What the run cannot show

Finite checks certify the exact algebraic identities, carry bounds, Padé
cofactor sweeps, determinant valuations, and analytic inequalities that enter
[the proof page](../_proof.md), but do not replace the infinite proofs or the
imported Corvaja–Zannier (2005) Subspace Theorem. In `--quick` mode, the
exhaustive $m \le 4, R \le 31$ Padé sweep and larger `n = 6, 8` two-sided TM
determinants run on reduced bounds while checking all key witnesses, the
$3/5$-family checks, the $i = 4$ $18$-bit gain, and all six hostile controls.

Run from the repository root (full mode under ten seconds; `--quick` under two
seconds):

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/evidence/main.py
```
