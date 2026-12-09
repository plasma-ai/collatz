---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence
desc: |
  Pure-Python 60-digit mpmath.iv, exact integer/Fraction, and archived C
  replay verification suite for L13732 checking e^(-I(sigma)), 1/(4 ln K_*),
  packing & Doeblin gates, exact T_1..T_8, live k = 4, 5 KL two-sided
  brackets, KL 19/21/22 coefficient directions & ratios, fast-clock height
  and band gates, all 12 averaged ceilings, typical-target tests, 4-map
  physical boxed scan, and optional full C replays (--replay-kl / --replay-clocks).
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|..]]

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py|main.py]]: Zero-assert 60-digit `mpmath.iv`, exact integer/Fraction, and archived C replay driver verifying L13732 Clauses (a)–(c).

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact `Fraction` / integer arithmetic (plus optional compiled C
replays) to verify:

1. **Clause (a1):** 60-digit certified enclosure for
   $1/(4\ln K_*) = 0.158979116626...$, exact linear-transport packing gates
   $8 g - 1/4096 > 2\sigma$ and $40 g - 1/4096 > 10\sigma$
   ($g = 2 - \sigma - 1/128$), and the Doeblin finite-mixing threshold
   $32(5/8)^{16} < 1/2$.
2. **Clause (a2):** 60-digit certified enclosure for
   $e^{-I(\sigma)} = 0.946504576832584198...$; exact `Fraction` computation
   of $\rho_k, f_k, A f_k$ for $k = 1..4$ confirming $\|f_{k+1}\|_1 = \|A f_k\|_1$,
   the exact signed-overlap drop identity, and
   $\|f_{k+1}\|_1 \le (1 - 2 T_k/5)\|f_k\|_1$; exact integer $U$-cycle
   recurrence confirming
   $\lfloor 10^6 T_k \rfloor = (500000, 200000, 250296, 217458, 188784, 159234, 142186, 129075)$
   for $k = 1..8$; and the exact collective exclusion inequality
   $18 U_0 \cdot 8 K (d + 1)[(3/8)^d + 24/(2^{1024}(2^{1024} - 24))] < 1/720$.
3. **Clause (b):** Live zero-float exact-integer two-sided KL operator
   brackets at $k = 4$ ($27$ rows, $0.6890 < \gamma_4 < 0.6892$) and $k = 5$
   ($81$ rows, $0.7335 < \gamma_5 < 0.7337$); 256-bit directed binary-root
   checks for all 6 Level-19 integer coefficients; exact integer power checks
   $C^q v^p \le/\ge D^q u^p$ for all 18 Level-21 and Level-22 reduced
   coefficients; and exact integer proof $3^{12} > 2^{19}$ and
   $7535^{12}\cdot 2^{19}\cdot 12^{12}\cdot 7^7 < 7967^{12}\cdot 19^{19}$
   certifying $\delta_{22}/\delta_{21} < 7535/7967 < e^{-I(\sigma)}$.
4. **Clause (c):** Exact low-clock integer height gates, high-clock slope and
   fair-intercept bounds ($1 - \sigma/2 > 20751/100000$), exact band $71/26$
   rational gates ($3^{142} > 2^{225}$, $G^{71} > 2^{910}$, and the
   $568$-th-power constant gate), all 12 averaged ceilings (6 ternary + 6
   quinary, including $\theta_{\max}(2) = 0.7987626528... < 4/5$), both
   typical-target rational tests ($\tau \in \{3, 7/2\}$), exact 4-map physical
   boxed scan at $b = 7, X = 7 \cdot 2^{12}$ across deadlines $24..48$,
   ternary simplex constant $\frac{4\ln 2}{3} > \frac{9}{10}$, and quinary
   separation constant $\frac{8\ln(5/4)}{5\ln 5}$.

## Full C certificate replays (archived inside `main.py`)

To keep default verification under 2 seconds, the three multi-threaded
zero-float C kernels (`KL_C_SOURCE`, `PRESSURE_C_SOURCE`, `BAND_C_SOURCE`)
and exact convex-secant-ray coverage checker are archived directly inside
[main.py](main.py) behind optional replay flags:

- `--replay-kl`: compiles and executes `KL_C_SOURCE` to live-verify `KL19_LO/HI`,
  `KL21_LO/HI` ($3{,}486{,}784{,}401$ rows), and `KL22_LO`
  ($10{,}460{,}353{,}203$ rows) in unrounded `__int128` arithmetic
  ($\approx 260\text{s}$ on 12 threads).
- `--replay-clocks`: compiles and executes `PRESSURE_C_SOURCE` (all 141
  unbanded pressure rows with 4 exact SHA-256 hashes + exact rational
  convex-secant-ray coverage for all 5 `(Z)` and 3 `(C)` clocks) and
  `BAND_C_SOURCE` (direct band $71/26$ floor $\ge 2^{-63} R^{7/8}$,
  $\approx 394\text{s}$ on 12 threads).
- `--replay-all`: runs both full C replay suites.

Run default verification from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py
```
