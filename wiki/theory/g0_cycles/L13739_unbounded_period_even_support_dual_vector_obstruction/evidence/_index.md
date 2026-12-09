---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence
desc: |
  Exact integer, meet-in-the-middle, and flint.arb checks for L13739:
  exhaustive support r = 2, 4, 6 search on the (65, 41) 4-run witness
  (max v_2 = 24, 26, 29), wrap-parity witnesses 23/5 and 3x - 1 through 17
  (74/138 in slab, all 0), and upper convergent/semiconvergent verification on
  five cells up to (114208327604, 72057431991).
tags: []
sources: []
created: 2026-12-09T02:25:31Z
updated: 2026-12-09T08:21:24Z
---

# theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|..]]

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py|main.py]]: Exact integer and flint.arb verification driver for L13739.

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/_index|verify/]]: Independent verification records for L13739: refutation_review/ holds the
fresh-context refutation-charge whole-claim review of the claim as frozen on
2026-12-09T07:01:31Z (verdict refutation-failed; grade pass, tier 1 warranted
with zero subject patches and immateriality ruling on exposure F1), the record
L13739's tier 1 cites.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py
```

Exit status 0 means every check passed. Both default and `--quick` modes finish
in under two seconds using exact Python integers and 120-digit `flint.arb`
certified ball arithmetic.

**What is checked.**

1. **Analytic constants of Clause `(a1)`.** Verifies the exact integer bound
   $8 \cdot 9^{20} < 10^{20}$ (giving $(9/10)^{20} < 2^{-3}$), the union-bound
   coefficient $\sum_{r = 1}^6 2^{r - 1} / r! = 143/45 < 4$, the densities
   $6/7 \in (1/10, 9/10)$ and $(16/\theta - 6)/7 \in (1/10, 9/10)$, the
   exponential height rate $\frac{3}{8} \log_2 3 - \frac{1}{2} > 9/100$, and
   the length threshold $M = \lceil 160 \log_2(2 n) \rceil \le \lceil n / 6 \rceil$
   at $n = 16000$.
2. **Exhaustive `r = 2, 4, 6` check on the `(65, 41)` 4-run witness (Clause `(a2)`).**
   Verifies primitivity, `(V2)` at every odd-run head, exact
   $q = D = 420491770248316829$, exact $H$ and $H_{\mathrm{odd}}$, oddness of
   every coordinate of $X_{\mathrm{odd}}$, zero vanishing sums over all
   supports of size $r \in \{2, 4, 6\}$ (checked exhaustively via exact
   meet-in-the-middle modulo $2^{M_0}$ and also confirmed directly on all
   $r = 2, 4$ supports in full mode), exact maxima $v_2 = 24, 26, 29$, and
   strict inequalities $2^{24} < 2 H_{\mathrm{odd}} < 2 H$,
   $2^{26} < 4 H_{\mathrm{odd}} < 4 H$, and $2^{29} < 6 H_{\mathrm{odd}} < 6 H$.
3. **Wrap-parity witnesses (Clause `(b1)`).** Verifies the congruence and
   parity identities over all $t \in \{0, \dots, D - 1\}$ on `23/5` (`11010`,
   centered residues `(1, -1, 2)` at $t = 1$ with sum $2$) and on the $3x - 1$
   cycle through `17` (`11110111000`, $D = 139$, exactly $74$ of $138$ nonzero
   multipliers in $|S(t)| < 1$, all $74$ vanishing).
4. **Best-approximation multi-cut cells (Clause `(b2)`).** Certifies via
   120-digit `flint.arb` continued-fraction expansion of $\log_2 3$ that
   `(27, 17)`, `(46, 29)`, `(65, 41)`, `semi(7+18) = (19457, 12276)`, and
   `semi(21+1) = (114208327604, 72057431991)` are exact upper convergents or
   upper semiconvergents, and additionally verifies by direct brute-force
   partition check that no positive-conductor $h \ge 2$ split exists on
   `(27, 17)`, `(46, 29)`, `(65, 41)` and no $h = 2$ split exists on `(19457, 12276)`.

**What the run cannot show.** Clause `(a1)` is an infinite probabilistic
existence theorem over arbitrarily large upper convergents; the script checks
its explicit constants and finite witnesses, while the asymptotic existence
argument rests on [the proof page](../_proof.md).
