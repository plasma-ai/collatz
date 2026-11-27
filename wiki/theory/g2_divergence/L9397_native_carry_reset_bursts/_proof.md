---
name: theory/g2_divergence/L9397_native_carry_reset_bursts/_proof
title: "Native reset bursts — proof"
desc: "The shifted carry follows the signed ternary cycle through a long literal output run; exact source formulas retain the original floor."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Native reset bursts — proof

***

For an actual pair put $k=q_x-q_y$ and
$R=3^k(y+1)-x\in\mathbb Z[1/3]$. Direct substitution in the shortcut
branches gives

$$
k'=k+e-\delta,\qquad
R'=\frac{3^eR-e+(1-\delta)3^{k+e}}2.                 \tag{1}
$$

During an output odd run, reduction modulo two in $\mathbb Z[1/3]$
gives $e\equiv R\pmod2$. If $R$ is integral, (1) becomes

$$
R'=\begin{cases}(3R-1)/2,&R\text{ odd},\\R/2,&R\text{ even}.\end{cases}
$$

Thus the native signed cycle is $7\to10\to5\to7$, with source
bits $101$. Its occurrence is an exact control, not a hypothetical
analogy between the two maps.

## Full original payment

Take $n=2^{L+4}s-5$, $m=n-1$, with $L\ge2$ and $s$ positive odd.
Here $n+1=4(2^{L+2}s-1)$, so the reset formula of
[[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_index|L9396]]
applies with $r=2$. At clock four,

$$
y=3\cdot2^L s-1,\qquad x=9y+2,\qquad k=2,\qquad R=7.
$$

The output odd run has exactly length $L$. The carry cycle therefore
forces the asserted source bits throughout that run. At its insertion
clocks, numbered $j=0,\ldots,L-1$ from the start, $j\equiv1\pmod3$.
One such clock lies sufficiently close to the midpoint to give

$$
\max_{j\equiv1\ (3)}\min(j+1,L-j)\ge (L-2)/2.
$$

The initial output clock immediately before this run is even, so
$j$ is the actual output age, not a reset age.

For the full source prefix through the end of the run, write
$t=3a+b$, $b=0,1,2$. Its exact value is

$$
x_t=P_t(n+5)-z_b,\quad
P_t=(9/8)^a(1,3/2,9/4)_b,\quad
(z_0,z_1,z_2)=(5,7,10).
$$

For $b=0$ this is at least $n$.
For $b=1,2$ the inequalities reduce to
$(P_t-1)(n+5)\ge2,5$, respectively; both follow from
$n+5\ge64$ and the displayed minimum slopes.
Hence every source clock through $L+4$ retains the original floor.

For any proposed source-uniform allowance $H$, choose $L>2H+2$.
This supplies an actual paid pre-descent insertion violating it.
The source then has size at least $2^{L+4}-5$: letting $L$ grow
changes the original. The argument does not supply repeated
unbounded bursts on one fixed integer, and does not contradict an
eventual source-dependent allowance $H(n)$.

## Scope

The cycle is the native $3x-1$ control inside the positive map's carry
equation. Positivity and the exact initial integer pay the finite
source floor; neither carries the family to an infinite ordinary
path. The $5x+1$ native cycles likewise prevent any inference of
universal descent from the bookkeeping alone.
