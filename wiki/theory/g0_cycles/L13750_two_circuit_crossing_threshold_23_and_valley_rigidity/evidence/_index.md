---
name: theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence
desc: |
  Zero-assert exact integer, Fraction, and 160-digit flint.arb verification
  suite for L13750 certifying all EF 3.1/3.3/8.1 crossing bounds (including
  F_(12/5)(2) <= 19,571,569,585,630), all r = 1..4 cycle thresholds down to
  m >= 9,547,073,247 (ln m < 23), exact 3^(2 mu) cancellation across 18 hostile
  controls, and all double-spike valley rigidity counts, recurrences, and
  witnesses.
tags: []
sources: []
created: 2026-12-10T01:21:00Z
updated: 2026-12-10T01:21:00Z
---

# theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence

[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|..]]

[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, and 160-digit flint.arb verification driver for L13750.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/evidence/main.py
```

Exit status 0 means every check passed. Both default (full) and `--quick` modes
finish in under two seconds using exact Python integers, `Fraction`, and
certified 160-digit `flint.arb` ball arithmetic.

**What is checked.**

1. **One-circuit single-profile bounds (Clause `(a1)`).** Verifies the exact
   lifting identity $v_3(2^b - 1)$ for $1 \le b \le 1024$, 2D unimodular
   determinants and semistability `(8.9)`, Evertse–Ferretti Theorem 3.1/3.3
   counts at $U_0 = 4096$ ($F_{9/4}(1) \le 2{,}962{,}160{,}865{,}076{,}388$,
   $F_{12/5}(1) \le 510{,}883{,}186{,}522{,}805$), and Evertse–Ferretti
   Theorem 8.1 counts at $U_0 = 2^{20}$ ($F_{9/4}(1) \le 1{,}730{,}067{,}152$,
   $F_{12/5}(1) \le 563{,}360{,}458$).
2. **Two-circuit crossing bound and ternary cancellation (Clause `(a2)`).**
   Verifies all exact 2-of-3 run-selection inequalities, $A > V$, the $465$
   valid profiles at $\epsilon = 127/2000$, certified 160-digit EF 8.1 count
   $F_{12/5}(2) \le 19{,}571{,}569{,}585{,}630$ ($D = 688{,}861{,}061$,
   $n_0 = 16$, $n_c = 32{,}025{,}590{,}349$, $n_I = 61$), EF 3.3 count
   $134{,}784{,}102{,}667{,}454{,}170{,}126$, the infinite tied-valuation
   family $g_1 = 2 \cdot 3^k - 2$ ($1 \le k \le 12$), exact integer witnesses
   `241 -> 181 -> 17` and `L13737` `1777 -> 1333 -> 125` ($V = 63$), exact
   $3^{2\mu}$ cancellation across all two-circuit arcs of $18$ hostile
   trajectories, and the rational crossing arcs `67/61 -> 1063/61` and
   `35/13 -> 115/13 -> 1087/13`.
3. **Cycle dominance thresholds (Clause `(b)`).** Verifies the `L328` height
   conversion and certifies every row of the $r = 1, 2, 3, 4$ EF 8.1 table
   (down to $m \ge 9{,}547{,}073{,}247$ at $r = 4$ and $9{,}553{,}172{,}188$ at
   $r = 1$, both $\ln m < 23$), the EF 3.3 $r = 1$ threshold
   $m \ge 8{,}451{,}179{,}317{,}364{,}063$ ($\ln m < 36.68$), and the mixed
   $12/5$ two-circuit threshold $m \ge 33{,}849{,}003{,}145{,}144$
   ($\ln m < 32$).
4. **Double-spike valley rigidity (Clause `(c)`).** Verifies the EF 3.1 count
   $338{,}048{,}105{,}508{,}788{,}526$ at $\alpha = \beta = 3/5$, the same-gap
   pair `(31, 2047)` at $b = 67$ and different-gap non-spacing pair `(31, 47)`,
   3D lift unimodular determinants, the exact critical-line complement
   recurrence $2 \ell_{b + 1} \equiv \ell_b + 2 \ell_1 \pmod{3^r}$ across
   $1 \le a \le 15, 1 \le r \le 11$ ($1 \le a \le 7, 1 \le r \le 6$ in `--quick`),
   all three finite critical-line witnesses `(362495, 2)`, `(1542655, 3)`,
   `(1572863, 4)` with actual integer predecessor circuits, and the
   primitive-root order $\operatorname{ord}_{3^r}(2) = 2 \cdot 3^{r - 1}$ for
   $1 \le r \le 12$.

**What the run cannot show.** The imported Diophantine theorems (Evertse–Ferretti
Theorems 3.1, 3.3, and 8.1; Corvaja–Zannier Subspace Theorem) and corpus claims
(`L3`, `L328`) rest on [the proof page](../_proof.md) and the cited sources.
