---
name: theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence
desc: |
  Zero-assert flint.arb, exact int/Fraction, and sympy verification suite for
  L13759 verifying Syracuse level-1/2 laws and 1/sqrt(21) quadratic transform,
  periodic kernel (3), UB-free exact-integer K=2^19 minorant certificates for
  kappa_2..4 (< 0.046522..0.054488), 17-cycle ord_139(2)=138, small
  inverse-tree energies, exact Dirichlet cutoff (6) at X=128 (with 3x+5 hole),
  symbolic full row rank of Q - P_N(s), and 24-digit O/5O constants.
tags: []
sources: []
created: 2026-12-10T01:35:00Z
updated: 2026-12-10T01:35:00Z
---

# theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|..]]

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/main.py|main.py]]: Zero-assert `flint.arb`, exact `int`/`Fraction`, and `sympy` verification driver for L13759 Clauses (a)–(b).

***

The verification driver [main.py](main.py) uses 60–128-bit `flint.arb`/`acb`
ball arithmetic, exact Python `int`/`Fraction` arithmetic, exact 2-limb integer
norm bounds, and exact `sympy` rational linear algebra (zero bare `assert`s,
zero C signed-shift UB, zero uncertified floats, zero large binary assets) to
check:

1. **Syracuse phase decay and Gauss counterexample (Clause (a1)):** exact
   `Fraction` level-1 and level-2 collision/additive energies ($D = 5/3, A = 11/9$
   ternary; $D = 17/9, A = 521/405$ quinary; $D = 15/7$ on $\mathbb{Z}/9\mathbb{Z}$),
   `flint.acb` proof of $|\mathbb{E}[e_9(Z_2^2)]|^2 = 1/21$, height-tail ratio
   $2(3/4)^{12} < 8/15 < 2/3$, and the unit-supported Gauss counterexample at
   $N = 9, \beta = 1/2$.
2. **Exact periodic kernel `(3)` and UB-free minorant rate ceilings (Clause (a3)):**
   `flint.arb` evaluation of `(3)` at $p = 3, m = 3$
   ($B_{3, 2}(11) = 0.81819645...$, $B_{3, 3}(7) = 0.44533730...$); certified
   enclosures for $\kappa_2 = 0.046521559292... < 0.046522$,
   $\kappa_3 = 0.051015649541... < 0.051016$, and
   $\kappa_4 = 0.054487395551... < 0.054488$; and live UB-free exact-integer
   cell-minorant construction and verification (using 23-bit split exact floor
   division and 2-limb exact integer `hypot` bounds $g^2 \le x_r^2 + x_i^2 < (g+1)^2$)
   at full resolution $K = 2^{19}, H = 13, Q = 2^{30}$ matching all three
   exact numerators `561762230, 332736822, 154497294` and minimum vector
   entries `86026546, 59370774, 30039179` (`--quick` runs the live solver at
   $K = 2^{14}, H = 11$).
3. **Cycle counterexample and inverse-tree energies (Clause (a4)):** $17$-cycle
   on $3x - 1$ ($(S, K) = (11, 7)$, $\Delta = -139$, $C = 2363$,
   $\operatorname{ord}_{139}(2) = \operatorname{ord}_{139}(3) = 138$), rational
   cycle $3811/29$ on $3x + 1$ ($(65, 41)$, $\operatorname{ord}_{19}(2) = 18$,
   $\operatorname{ord}_{29}(2) = 28$), and exact inverse-tree energies
   $7/16 > 139/343$ at $(4, 16)$ vs $1/2 < 19/36$ at $(8, 8)$.
4. **Dirichlet transfer, barriers, and closed-form controls (Clause (b)):**
   exact `Fraction` cutoff identity `(6)` at $X = 128$, $k \in \{0, 1, 2\}$
   across all four maps (confirming the unique $(1, 1)$ hole $-3/2$ on
   $3x + 5$ $B(1)$), exact `sympy` full row rank of $Q - P_N(s)$ over
   $\mathbb{Q}$, finite dual self-loop witnesses for $k = 1..5$, and 24-digit
   `flint.arb` enclosures for $E_O, C, E_O + C = \frac{1}{2}\log(4/3)$, and
   $(E_O + C)/5$.

## What the run cannot show

The driver certifies all finite Syracuse laws, all three $K = 2^{19}$ cell
minorant certificates and rate ceilings $\kappa_2, \kappa_3, \kappa_4$, the
$p = 139$ full-group counterexample, exact finite Dirichlet transfers, and
symbolic full row rank; the asymptotic proofs (Clauses (a1)–(a3) and (b1)–(b2))
are proved on [the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under 5 seconds;
`--quick` takes under 1 second):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/evidence/main.py --quick
```
