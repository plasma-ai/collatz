---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits
title: "Real-gap selection and the arithmetic obstruction"
desc: "The explicit remainder survives a failed cone observation; generic real and lattice estimates do not bound the required integral escape."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# Real-gap selection and the arithmetic obstruction

***

The [[theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_index|real-gap consumer]] uses the rational bound

$$\rho=\frac{(2n+1)q^{40n^2+4n-1}z^{9n+1}}{1-q^{8n}z}$$

and asks for $126|Q(z)|>\|r\|_\infty\rho$. Comparing $Q$ with an actual
real remainder can succeed even when this stronger uniform comparison fails;
the checker uses the displayed bound itself. Its cofinal paid supplier is open.

## A failed stronger cone observation

At $n=6$, $M=48$, take local bits $101010011001001011$. The exact retained
kernel vector is

$$\begin{aligned}r=(&-6199487942999418,\ 3234618744377732505,\\
&-3889514622607179167,\ -232161529448884970,\\
&492875408515939265,\ 3213877170036805345,\\
&-669287862298238994,\ -5377715076590705367,\\
&-865598984684434431,\ 7465818340884067389,\ 0,0,0).
\end{aligned}$$

Its full coefficient height is $63$ bits. It fails both CONE and
$|r_0|>3t\|r\|_\infty$, but passes the explicit real-gap inequality by
more than $287$ bits. The vector was obtained as a first reduced row; no
shortest-vector certification is asserted. Thus an observed first-row cone
rule cannot be used as a theorem. Existence of another cone vector and the
weaker real-gap supplier remain open.

Raw Hermite pivots also need not have only factors $2,3$. At $n=3$ and
the center-defect local word, an ordered Hermite pivot is
$4456448=17\cdot2^{18}$. The checker reconstructs the full basis. This
refutes a smooth-pivot simplification, not a short reduced-basis bound.
A lattice's projection content can bound its smallest nonzero functional
value while giving no short vector realizing a useful value.

## Limits of generic sufficient estimates

For profiles $M=\alpha n$, $d=\beta n$, $\beta\ge1$, write
$c=\log_2 3-3/2$ and $N=\|r\|_\infty$. The generic full-denominator
leading margin is

$$-c\alpha^2+3\alpha-(\log_2 3)\beta^2-\frac{\log_2N}{n^2}.$$

Using only the rational-point lower bound $|R(a/b)|\ge b^{-d}$ would
make the corresponding real-gap estimate follow only if

$$c(\alpha^2+2\alpha)-2(\log_2 3)\alpha\beta
>\frac{\log_2N}{n^2}\ge0.$$

The first necessary inequality forces $\alpha<3/c$, while the second
forces $\alpha>2(\log_2 3)\beta/c-2$. At $\beta=1$ the boundaries
coincide; for larger $\beta$ they cross in the wrong direction. This
rules out this simultaneous use of the generic sufficient estimates. The
periodic construction escapes it by controlling the actual weighted
coefficients and their exact valuations.

For the pure ramp, an explicit real-kernel vector has
$r_k=(-1)^k{n\brack k}_q$, $0\le k\le n$, padded by zeros.
The finite Gaussian product proves its local cancellations. It has $r_0=1$
and $|r_k|\le9^k$, so for $n\ge3$ the cone follows from $9t<1/3$.
If $K$ is the real local kernel and $\tau=(t^k)$, then

$$\|\operatorname{proj}_K\tau\|_2
\ge\frac1{2\sqrt{n+1}\,9^n}.$$

This explains an inexpensive real direction in a class already excluded by
L4468. Generalizing such a real projection bound would still leave the
height of an integral vector in that direction unresolved.

For two forms, the cross determinant $\Delta=A_1B_2-A_2B_1$ is small
at the real place when both ratios approximate the real sum. Combining the
same generic real, two-adic and denominator estimates leaves the leading
upper bound on its core away from $2,3$ equal to

$$2\log_2N+(\log_2 3)\bigl(\beta^2+2\alpha(\beta-1)\bigr)n^2.$$

Indeed the real and two-adic contributions together remove
$(\log_2 3)(\alpha^2+2\alpha)n^2$, while the two denominator factors
leave $(\log_2 3)(\alpha+\beta)^2n^2$. The result is positive for
$\beta\ge1$ and cannot force $\Delta=0$. This concerns the displayed
bounds, not a prohibition on a stronger arithmetic content theorem.

The retained positive repair is the exact Toeplitz polynomial construction.
It isolates a nonunit residual and asks only for two evaluated directions.
Its first tests and remaining coefficient-height gap are in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|paired-family sketch]].
