---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification
  suite for L13734 checking K_* - 1, C_*, delta_(1/16), reverse-gap max-atom
  <= (2/3)^r, exact fair gradient maxima for ell = 1..20, large-d coupling
  identity, TV = 1 local wall for j = 1..5, genuine theta = 1/16 fertile
  heads, exact marginal arrival-time kernel identity on actual tau_1, and
  recentering congruences.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|..]]

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py|main.py]]: Zero-assert 60-digit `mpmath.iv` and exact integer/Fraction verification driver for L13734 Clauses (a)–(d).

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational checks to verify:

1. **Clauses (a) & (c):** 60-digit certified enclosures for
   $K_* - 1 = 3.818841679306...$, $C_* = 8.383067881709...$,
   $P_{1/16} = 0.591496... > 1/2$, and $\delta_{1/16} = 0.024292...$; exact
   reverse-gap residue max-atom bound $\max_x \Pr(Y_r \equiv x \bmod 3^r) \le (2/3)^r$
   for $r = 1..3$; and exact verification of the `(a2)` recentering congruence
   on `4,440` pairs (`1,480` per carry $c \in \{+1, -1, +5\}$) including exact
   mod-$5$ comparison cancellation for $c = +5$.
2. **Clause (c2):** exact global fair branch-gradient check at $(1, +1)$ for
   $\ell = 1..20$ (beating $2^\ell - \binom{\ell}{\lfloor \ell/2 \rfloor}$ at
   every $\ell$), carry conjugation across $c \in \{+1, -1, +5\}$, exact
   large-$d$ coupling identity on $I = c(3^d - 1)/2$ (`J = 0` for even $d$,
   `J = -2 c` for odd $d$), and exact TV $= 1$ disjoint-support recovery of
   $q_0$ from $c^{-1} 2^j I_j \bmod 3^j$ for $j = 1..5$ across all three
   carries $c \in \{+1, -1, +5\}$.
3. **Clause (d):** live exact verification of three genuine $\theta = 1/16$
   fertile heads `(+1, 8400511)`, `(-1, 24473)`, `(+5, 71099)` and the exact
   marginal arrival-time kernel identity on **actual** $\tau_1$ (stopping at
   $1$, exactly $H$ steps, and using the actual first tilted minimizer
   $z \in R$ with $r < 17(k + 4)$) at `(k, h) in {(3, 8), (5, 20), (7, 40)}`
   across all three carries $c \in \{+1, -1, +5\}$, verifying the exact
   rational equality $\Pr_{I_k}(\tau_1(n) > h) = \sum_{z \in R} \frac{1}{2^k} \sum_r A_{k z r}\mathbf{1}_{\{r + \tau_1(z) > h\}}$.

## What the run cannot show

The script certifies all analytic constants, reverse-gap max-atom bounds,
recentering congruences, exact fair gradient maxima through $\ell = 20$, the
TV $= 1$ local wall, genuine fertile heads, and exact finite-scale kernel
identities live; the asymptotic dual-partition entropy bounds, shift-RMS
coupling, Evertse–Schlickewei (2002) Theorem 3.1 linear-lag deduction, and
postcritical high-component order are proved on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py
```
