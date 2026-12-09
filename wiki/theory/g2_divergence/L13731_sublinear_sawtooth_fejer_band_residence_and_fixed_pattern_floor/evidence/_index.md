---
name: theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/rational verification
  suite for L13731 checking (5/7) s*, Floor_Z(2/5), a_Z*, arbitrary-u tail
  padding, Raney rotation, 60-digit interval Minkowski Q_k under lambda^(r R_r),
  infinite-k universal integer-order a_int* with analytic k >= 40 tail bound,
  and exhaustive comparison across all 420 records in L13633's spectral menu.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|..]]

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/main.py|main.py]]: Pure-Python 60-digit `mpmath.iv` and exact integer/rational verification driver for `L13731`.

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational checks to verify:

1. Clause (a): certified interval enclosures for $s^*$ and
   $\frac{5}{7} s^* \in (0.4120361985, 0.4120361986) < 1/2$.
2. Clause (b): certified enclosures for
   $\mathrm{Floor}_{\mathbb{Z}}(2/5) = 0.5554213003...$ and
   $a_{\mathbb{Z}}^* \in (0.43091091, 0.43091092)$, exact finite Raney
   rotation check on $(\ell, k) = (14, 5)$, exact tile one-count balancing
   across $t = 2..119$, and arbitrary-$u$ tail-padding feasibility
   ($m_{\mathrm{tail}} r \le \lfloor p_0 b \rfloor < b$) for $r \ge 7$ and
   all $b \in [5 r, 10 r)$.
3. Clause (c): rigorous 60-digit `mpmath.iv` verification of Minkowski's
   inequality $Q_k(f + t\delta_{-1}) \le Q_k(f) + t$ on $\mathbb{Z}/2^r\mathbb{Z}$
   for $r \in \{2, 3, 4\}$ and $k \in \{1, 2, 3\}$ under the $\lambda^{r R_r}$
   normalization, plus the $k = 1, z = 1, \lambda = 4$ limit check.
4. Clause (d): Base-3 algebraic drop-out check, certified infinite-$k$
   universal integer-order lower bound $a_{\mathrm{int}}^* \in (0.4325111055, 0.4325111056)$
   via explicit $k = 1..60$ scan plus the analytic $k \ge 40$ tail bound
   $(40/41) H(a_0)$, and exhaustive evaluation across all 420 retained
   records in `L13633`'s spectral JSON certifying that $(10, 29/50)$ attains
   $a_{\mathrm{menu}}^* \in (0.4327130022, 0.4327130023)$ and $(14, 16/25)$
   attains $0.55697115638...$ at $a_0 = 2/5$.

## What the run cannot show

The script checks finite small-order instances of Raney rotation and
Minkowski's inequality alongside rigorous interval enclosures for every
analytic constant and all 420 retained spectral-menu pairs; the asymptotic
diagonalization in Clause (a) and uniform-in-$u$ Hoeffding/Hölder arguments
in Clauses (b)–(c) are proved analytically on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/main.py
```
