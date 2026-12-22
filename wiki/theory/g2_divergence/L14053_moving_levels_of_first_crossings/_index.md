---
name: theory/g2_divergence/L14053_moving_levels_of_first_crossings
desc: |
  First crossings at moving levels recover the basin densities
  grouped by the proportion of odd departures in one lap.
tags: []
sources: []
id: L14053
statement: |
  Use the positive shortcut T and W_n=2^n T^n(x)/(3^J x),
  with J odd departures. Sum 1/x through 2^n on W_n<=w<W_(n+1)
  at w>=29/20. Each crossing has a cycle label C. Put
  s=log_2(w)-n(1-r_C log_2 3) for lap odd fraction r_C.
  For levels chosen separately by date and cycle, if |s| tends
  to infinity on each fixed cycle, the vector differs by o(1)
  in l1 from ln(4/3)/2 times each basin density times [s<0].
  A profile indexed by lap phase is exact at every date. Its
  supremum over phases and offsets is summable over cycles.
  Two levels recover the mass at any given rate.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13889, L13897]
created: 2026-12-17T11:44:13Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14053_moving_levels_of_first_crossings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_proof|_proof]]: Bound signed tails at a different cutoff on each fiber. Truncate the positive transition by first entrance time.

***

## A moving first crossing

Use the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Let $J_n(x)$ count odd departures through the first $n$ steps, $L=\log_2 3$ and $c=\ln(4/3)/2$. For each positive cycle $C$ of least period $P_C$, let $p_C$ be its natural basin density, $r_C$ its odd fraction and $\lambda_C=1-Lr_C>0$. Put
$$
 W_n(x)=\frac{2^n T^nx}{3^{J_n(x)}x},\qquad
 B_n(C,w)=\sum_{\substack{1\le x\le 2^n,\ T^{n+1}x\in C\\
                     W_n(x)\le w<W_{n+1}(x)}}\frac1x.
$$
Use the same level on both sides of each comparison. For $w\ge29/20$ every crossing has a cycle label.

For arbitrary levels $w_{n,C}\ge29/20$ write $s_{n,C}=\log_2 w_{n,C}-n\lambda_C$. If $|s_{n,C}|\to\infty$ for each fixed $C$, then
$$
 \sum_C |B_n(C,w_{n,C})-cp_C{\bf1}_{s_{n,C}<0}|\to0.           \tag{1}
$$
Without separation there are bounded nonnegative functions $F_{C,b}$ for residues $b\bmod P_C$ satisfying
$$
 B_n(C,w)=F_{C,n\bmod P_C}(\log_2 w-n\lambda_C)
 \quad(n\ge0,\ w\ge29/20),\qquad
 \sum_C\sup_{b,s}F_{C,b}(s)<\infty .                          \tag{2}
$$
Each function tends to $cp_C$ at $-\infty$ and vanishes for $s\ge\log_2(29/15)$. On each $s\ge-A$ it is a finite sum of weighted indicators of left-closed, right-open intervals. For representatives $0\le b<P_C$ the interval endpoints in $2^{s+b\lambda_C}$ are rational. Formula (1) also allows separate dates $n_C$ in each coordinate tending to infinity on each fixed cycle.

Write $B_n(w)=\sum_C B_n(C,w)$. For fixed $\lambda>0$ and any $d_n\to\infty$ with $d_n=o(n)$, (1) gives
$$
 B_n(2^{n\lambda-d_n})-B_n(2^{n\lambda+d_n})
 \to c\sum_{C:\lambda_C=\lambda}p_C.
$$
Only the two sums separately are required to be nonnegative. At $\lambda=1-L/2$ only the ordinary cycle contributes. Also $B_n(2^{\sqrt n})$ tends to $c$ times the density entering cycles. These formulas leave the individual basin masses undetermined by the rates alone.

The reciprocal level $t=1/w$ in L14021 has a limit for every fixed $0<t<1$. Its moving estimate on $t\ge a$ with $a>0$ fixed does not reach $t\to0$.

## Roadmap

The two levels recover the mass at a given rate. They do not
show which rates occur.
