---
name: theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_proof
desc: "Integral twisted differences, the height-switch threshold, and a finite graph covering all word lengths at each stated height."
tags: []
sources: []
created: 2026-10-25T02:03:51Z
updated: 2026-10-25T02:03:51Z
---

# theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_proof

***

Suppose $M\mid\rho(w)$. Set $x_i=\rho(\sigma^iw)/(DM)$,
$m_i=\min(h_i,0)$ and

$$
U_i=2^{-m_i}(x_i-2^{h_i}x_{i+t}),\qquad
\alpha_i=e_i+m_{i+1}-m_i.
$$

By [[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069's integrality equivalence]],
every $U_i$ is an integer. Each $x_i$ is a rational 2-adic unit:
its numerator and denominator are odd. Since $H>0$, the expression
for $U_i$ has one odd and one even term in the localization at 2.
Thus $U_i$ is odd, in particular nonzero. Write
$s_i=\operatorname{sign}(h_i)$ and $L=2^H-1$. Direct subtraction gives

$$
2^{\alpha_i}U_{i+1}=3U_i-s_iL,\qquad
U_{i+t}=-U_i,\qquad s_{i+t}=-s_i,\qquad
\sum_{j<t}\alpha_{i+j}=a. \tag{1}
$$

The relation $h_{i+1}-h_i=e_{i+t}-e_i$ shows that
$\alpha_i\ge1$. If $s_{i+1}=s_i$, both paired letters equal
$\alpha_i$. If the sign changes, those letters are
$\alpha_i+H$ and $\alpha_i-H$, in one order. Therefore

$$
s_{i+1}\ne s_i\quad\Longrightarrow\quad\alpha_i\ge H+1. \tag{2}
$$

Unrolling (1) for $t$ steps shows that $M U_i$ is a multiple of $L$.
Let $b=3^{\nu_3(L)}$ and $c=L/b$. Since $3\nmid M$, it follows
that $b\mid U_i$. Define the nonzero odd integer

$$
W_i=s_iU_i/b.
$$

Multiplying (1) by $s_{i+1}/b$ gives

$$
W_{i+1}=\varepsilon_i\frac{3W_i-c}{2^{\alpha_i}},\qquad
\varepsilon_i=s_{i+1}s_i\in\{1,-1\}. \tag{3}
$$

Here $3\nmid c$, so $3W_i-c$ cannot vanish. Oddness fixes
$\alpha_i=\nu_2(3W_i-c)$. The choice $\varepsilon_i=-1$
is permitted only when this valuation exceeds $H$, by (2).
Equation (3) is a graph overapproximation: it retains every source
transition, including any extra transitions that fail other lift conditions.
Such extra transitions can weaken an exclusion but cannot invalidate it.

The sequence $U$ has a positive-to-negative crossing, since it is
nonzero and antiperiodic. At such an index, (1) forces $s_i=1$ and
$0<3U_i<L$. Thus the graph walk visits an odd seed

$$
1\le W_i<c/3. \tag{4}
$$

Furthermore $W_{i+t}=W_i$, and the product of the $t$ signs
$\varepsilon_i$ is $-1$. The walk is closed and contains a sign-reversing
edge. In particular that edge lies on a directed cycle reachable from a seed.

For each $1\le H\le20$, the evidence entry point starts with all seeds
in (4), inserts both successors permitted by (3), and continues until
the reachable vertex set is closed. It verifies closure, the exact integer
transition formulas, and the absence of a return path from the end to the
start of every sign-reversing edge. No such edge lies on a directed cycle.
This contradicts the required closed walk. The finite certificate covers
all $t,a$ and all positive words at each stated $H$; no period bound occurs.

| $H$ | $c$ | Reachable vertices | Sign-reversing edges |
| --- | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 |
| 2 | 1 | 0 | 0 |
| 3 | 7 | 4 | 0 |
| 4 | 5 | 2 | 0 |
| 5 | 31 | 23 | 1 |
| 6 | 7 | 4 | 0 |
| 7 | 127 | 119 | 1 |
| 8 | 85 | 89 | 0 |
| 9 | 511 | 431 | 0 |
| 10 | 341 | 320 | 0 |
| 11 | 2047 | 1853 | 1 |
| 12 | 455 | 396 | 0 |
| 13 | 8191 | 7111 | 2 |
| 14 | 5461 | 5031 | 1 |
| 15 | 32767 | 29287 | 0 |
| 16 | 21845 | 19490 | 0 |
| 17 | 131071 | 118385 | 2 |
| 18 | 9709 | 8673 | 0 |
| 19 | 524287 | 469889 | 1 |
| 20 | 349525 | 313981 | 1 |

The two smallest cases left by the separate sum and difference gcd tests
are particularly transparent. For $H=4$, the only seed is 1 and the graph is
$1\to-1\to-1$, with valuations 1 and 3, both below 5.
For $H=6$, it is $1\to-1\to-5\to-11\to-5$, with valuations
$2,1,1,3$, all below 7. Neither graph ever permits a height-sign reversal.
For $H=5$ a reversal is permitted at $-11\to1$ with valuation 6,
but 1 cannot return to $-11$. Excluding all large valuations would therefore
be stronger than the proved graph condition and is unnecessary.

## Scope and controls

The finite graph closure has no asserted extension to arbitrary $H$.
For changing magnitudes, both $c$ and the scaling $b$ can change; (3)
with fixed $c$ is then not the source recurrence.

The multiplier 3 and literal forcing $+1$ enter (1). With forcing $d$,
the term $s_iL$ is replaced by $d s_iL$, and the transition has
$3W_i-dc$, with crossing seeds $0<3W_i<dc$. The positive integer
$3x+59$ cycle with word $(1,1,1,1,1,5)$ has constant $H=2$ and
survives that changed graph. It does not satisfy $M\mid\rho(w)$
for the forcing-one numerator. The evidence checks this control explicitly.

The primitive negative $3x+1$ controls have totals $(1,1),(2,3),(7,11)$,
and the $5x+1$ controls through 13 and 17 have totals $(3,7)$.
None is an even-even primitive word. Any repetition making both totals even
has a half shift equal to a whole number of primitive periods, hence $h=0$.
Negating the negative controls gives the $3x-1$ controls, with the same
failure of the $H>0$ hypothesis; multiplier 5 also changes (1).
