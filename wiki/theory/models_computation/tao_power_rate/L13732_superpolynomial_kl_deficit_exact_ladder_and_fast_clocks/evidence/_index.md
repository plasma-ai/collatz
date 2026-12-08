---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification
  suite for L13732 checking e^(-I(sigma)), 1/(4 ln K_*), clock-2 ceiling
  < 4/5 and clocks 9/4..4, 7535/7967 < e^(-I(sigma)), exact stationary
  overlap T_1..T_3, and small-level KL operator brackets.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_index|..]]

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact `Fraction` / integer arithmetic to verify:

1. Clause (a): 60-digit certified enclosures for
   $e^{-I(\sigma)} = 0.946504576832584198...$ and
   $1/(4\ln K_*) = 0.158979116626...$, plus exact `Fraction` computation
   of $\rho_k, f_k, A f_k$ for $k = 1..4$ confirming
   $\|f_{k+1}\|_1 = \|A f_k\|_1$, exact overlap drop, and
   $\lfloor 10^6 T_k \rfloor = (500000, 200000, 250296)$ for $k = 1, 2, 3$.
2. Clause (b): exact integer proof $3^{12} > 2^{19}$ and
   $7535^{12}\cdot 2^{19}\cdot 12^{12}\cdot 7^7 < 7967^{12}\cdot 19^{19}$
   certifying $7535/7967 < e^{-I(\sigma)}$, plus small-level ($k = 4, 5$)
   exact KL operator subsolution check.
3. Clause (c): 60-digit averaged fast-clock ceilings for `3x+1`
   ($\theta_{\max}(2) = 0.7987626528... < 4/5$, plus clocks `9/4, 5/2, 3, 7/2, 4`),
   ternary simplex inequality $\frac{4\ln 2}{3} > \frac{9}{10}$, and
   quinary separation constant $\frac{8\ln(5/4)}{5\ln 5}$.

## What the run cannot show

To keep default verification under 5 seconds, [main.py](main.py) checks all
analytic constants, exact stationary overlap for $k = 1..4$, small-level KL
brackets, and fast-clock ceilings live. The full zero-float C replays for
KL levels 19, 21 (`3.486B` rows), and 22 (`10.460B` rows, $\approx 260\text{s}$)
and all 141 unbanded pressure rows + band `71/26` ($\approx 394\text{s}$)
were independently verified separately.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py
```
