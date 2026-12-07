---
name: theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence
desc: |
  Exact Python int, Fraction, and sympy verification for L13616: singleton-gap
  word up to 2^18, 6560 brute-force checks of |S_m(N, w)| plus explicit
  non-alignable 5-subset witness, exact sympy nullspaces for (3X - 2) flooding
  on n in {27, 31, 63, 97}, and multi-octave resonance and rational-twin checks.
tags: []
sources: []
created: 2026-12-07T10:45:00Z
updated: 2026-12-07T10:45:00Z
---

# theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence

[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|..]]

[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs exact Python `int`, `Fraction`, and `sympy` rational
checks for
[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616]]:

1. **Singleton-gap model and all-good-octaves threshold (clause (a)).**
   Constructs the explicit singleton-gap word up to $2^{18}$ for both
   $c_1 = 1/10$ and $c_1 = 1/1000$, verifying all gaps have length $1$ and
   every tested window $[a, b)$ ($b \ge 2^{12}, L = b - a \ge b/2$) obeys
   $\rho([a, b)) \ge \frac{c_1}{2} \log_2 L$.
2. **Exact simultaneous-Dirichlet-grid count and non-alignable witness
   (clause (b)).** Verifies
   $|S_m(N, w)| = g(1 + 2\lfloor w(N/g) \rfloor) \le 2 w N + g$ by brute
   force on all $6{,}560$ triples $(N, m, w)$ with $N \in [20, 60]$,
   $1 \le m \le N$, $w \in \{1/5, 1/8, 1/13, 1/20\}$, and verifies an
   explicit non-alignable $5$-subset of $\{0, \dots, 250\}$ with zero
   aligning multipliers $m \in [1, 30]$ at $w = 1/12$.
3. **Exact `sympy` $(3 X - 2)$ Padé kernel flooding and multi-octave
   resonance/twins (clause (c)).** On real Collatz orbits
   $n \in \{27, 31, 63, 97\}$, verifies the exact $d = 1$ telescoping
   identity, computes exact rational nullspaces $\mathcal{K}_{D-1}(M_0)$ and
   $\mathcal{K}_D(M_0)$, verifies $(3 X - 2)\mathcal{K}_{D-1}(M_0) \subseteq \mathcal{K}_0(D)$
   with full rank $\dim \mathcal{K}_{D-1} \ge \dim \mathcal{K}_D - 2$,
   verifies persistent $q_0 = 2$ multi-octave double resonance across 5
   octaves, and checks the exact rational-twin telescoping congruence for
   `O^{12} E^8` ($k = 3$ gaps).

In `--quick` mode, the brute-force $|S_m(N, w)|$ sweep checks $N \in [20, 35]$
and Padé nullspaces check $n \in \{27, 31\}$; full mode completes in under
two seconds.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence/main.py
