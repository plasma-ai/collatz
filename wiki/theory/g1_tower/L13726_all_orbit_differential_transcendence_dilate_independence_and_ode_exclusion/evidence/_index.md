---
name: theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence
desc: |
  Pure-Python 100-digit mpmath.iv and exact integer/rational verification
  suite for L13726 checking 2-field integer-tail identities, compressed-forest
  mass bounds, 46/67 occupation gates, strict Pade-row gates for < 3.15582780,
  and live 50-run literal C = 1 Euclid replay.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|..]]

[[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 100-digit `mpmath.iv` interval
arithmetic and exact integer/rational arithmetic to verify:

1. Clause (a): exact $2$-field ($\mathbb{R} + \mathbb{Q}_2$) integer-tail
   identity $R_N(F) \in \mathbb{Z}$ and recurrence
   $2 R_{N+1}(F) = 3(R_N(F) - [X^N] F)$ on sample Collatz orbits, plus
   Lagrange-interpolation $3$-adic residue-class check on sample polynomials
   $A(Z)$.
2. Clause (b): exact identity $(1 - X) G(X) = 1 + 2 X(F(X) - x_0 - 1)$
   through degree $60$ and exact Hankel determinant $3$-adic valuation bound
   on sample orbit prefixes.
3. Clause (c): exact value-preserving redistribution identity
   $3^j q^{2 t_j} = 3^j q^{-h} q^{t_k}$ ($h = t_k - 2 t_j$), exact
   $U_2$ Eisenstein polynomial irreducibility/resultant check, and exact
   $46/67$ occupation-branch gate inequalities.
4. Clause (d): 100-digit verification of the strict single-entrance quadratic
   Padé row parameters and $C_{\mathrm{cert}} / \ln 2$ conversion, plus a
   live **50-run** literal $C = 1$ binary-splitting + Euclid shortest-vector
   replay certifying exact congruence $p \equiv X_N a \pmod{2^N}$ and
   unimodularity $|p b - r a| = 2^N$.

## What the run cannot show

To keep default verification under 5 seconds, [main.py](main.py) replays the
first 50 runs of the literal $C = 1$ word live and verifies the Padé-row
algebraic gates. The full 250-run literal $C = 1$ certificate
($d_{250} = 232{,}701$, $N = 7{,}475{,}709$ bits, $2{,}182{,}856$ Lehmer–Euclid
divisions, exact minimum odd-denominator height $3{,}737{,}853$ bits,
$\approx 33\text{s}$ runtime) and the full positive-Fourier cosine-grid
integration (`65536 + 1 + 65536` step integral certifying
$C_{\mathrm{cert}} = 3.15582779951075376491... < 3.15582780$,
$\approx 54\text{s}$ runtime) were independently verified separately.

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/evidence/main.py
```
