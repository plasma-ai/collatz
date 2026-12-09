---
name: theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence
desc: |
  Exact integer, rational, and 120-dps mpmath interval verification for L13720:
  384-bit exact-integer Collatz-Wielandt proof of theta_*(mu_(2/3)) and
  P(16/25) < 33109/50000, exact even-moment roots a_1 and a_2, 384-bit minorant
  obstruction at s = 331/200, 111-subinterval Wiener sweep, Z = 2^54 continuum
  majorants, zero-import lower bounds, 1,753-digit witness, depth-34 joint
  induction, Gram saturation identity, curvature bounds, and dyadic-neighbor
  law.
tags: []
sources: []
created: 2026-12-08T14:38:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|..]]

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/main.py|main.py]]: Verification driver for L13720.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110–120 dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** Live **384-bit exact-integer Collatz–Wielandt**
   certification on the full circle $\mathbb{T}$ proving
   $P(p_* / 10^{25}) > 2/3 > P((p_* + 1) / 10^{25})$
   ($p_* = 6285604205100511081018240$) and $P(16/25) < 33109/50000$,
   plus exact rational verification of the secant slope $> 29/20$.
2. **Clause (b):** Exact even-moment identities $a_1 = 2/3$,
   $a_2 = (4 - 2\sqrt{2})/3$, $D_2(\nu_{1/4}) = 1$, exact active-subset
   zero-frequency identity $(5/8)^{|S|}$, and 110-dps enclosure of
   $\psi_{1/4}(1/5) = 0.14995737853394870625...$.
3. **Clause (c):** Live **384-bit exact-integer minorant supersolution**
   at $s = 331/200$, exact $Z$-weight Fourier positivity ($\widehat{Z} \ge 0$,
   $\widehat{Z}(0) = 1$), live 14-step interval transfer for
   $\theta_*(1/2) > 3/5$, 110-dps clipped-entropy lower roots
   ($> 1.668270112300$, $> 1.219047923783$, $r < 1$, $H(z) < \ln(3/2)$)
   and majorant root formulas ($< 1.683993121$, $< 1.294994024$,
   $< 1.064995086$); in default mode, live **111-subinterval exact Wiener
   sweep** across $0 < s \le 8/5$ and live 105-dps telescoping minorants
   for $\theta_*(1/4) > 204/125$ and $\theta_*(1/3) > 11/10$; and under
   `--all-heavy`, live replay of all three **$Z = 2^{54}$ fixed-point FFT
   continuum majorants**.
4. **Clause (d):** Live **120-dps evaluation of the explicit 1,753-digit
   witness** ($M_\infty = 7,119$, $L_{1/4}/M_\infty < 0.20565020$,
   $S/M_\infty < 0.05574900$), exact dyadic-neighbor defect law
   $J_0(v) + J_0(2 v) \ge \frac{1}{2}(M_\infty(v) + M_\infty(2 v))$
   across $1 \le v \le 500$ plus exponential test families, exact
   discrete Gram saturation identity
   $S(v) - M_\infty(v)/25 = \frac{3 N_2(v)}{25} + \frac{6 G(w)}{125}$ on
   $1 \le v \le 100$, exact 110-dps curvature bounds
   $\psi_{1/4}''(e) \in [-3\pi^2, 25\pi^2/32]$ and
   $(12\pi^2 + 48)/5 < 168/5$; and under `--all-heavy`, live replay of
   the full **depth-34 joint interval induction** (`counts[-6:] == [1598, 722, 300, 70, 8, 0]`)
   and its regenerated $> 10^{85}$ policy member ($M_\infty = 335$).

## What the run cannot show

Every finite certificate in L13720 is archived in [main.py](main.py).
Default mode completes in under 20 seconds (`--quick` under two seconds);
pass `--all-heavy` to also replay the two multi-dozen-second searches
(the three $Z = 2^{54}$ FFT continuum majorants and the full depth-34
joint interval induction) live from scratch. The analytic deductions
(Shmerkin 2019 Theorem 1.11, normalized block transfer stationarity, and
clipping error bounds) are checked by reading [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/main.py
```
