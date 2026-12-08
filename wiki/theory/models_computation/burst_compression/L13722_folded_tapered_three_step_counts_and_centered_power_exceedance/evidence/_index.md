---
name: theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13722:
  beta-integral Pade forms and Hermite majorant (< 0.31984), taper
  ceiling and barrier constants, exact physical additive energy
  E_k(l) = (2^k + 2)^l and sigma(1) > 11/40, Hankel divisibility and
  C_* < 1/11 exceedance constants, and Hausdorff dimension > 5/6.
tags: []
sources: []
created: 2026-12-08T14:46:00Z
updated: 2026-12-08T14:46:00Z
---

# theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|..]]

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/main.py|main.py]]: Verification driver for L13722.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Exact beta-integral Padé coefficients and
   cross-determinant nonvanishing at $z = 1/9$ for $T = 8..16$,
   prime-band divisibility at $(T, r, s) = (24, 10, 12)$, and degree-7
   Hermite majorant $b_3$ yielding `< 31984/100000`.
2. **Clause (b):** Exact taper inequalities $u \log_8 9 + v < k s$ on
   the four terminal chunks `(1355125, 1431882, 1512986, 1598684)` and
   $27 m / 35 \log 9 < k \log 8$, plus the uniform-$q$ taper limit
   $(\ell^q - 1)/(\ell^q - \ell)$.
3. **Clause (c):** Brute-force verification of $E_k(l) = (2^k + 2)^l$
   for $l = 1..4$, $k = 1, 2, 3$ (both integer and mod $8^l$),
   $40^{40} > 2^{26} 33^{33} 7^7$ ($\sigma(1) > 11/40$), and
   $\cot(\pi/16)/8 = 0.628417436515... > 5/8$.
4. **Clause (d):** 110-dps enclosures of $P(8/9) = 0.004427485744...$,
   $B_D = 0.062469253571...$, $C_* = 0.090063868375... < 1/11$
   ($9^{35} < 8^{33} \cdot 64^2$), $(25/d_0^2)^{C_*} = 5.269650469093...$,
   $\varepsilon = 0.000007913314...$, exact Hankel divisibility
   $D_M^{d - 1} \mid \Delta_d$ for $M = 4, d = 1..4$, and
   $s = \log_B(B u) = 0.837483894236... > 5/6$.

## What the run cannot show

To keep default evidence replay under five seconds, this driver does
not re-run the full 38-box / 4,096-cell saddle-point sweep of Clause
(a), the `int64` $L = 6$ degree-48 folded-superdigit convolution of
Clause (b)(i), the full dyadic rational subdivision certifying the
`> 2775/10000` architecture barrier of Clause (b)(ii), or the
two-period $8^5$-step merged band discrepancy scan of Clause (d)(iii).
Those finite certificates were independently verified under `-O` during
development.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/main.py
```
