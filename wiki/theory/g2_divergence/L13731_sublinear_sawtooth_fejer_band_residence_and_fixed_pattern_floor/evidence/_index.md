---
name: theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/rational verification
  suite for L13731 checking (5/7) s*, Floor_Z(2/5), a_Z*, tightened
  L13633/L13634 roots, Raney rotation, and Minkowski Q_k.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|..]]

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational checks to verify:

1. Clause (a): certified interval enclosures for $s^*$ and
   $\frac{5}{7} s^* \in (0.4120361985, 0.4120361986) < 1/2$.
2. Clause (b): certified enclosures for
   $\mathrm{Floor}_{\mathbb{Z}}(2/5) = 0.5554213003...$ and
   $a_{\mathbb{Z}}^* \in (0.43091091, 0.43091092)$, exact finite Raney
   rotation check on $(\ell, k) = (14, 5)$, and exact tile one-count
   balancing across $t = 2..100$.
3. Clause (c): direct exact verification of the Minkowski inequality
   $Q_k(f + t\delta_{-1}) \le Q_k(f) + t$ on $\mathbb{Z}/2^r\mathbb{Z}$ for
   $r \in \{2, 3, 4\}$ and $k \in \{1, 2, 3\}$.
4. Clause (d): Base-3 algebraic drop-out check and live 60-digit interval
   verification of both endpoints of the tightened Base-2 spectral bracket
   $a_{\mathrm{int}}^* \in (0.4325111055, 0.4325111056)$ and
   $a_{\mathrm{menu}}^* \in (0.4327130022, 0.4327130023)$ directly against
   `L13633`'s retained 420-pair spectral JSON.

## What the run cannot show

The script checks finite small-order instances of Raney rotation and
Minkowski's inequality alongside rigorous interval enclosures for every
analytic constant and retained spectral-menu pair; the asymptotic diagonalization
in Clause (a) and uniform-in-$u$ Hoeffding/Hölder arguments in Clauses (b)–(c)
are proved analytically on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/main.py
```
