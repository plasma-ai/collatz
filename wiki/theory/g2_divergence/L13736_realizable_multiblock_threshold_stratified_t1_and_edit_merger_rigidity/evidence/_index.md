---
name: theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence
desc: |
  Pure-Python exact rational and 110-dps outward mpmath.iv checks for L13736:
  hybrid L13587 threshold gap 706187 / 10^15, realizable obstruction
  inequalities, exact L = 2 s = 3 T1 zero-mode Parseval, ternary suffix
  saving > 1/20, exact k = 8186 3-block automaton transition identities and
  physical mergers across c in {1, -1, 5}, and exact mod-256 additive-energy
  ratios < 2/3 and < 1.226868 exponent certificate.
tags: []
sources: []
created: 2026-12-08T15:11:51Z
updated: 2026-12-08T15:11:51Z
---

# theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/_index|..]]

[[theory/g2_divergence/L13736_realizable_multiblock_threshold_stratified_t1_and_edit_merger_rigidity/evidence/main.py|main.py]]: ...

***

## What `main.py` checks

1. **Hybrid `L13587` threshold gap and obstruction arithmetic (Clause (a)).** Exact `Fraction` and integer checks confirm $0.113025579 - 0.113025578293813 = 706187 / 10^{15} < 7.07 \times 10^{-10}$, $499999999999 / 10^{12} < 1/2$, $2^{52} \cdot 11^{64} < 20^{64}$, and $54/(64 \cdot 2^{52}) < 10^{-15}$.
2. **Physical-shell $T_1$ Parseval, ternary suffix saving, and moment thresholds (Clause (b)).**
   - Direct enumeration of the $L = 2, s = 3, c = 1$ odd counts confirms exact zero-mode Parseval $\mathbb{E}[D^2] - Z_s^2 = \sum_{r=1}^{H-1} |\hat{f}(r)|^2$.
   - 110-dps outward `mpmath.iv` confirms $(p - 1)(\gamma - 1)(1 - H_2(1/\log_2 3)) > 1/20$ at $(p, \gamma) = (3, 3/2)$.
   - Exact ordering checks verify the $9$-level Perron bound $4/3 < 1.334512137$, survival thresholds $0.06669304 < 0.30108488 < 0.42208608 < 0.48279787$, and all-cut thresholds $4/3 < 15/11 < 37/24 < 1.5437927515047510...$.
3. **Zero-import $k = 8186$ 3-block automaton and physical trajectories (Clause (c)).**
   - Direct exact integer evaluation of $C(u)$ and $C(v)$ for all three automaton blocks (High: len $8192$, wt $8188$; Low: len $8$, wt $3$; Exit: len $4$, wt $1$) verifies $3^{a(u)} d + C(u) - C(v) = 2^{|u|} e$ identically.
   - Exact integer check $3^{63} < 2^{100}$ confirms $> 2/5$ aligned $64$-cell coverage.
   - Direct $q = 60$ Collatz trajectory simulation verifies physical merger for $(844992, 31295) \to 1$ ($c = 1$), $(39744, 1473) \to 17$ ($c = -1$), and $(686016, 25403) \to 31$ ($c = 5$).
4. **Canonical $24/25$ additive-energy ratios and exponent bound (Clause (d)).** Exact `Fraction` checks verify both mod-$256$ ratios are strictly below $2/3$, and 110-dps outward `mpmath.iv` + exact integer checks confirm $\frac{9}{4} e_{\mathrm{can}} - \frac{3}{1280}\log_2(3/2) < 1.226868$ together with $\binom{64}{24}^3 > 2^{160}$ and $3^5 < 2^8$.

## What the run cannot show

- This fast pure-Python verifier does not replay the $17{,}193$-box simplex bisection, the $M = 59{,}049$ inverse Perron matrix iteration, the exhaustive $L \le 24$ C moment-polynomial streams, or the full mod-$256$ $64$-cell additive-energy enumeration; those are verified offline by the compiled certificate suite.
- Asymptotic onsets in Clause (a) (upper pass), Clause (c)(1)–(2), and Clause (d)(1) are non-effective via `L13587`, Corvaja-Zannier (2005), and Ru-Vojta (1997) / Vojta (1999, Theorem 7.7).
