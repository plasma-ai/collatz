---
name: theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence
desc: |
  Zero-assert 256-bit flint.arb, exact int/Fraction, fmpq_mat, and SymPy
  verification for L13771 certifying the SymPy lifted Farkas identity (diff == 0)
  and K_v(6,1,0) = -0.5559496957..., stage intercept I_e > 3^(3e+1) > 2^(4e+3),
  width-2 filter (512-bit divisibility, two-ray positivity, c=-1 8q vs 6q),
  all 1,344 period-6/7/8 cone certificates (min 777 at N=1560, max 827),
  4,362 native runs, depth-2 sharpness, depth-7 floor, and zero-det controls.
tags: []
sources: []
created: 2026-12-10T07:18:00Z
updated: 2026-12-10T07:18:00Z
---

# theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence

[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|..]]

[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/main.py|main.py]]: Zero-assert 256-bit `flint.arb`, exact `int`/`Fraction`, `fmpq_mat`, and `SymPy` verification driver for L13771 Clauses (a)–(d).

***

The verification driver [main.py](main.py) uses 80-digit (> 260-bit) `flint.arb`
ball arithmetic, exact Python `int`/`Fraction` arithmetic, exact `flint.fmpq_mat`
RREF, and exact symbolic `SymPy` simplification (zero bare `assert`s) to check:

1. **Width-dependent plateau filter & boundary sharpness (Clause (a)):**
   certified `flint.arb` enclosures for $\alpha_0 = \log_2(27/16)$ and
   $4 - 3\alpha_0 = 1.7353374935095943...$, exact `fmpq_mat` RREF construction
   of a width-$2$ local filter on 9 stages (`[64, 66, 65, 64, 65, 66, 66, 64, 65]`),
   bit-by-bit parity cylinder replay and stage recurrence across all three
   carries $c \in \{1, -1, 5\}$, exact $2^{512}$ divisibility ($4 k d = 512$),
   two-ray positivity $(X_0, q) = (1, 0), (0, 1)$ for $c > 0$, and the sharp
   $c = -1$ boundary check ($X_0 = 8 q$ keeps $Y_i \ge q$ and positive growth,
   whereas $X_0 = 6 q$ drives $Y_1 < 0$).
2. **Exhaustive period-$6, 7, 8$ positive-cone certificates (Clause (b)):**
   self-certifying Gauss-reduced positive pairs $(a, b)$ satisfying $a > 0, b > 0$,
   and $a s + b \equiv 0 \pmod{2^N}$ across all `1,344` mask/carry combinations
   ($64 + 128 + 256$ masks $\times$ 3 carries on $4 \le t \le 27$; in `--quick`
   mode, all $192$ period-$6$ cases plus boundary masks of periods $7, 8$),
   verifying exact bit-floor distribution $\min = 777$ (at all-zero mask,
   $N = 1560$ bits) and $\max = 827$ on every period, plus bit-by-bit parity
   replay at odd denominator $q = 7$.
3. **Lifted degree-$1$ Farkas negative certificate & obstructions (Clause (c)):**
   exact symbolic `SymPy` identity verification (`diff == 0`) of the lifted
   degree-$1$ Farkas expansion of $K_v(6, 1, 0) - K_v(r, s, x)$, exact rational
   grid verification across endpoints $\alpha_0 \in \{3/4, 19/25\}$ (and
   $27^4 > 2^3 \cdot 16^4$, $27^{25} < 2^{19} \cdot 16^{25}$), 256-bit
   `flint.arb` enclosure $K_v(6, 1, 0) \in (-0.5559496958, -0.5559496957)$,
   oversized stage intercept $I_e > 3^{3 e + 1} > 2^{4 e + 3}$ for all
   $e \in \{2, 3, 4, 6, 20, 80\}$, and scalar growth-envelope countermodels
   $H_i = H_0 + i$ for $\mu \in \{1.46, 1.4409\}$.
4. **Sharp $[1/4, 1)$ true-trough correction, depth-$7$ floor, & zero-det
   controls (Clause (d)):** exact evaluation over $4{,}362$ native runs across
   all three maps ($21 \le n < 6000$, verifying $1/4 \le c_*/(d \cdot 2^S) < 1$
   and $x_j + d < 16(x_b + d)$ whenever $r_b \le 7$), constructive depth-$2$
   sharpness family `(1,) + (1, 0)*v + (1, 1, 0, 1)` attaining $c_* = d(4^v - 3^v)$
   for $v \in \{1, 2, 5, 20\}$ on all three carries, exact threshold
   $(3/2)^6 = 729/64 < 16 < 2187/128 = (3/2)^7$, and all three zero-determinant
   controls ($195 \to 55 \to 47$, $975 \to 275 \to 235$, $5 \to 5 \to 5$).

## What the run cannot show

The driver certifies all finite certificates, symbolic identities, exact
divisibility/positivity filters, and finite run censuses; the asymptotic
$d \to \infty$ plateau theorem, all-$e$ intercept inequality, and all-orbit
depth-$7$ obstruction are proved on [the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under ten seconds;
`--quick` takes under two seconds):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/evidence/main.py --quick
```
