---
name: theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_refutation
desc: Exact rational counterexamples and the completion of a finite real survivor to an integer tail.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_refutation

***

Parity of a rational with odd denominator is its numerator parity in
lowest terms. The shortcut orbit of $Q=25/9$ is

$$
25/9,\ 14/3,\ 7/3,\ 4,\ 2,\ 1,\ 2,\ 1,\ldots.
$$

At the fixed ceiling $H=3$, direct exact evaluation gives:

| $N$ | $S_N$ | $T_N$ | $L_N$ | $\rho_N$ | $f_N$ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 2 | 1 | 1 |
| 1 | 1 | 1 | 4 | 2 | 1 |
| 2 | 1 | 1 | 4 | 1 | 1 |
| 3 | 2 | 7 | 6 | 4 | $25/9$ |

The boundary at $N=2$ has $\delta=2$, $v=3$, and $k=2$. Thus the
formula of [[theory/g1_tower/coherent_carry/L12607_full_height_cells/_index|L12607, used for the changing-terminal price]],
gives $\Delta f=16\cdot3/3-64\cdot2/9=16/9$.
For every $N\ge3$ the actual state $x_N$ is an integer, and

$$
0<x_N=\frac{3^{S_N}Q+T_N}{2^N}
\le\frac{3^{S_N}H+T_N}{2^N}<2^{L_N-N}.
$$

It is therefore the least suffix residue, so $f_N=Q$ at every later
clock. All candidates stay in $[1,3]$. No integer realizes the same
infinite word: if an integer $M$ did, then
$9M-25\equiv0\pmod{2^n}$ for every n, forcing $M=25/9$.
This word is eventually periodic with bounded pd depths, so is not H1.

More generally, suppose a finite set of consecutive tests through clock
N survives in the real interval. Choose $Q=f_N$. By equation (1) in
L12607, $Q$ has a power-of-three denominator and shares the word's
entire prefix through $L_N$. Its N-step state is the positive integer
$\rho_N$. Continue using that integer's actual shortcut orbit. Earlier
tests are unchanged because their total precisions are at most $L_N$.
For every later clock, positive affine slope and $Q\le H$ give the
same strict upper bound as above, so its candidate equals $Q$.
Thus every finite relaxed survivor has a rational completion with an
integer tail. The completing rational may depend on the chosen horizon.

For an exact larger-denominator witness take

$$
H=7,\qquad Q=\frac{234349595}{43046721}=\frac{234349595}{3^{16}}.
$$

The retained checker reconstructs its word from Q, verifies all tests
through clock 20, and checks $x_{20}=298$. The preceding argument then
proves survival at every later clock. This also refutes the proposed
bound of the denominator exponent by the bit length of H, since
$16>3$. It does not prove unbounded denominator exponents for a fixed H.
