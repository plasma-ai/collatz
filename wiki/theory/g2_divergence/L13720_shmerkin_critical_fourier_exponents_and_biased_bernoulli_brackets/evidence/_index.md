---
name: theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13720:
  critical exponent theta_*(mu_(2/3)) = 0.6285604205100511081018240...,
  exact even-moment roots a_1 and a_2, collapsed biased brackets
  1.668270112300 < theta_*(1/4) < 1.683993121 and 1.219047923783 <
  theta_*(1/3) < 1.294994024, second-derivative curvature bounds, and
  the exact dyadic-neighbor defect law across v = 1..500.
tags: []
sources: []
created: 2026-12-08T14:38:00Z
updated: 2026-12-08T14:38:00Z
---

# theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|..]]

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/main.py|main.py]]: Verification driver for L13720.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** 110-dps transfer-operator check of
   $\theta_*(\mu_{2/3}) = 0.6285604205100511081018240...$ via
   cosine-Galerkin discretization, plus the secant slope $> 29/20$ from
   $P(16/25) < 33109/50000$.
2. **Clause (b):** Exact even-moment identities $a_1 = 2/3$,
   $a_2 = (4 - 2\sqrt{2})/3$, $D_2(\nu_{1/4}) = 1$, and exact
   evaluation of $\psi_{1/4}(1/5) = 0.14995737853394870625...$.
3. **Clause (c):** 110-dps verification of the normalized majorant
   upper-root formulas ($< 1.683993121$, $< 1.294994024$,
   $< 1.064995086$) and the clipped-entropy lower roots
   ($> 1.668270112300$, $> 1.219047923783$, with $H(z) < \ln(3/2)$),
   plus the $Z$-weight Fourier positivity ($\widehat{Z} \ge 0$,
   $\widehat{Z}(0) = 1$).
4. **Clause (d):** Exact algebraic verification of
   $J_0(v) + J_0(2 v) \ge \frac{1}{2}(M_\infty(v) + M_\infty(2 v))$
   for all $1 \le v \le 500$, exact discrete Gram saturation identity
   $S(v) - M_\infty(v)/25 = \frac{3 N_2(v)}{25} + \frac{6 G(w)}{125}$
   on sample integers, and $\max \psi_{1/4}''(e) < 168/5$.

## What the run cannot show

To keep default evidence replay under five seconds, this driver does
not re-run the multi-minute $Z = 2^{54}$ fixed-point FFT continuum
majorants, the 384-bit exact integer minorant supersolution at
$s = 331/200$, the full 111-subinterval Wiener autocorrelation sweep,
the depth-34 full-class interval induction (clearing depths `29..34`
with pending counts `[1598, 722, 300, 70, 8, 0]`), or the 1,753-digit
integer evaluation ($M = 7,119$). Those finite certificates were
independently verified at 110–120 dps during development.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/main.py
```
