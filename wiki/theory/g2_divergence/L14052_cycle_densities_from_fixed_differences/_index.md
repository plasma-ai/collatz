---
name: theory/g2_divergence/L14052_cycle_densities_from_fixed_differences
desc: |
  One fixed scalar series recovers the aggregate basin density
  at each odd fraction. A six-step difference detects extra cycles.
tags: []
sources: []
id: L14052
statement: |
  Use positive shortcut T, L=log_2 3, t_n=log_2(2^n T^n(x)/(x 3^J)),
  J the odd count. Put g(t)=sum over k>=1 of 2^(-k) times
  (cos(2 pi t/2^k)-1). For a=1 or a(y)=[y>2] let V be the
  first difference of the harmonic sum of a(T^n x)g(t_n)
  through 2^n. Its Fourier means at (1-rL)/2^k times 2^(k+1)
  tend in sum norm over rational 1/2<=r<1 to ln(4/3)/2 times
  the selected cycle basin densities grouped by odd fraction r.
  Take the time means first. With the restriction y>2 the zero
  mean condition is equivalent to all starts reaching one.
  The six-step differences of the polygonal terminal measures
  of L14050 converge in sum norm exactly in the absence of
  extra cycles. This also holds for the total mass. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13889, L13897, L14039, L14050]
created: 2026-12-17T11:53:13Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14052_cycle_densities_from_fixed_differences

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_proof|_proof]]: Separate the cycle frequencies. Detect the corners of the folded weight by bounded variation.

***

## A fixed harmonic sum

Use the notation of [[theory/g2_divergence/L14050_terminal_measures_of_the_correction_product/_index|L14050]]. Put $L=\log_2 3$, $c=\ln(4/3)/2$, $e(t)=\exp(2\pi i t)$ and $t_n(x)=\log_2 W_n(x)$ without folding the product. Write $r_C$ for the fraction of odd departures on a lap of cycle $C$ and $p_C$ for its natural basin density. Choose $a(y)=1$ or $a(y)=[y>2]$ and denote its value on $C$ by $a_C$. Put
$$
 g(t)=\sum_{k\ge1}2^{-k}(\cos(2\pi 2^{-k}t)-1),\quad
 F_n=\sum_{x\le2^n}\frac{a(T^nx)g(t_n(x))}x,\quad
 V_n=F_{n+1}-F_n.
$$
For each $\xi\in\mathbb R$ the mean
$$
 \widehat V(\xi)=\lim_{H\to\infty}\frac1H
 \sum_{n=M}^{M+H-1}e(-n\xi)V_n
$$
exists uniformly in the initial integer date $M\ge0$. For $\mathcal R=\mathbb Q\cap[1/2,1)$,
$$
 \lim_{k\to\infty}\sum_{r\in\mathcal R}
 \left|2^{k+1}\widehat V(2^{-k}(1-rL))-
 c\sum_{C:r_C=r}a_Cp_C\right|=0.                             \tag{1}
$$
The time limit comes first. With $a=1$ the coordinate $r=1/2$ recovers the ordinary basin density after division by $c$.

With $a(y)=[y>2]$, $\widehat V(0)=0$, $F_n=o(n)$ and $V_n\to0$ are each equivalent to all positive integers reaching one. The increments converge to a negative limit exactly if there is escape and no extra cycle. They fail to converge exactly if there is an extra cycle. In the latter case no nonzero polynomial in the forward shift applied to $V$ can converge.

## The folded weight

Put $\mu_n=\mu_n^{3f}$ for the polygon in L14050, $U_n=\mu_{n+1}-\mu_n$ and $C_0=\{1,2\}$. Then
$$
 \mu_{n+6}-\mu_n\text{ converges in }\ell^1
 \quad\Longleftrightarrow\quad
 \text{there are no extra cycles}.                            \tag{2}
$$
The limit in this case is $6cp_{C_0}u_{C_0}$. Taking the total mass also gives the equivalence. For any bounded nonnegative site weights $a_y$ positive at some site of an extra cycle, no nonzero polynomial in the forward shift applied to $\sum_y a_y U_n(y)$ converges. These tests supply no estimate forcing the required limits.

## Roadmap

The tests leave open the convergence required to exclude
additional cycles.
