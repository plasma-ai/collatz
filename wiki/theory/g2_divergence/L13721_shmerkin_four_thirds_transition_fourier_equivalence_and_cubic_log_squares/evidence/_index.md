---
name: theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13721:
  4/3 transition constants and fixed-E minimax bases, clustered square
  thickening margins, U(V) <-> F_(1/6)(V) and AP tail identities,
  H_(2/3) Fourier sandwich and Mahler slack b_0 > 0, and sharp 1 <-> 2
  harmonic-height and band-harmonic inequalities.
tags: []
sources: []
created: 2026-12-08T14:42:00Z
updated: 2026-12-08T14:42:00Z
---

# theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|..]]

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence/main.py|main.py]]: Verification driver for L13721.

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** 110-dps enclosures of $\tau_{\mathrm{cross}} = 1/\log_2(3/2) = 1.70951129...$
   and $2\kappa = 2/(2 - \alpha) = 4.81884167...$, fixed-$E$ minimax
   bases $\lambda_E < 4/3$ for $E = 1..5$, and exact binary-separation
   bound on sample orbits.
2. **Clause (b):** Exact clustered `L13543(a)` budget margins at
   $N = 2^{1000}$, $5\log_2(3/2) < 3$, $\sin^2(\pi/10) < 1/8$,
   $64/405 < 1/6$, exact $F_{1/6}(V) \le 5 U(V)$ and
   $U(V) \le 6 F_{1/6}(V)$ on test integer sets, and exact
   $G^r((m + h)^2) = (-2)^r (m/3^r)(m + 2 h)$ on divisible roots.
3. **Clause (c):** Exact Fourier sandwich
   $|\widehat{\nu_{1/3}}|^9 \le |\widehat{\mu_{2/3}}| \le |\widehat{\nu_{1/3}}|$
   across 500 grid points, Shmerkin $L^q$-dimension inequality
   $(1/3)^q + (2/3)^q \le (2/3)^{q - 1}$, and Mahler slack
   $b_0 = 49/80 - \sqrt{3/8} = 0.00012756... > 0$.
4. **Clause (d):** Exact sharp $1 \leftrightarrow 2$ harmonic-height
   equality, $\log_2(5/3) > \alpha \ln \alpha$, and live orbit checks
   of both the harmonic-height and band-harmonic inequalities.

## What the run cannot show

This driver checks all numerical constants, algebraic identities, and
finite-orbit controls in the proof of L13721; the asymptotic
probabilistic limits, Shmerkin (2019, Theorem 1.11), and
Evertse–Ferretti (2013, Theorem 3.1) deductions are proved on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence/main.py
```
