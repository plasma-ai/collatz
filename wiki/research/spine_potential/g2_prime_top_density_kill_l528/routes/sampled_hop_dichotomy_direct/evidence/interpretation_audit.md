---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/sampled_hop_dichotomy_direct/evidence/interpretation_audit
title: Fixed-threshold interpretation audit and adaptive repair
desc: |
  Adversarial separation of the exact display from the fixed-kappa
  channel prose: the local countermodel family, the kappa < 3/8
  threshold, and the adaptive-split repair.
tags: []
sources: []
created: 2026-07-29T20:30:01Z
updated: 2026-07-29T20:30:01Z
---

# Fixed-threshold interpretation audit and adaptive repair

***

This is a tier-0 audit of consequences claimed for the exact sampled-hop
display.  It does not alter the display, which survived the bounded probe.

Write \(L=\log_2 A\).  At a sampled hop, the established inputs are
\[
3d'\le 2g+5V,\qquad
\log_2m'>L-\frac53(g+V),\qquad
\gcd(m,m')\mid 2^g-1.
\]

## What a fixed \(\kappa\) actually yields

On the MANTISSA branch \(g\le\kappa L\),
\[
\log_2m'>
\left(1-\frac53\kappa\right)L-\frac53V,\qquad
d'\le\frac{2\kappa}{3}L+\frac53V.
\]
Also the next-anchor scale \(L'=\log_2(x'+1)\) obeys
\[
L'=\log_2(A+2^g-1)-g>L-g\ge(1-\kappa)L.
\]
Consequently, for fixed \(V\) and \(A\to\infty\), these premises give only
\[
\limsup\frac{d'}{L'}
\le \frac{2\kappa}{3(1-\kappa)},
\]
not \(d'/L'\to0\).  At the draft map's proposed \(\kappa=1/2\), the displayed
upper bound is \(2/3\).

The cofactor consequence has a second threshold.  Since
\(\gcd(m,m')<2^g\le A^\kappa\),
\[
\frac{\gcd(m,m')}{m'}
<2^{5V/3}A^{(8/3)\kappa-1}.
\]
Thus this argument forces a vanishing relative common factor only for
\(\kappa<3/8\).  It does so, for example, at \(\kappa=1/3\), where the
exponent is \(-1/9\); it does not do so at the map's \(\kappa=1/2\).

There is also an infinite local-hop model showing that relative shallowness
does not follow from the displayed local equations alone.  For every even
\(n\ge4\), set
\[
d'=2n,\quad g=3n,\quad m'=2^n+5,\quad
A=m'2^{d'+g}-(2^g-1).
\]
Then \(3\mid A\); with \(d=v_3(A)\) and \(m=A/3^d\), the exact plus hop law
holds, and \(A>2^{6n}\), so this is in the \(\kappa=1/2\) MANTISSA branch.
But
\[
x'+1=2^{2n}(2^n+5)<2^{3n+1},
\qquad
\frac{d'}{\log_2(x'+1)}>\frac{2n}{3n+1}>\frac12.
\]
This is a countermodel to the *local inference*, not to the full orbit
statement: it does not certify the global pd/suffix condition.

## Adaptive-threshold repair

Let \(h(A)\to\infty\) and \(h(A)=o(\log_2 A)\); for instance
\[
h(A)=\left\lfloor\sqrt{\lfloor\log_2 A\rfloor}\right\rfloor.
\]
At every sampled hop, split instead into
\[
g>h(A)
\quad\text{or}\quad
g\le h(A).
\]
In the second branch,
\[
\begin{aligned}
d'&\le \frac23h(A)+\frac53V,\\
\log_2m'&>L-\frac53(h(A)+V),\\
\log_2(x'+1)&>L-h(A),\\
\gcd(m,m')&<2^{h(A)}.
\end{aligned}
\]
For fixed \(V\) and \(A\to\infty\), this really gives
\[
\frac{d'}{\log_2(x'+1)}\to0,\qquad
\frac{\log_2m'}{L}\to1,\qquad
\frac{\gcd(m,m')}{m'}\to0.
\]
In the other branch, the hop pays an even-run crash factor
\(2^{h(A)}\to\infty\), although no longer a fixed power \(A^\kappa\).
This preserves a genuine two-channel spine and its infinite-pigeonhole
recombination, while pricing the GAP arm more weakly.  The two repaired
versions are therefore:

1. retain a fixed \(\kappa<3/8\) for polynomial crash and relative-gcd
   decay, but drop the claim that the next depth is \(o(\log x')\); or
2. use adaptive \(h=o(\log A)\) to obtain the claimed shallow/fresh
   mantissa arm, accepting only a superconstant subpower crash in the other
   arm.

The missing end-to-end obstruction remains unchanged: neither repaired GAP
arm has been shown incompatible with divergent filler, and neither repaired
MANTISSA arm has been tied to a global capacity bound.
