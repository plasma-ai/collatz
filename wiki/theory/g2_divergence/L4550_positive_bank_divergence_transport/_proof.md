---
name: theory/g2_divergence/L4550_positive_bank_divergence_transport/_proof
title: "Positive-bank comparison from bounded odd-count discrepancy \u2014 proof"
desc: "Exact argument and limitations of L4550."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:40:00Z
---

# Positive-bank comparison from bounded odd-count discrepancy — proof

***

Let $\epsilon_t\in\{0,1\}$ and let
$x_{t+1}=(3^{\epsilon_t}x_t+\epsilon_t)/2$, with $x_0>0$.
Write $P_t=3^{O_t}/2^t$, $r_t=1/P_t$. The exact affine iteration is

$$x_t=P_t(x_0+S_t),\qquad
S_t=\sum_{i<t}\frac{\epsilon_i}{2P_{i+1}}.$$

Since $r_{i+1}=2r_i/3^{\epsilon_i}$, one has
$r_{i+1}-r_i=r_i-(4/3)\epsilon_i r_i$ and
$\epsilon_i/(2P_{i+1})=\epsilon_i r_i/3$. Summation gives

$$S_t=\frac14\left(\sum_{i<t}r_i-r_t+1\right),\qquad
4x_t+1=P_t\left(4x_0+1+\sum_{i<t}r_i\right).$$

Every term in the last bank is positive. Bounded odd-count discrepancy
places $P_y/P_x$ and $r_y/r_x$ in $[K^{-1},K]$. If
$R_t=\sum_{i<t}r_x(i)$, the ratio of the two banks is between
$K^{-1}\min(1,B/A)$ and $K\max(1,B/A)$. Multiplying by the multiplier
ratio proves the two stated inequalities, including $t=0$. The constants
are finite and positive, so they prove the divergence equivalence.
An eventual count bound suffices by restarting both histories at one
common finite time and changing constants.

## Controls and integrality

For the branch rule $(a x+b)/2$ on bit one and $x/2$ on bit zero,
the same algebra gives

$$2(a-1)x_t+b
=P_t\left(2(a-1)x_0+b+b\sum_{i<t}P_i^{-1}\right),
\qquad P_t=a^{O_t}/2^t.$$

The positive comparison works when $a>1,b>0$, including $5x+1$.
For $b=-1$ the algebra holds, but this proof has no positive bank.
This is only transport between supplied histories, never an exclusion
of divergence. It needs no ordinary integrality. Constructing a second
ordinary positive integer history is a separate arithmetic obligation.
No limiting identification of a real series with a two-adic one occurs.
