---
name: theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence
desc: |
  Exact rational, int64-exact, and 110-dps mpmath interval verification
  for L13722: full 38-box / 4096-cell Pade cover and Hermite majorant
  (< 0.31984), full L = 6 degree-48 folded-superdigit convolution and
  five folded norm bounds (< 0.277809), full dyadic subdivision for the
  > 2775/10000 architecture barrier, exact additive energy E_k(l) =
  (2^k + 2)^l and sigma(1) > 11/40, certified tail-bounded P(8/9),
  Hankel divisibility, 4096-bit word W, 36/145 split check, and full
  2-period 8^5-step band discrepancy scan for dim_H > 5/6.
tags: []
sources: []
created: 2026-12-08T14:46:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|..]]

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/main.py|main.py]]: Complete verification driver for L13722.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic, `int64`-exact channel-normed convolution, and 110-dps
`mpmath.iv` interval arithmetic to verify every certificate of `L13722`:

1. **Clause (a):** Exact beta-integral Padé coefficients, remainder
   bounds, and cross-determinant nonvanishing at $z = 1/9$ for
   $T = 8 \dots 31$; prime-band divisibility at $(T, r, s) = (24, 10, 12)$;
   complete 38-box / 4,096-cell saddle-point certification
   ($\max(e + \alpha, v + \beta) < G$ and $G > 0$); and degree-$7$
   Hermite majorant $b_3$ yielding `< 31984/100000`.
2. **Clause (b):** Complete `int64`-exact $L = 6$ degree-$48$ folded
   superdigit convolution at $(p_1, p_2) = (40/13, 20/7)$, channel-norm
   bounds, all five exact rational folded $\ell^q$-norm inequalities
   yielding `< 277809/10^6`, exact Schlickewei separation inequalities
   on all four tapered terminal chunks and middle blocks, uniform-$q$
   taper limit $(\ell^q - 1)/(\ell^q - \ell)$ for $q > 1$, and complete
   dyadic rational subdivision certifying the `> 2775/10000`
   architecture barrier (full mode; skipped only in `--quick`).
3. **Clause (c):** Brute-force verification of $E_k(l) = (2^k + 2)^l$
   for $l = 1 \dots 4$, $k = 1, 2, 3$ (both integer and mod $8^l$),
   $40^{40} > 2^{26} 33^{33} 7^7$ ($\sigma(1) > 11/40$), and
   $\cot(\pi/16)/8 = 0.628417436515\dots > 5/8$.
4. **Clause (d):** Certified two-sided 110-dps enclosure of $P(8/9)$
   (including the omitted infinite tail factor
   $\prod_{j \ge 25}(1 - r^{2^j}) \in [1 - y/(1 - y), 1]$ with
   $y = r^{2^{25}}$), $B_D$, $C_* < 1/11$ ($9^{35} < 8^{33} \cdot 64^2$),
   $(25 / d_0^2)^{C_*} = 5.269650469093\dots$, $\varepsilon$, exact
   Hankel divisibility $D_M^{d - 1} \mid \Delta_d$ for $M = 4, d = 1 \dots 4$,
   explicit $4{,}096$-bit word $W$ (unique $3 K$ length-$160$ windows
   and forbidden $\mu^2$ markers on $[K, 2 K)$), exact `36/145`
   defect-split check and boundary witness $\theta = 36 \pm 36/145$,
   and complete 2-period $8^5$-step merged band discrepancy scan
   certifying the three 7-stage covering inequalities and
   $\dim_H \ge \log_B(B u) = 0.837483894236\dots > 5/6$.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/evidence/main.py
```
