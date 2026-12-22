---
name: theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals
desc: |
  Compare histograms for short intervals. Their limits give
  the lengths of gaps between log corrections on escape.
  A separate mixture pairs correction widths with densities.
tags: []
sources: []
id: L14081
statement: |
  For positive shortcut T put a=ln 3, theta=log_2 3,
  g=1-theta/2, X=2^b, N=floor(b/g), R=theta sqrt(N)/(2g).
  With probability proportional to 1/x on (X,exp(L)X], let
  H_L(v) be the limit as integer b tends to infinity of the
  number of sites of mass above v/R at date N, divided by R.
  Use 0<L<ln(3/2) or L=a. For each escaping component take
  the closure of the sums of ln(1+1/(3y)) over odd departures
  y from a start coprime to six. List the lengths l of all
  internal gaps with multiplicity across components.
  Then (a H_L(av/L)-L H_a(v))/sqrt(2 ln(1/v)) tends to
  sum min(L,l) as v decreases to zero for every short L.
  Three short widths also give the sum of (l-L)_+.
  Exact counts of gaps with exp(l)>=q for rational q>1
  recover their integer sources. A half mixture of the full harmonic
  sample with uniform starts on (X,exp(a-delta)X] recovers
  the multiset of component densities paired with correction
  suprema from its limiting curves for 0<delta<ln(3/2).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13817, L13826, L13827, L13889, L14079]
created: 2026-12-17T21:31:32Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_proof|_proof]]: Identify the phase law, subtract interval profiles and read off the gap lengths.

***

**The limiting counts for short intervals determine the sources
of the open gaps in escaping components.**

Use $T(2x)=x$, $T(2x+1)=3x+2$. Write
$$
 a=\ln3,\quad \theta=\log_2 3,\quad g=1-\theta/2,\quad
 X=2^b,\quad N=\lfloor b/g\rfloor,\quad R=\theta\sqrt N/(2g).
$$
For a sampling law on positive integers $x$ let
$$
 H(v)=\lim_{b\to\infty}\frac1R
       \#\{y:R\Pr(T^N x=y)>v\},\qquad v>0 .
$$
Here $b$ runs over integers. All such limits below exist.
The law for $H_L$ assigns weights proportional to $1/x$
on $(X,e^L X]$, for $0<L<\ln(3/2)$ or $L=a$.

For each escaping component $C$ with density $d_C$ put
$$
 s(x)=\sum_{i\ge0:\ T^i x\ {\rm odd}}\ln(1+1/(3T^i x)),\quad
 K_C=\overline{\{s(x):x\in C,\ (x,6)=1\}},\quad u_C=\max K_C .
$$
List the lengths $\ell$ of the open intervals making up
$[0,u_C]\setminus K_C$, with multiplicity across all such $C$.
The proof of
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]]
already sums their lengths by meeting ratios.

## Recovering gaps

Set $J_L(v)=H_L(av/L)$ and $D(v)=\sqrt{2\ln(1/v)}$. Then
$$
 F(L)=\lim_{v\downarrow0}
 \frac{aJ_L(v)-L H_a(v)}{D(v)}
       =\sum_\ell\min(\ell,L),\qquad 0<L<\ln(3/2).              \tag{1}
$$
For $A=1/10$, $B=1/5$ and $0<L<A$ there is a second formula
using only short intervals.
$$
 E(L)=\lim_{v\downarrow0}\frac{a}{D(v)}
 \left(\frac{B-L}{B-A}J_A(v)+\frac{L-A}{B-A}J_B(v)-J_L(v)\right)
      =\sum_\ell(\ell-L)_+.                                    \tag{2}
$$
Every gap has length less than $A$. Both $F'_-(L)$ and
$-E'_-(L)$ count lengths at least $L$ in the common range.
At each rational $e^L>1$ in this range the exact count
determines by finite search all units $x$ with $s(x)$ the
right endpoint of such a gap. The counts for cutoffs decreasing
to one suffice to decide escape of any given input, relative
to those data.

## Densities paired with widths

For $0<\delta<\ln(3/2)$ let $M_\delta$ denote the count
curve $H$ when half the sampling probability uses $H_a$'s law
and half uses uniform integers in $(X,e^{a-\delta}X]$.
Mix before sorting. For $d>0$ put $v_d=d/(2\sqrt{2\pi})$.
Then
$$
 a\lim_{\epsilon\downarrow0}
 \frac{M_\delta(v_d e^{-\epsilon})-M_\delta(v_d)}{\sqrt{2\epsilon}}
       =\sum_{C:\ d_C=d}(\delta-u_C)_+,                        \tag{3}
$$
where only escaping components enter. This determines all pairs
$(d_C,u_C)$ with multiplicity from the mixture curves alone.

## Roadmap

These are iterated limits. No error estimate for finite
histograms or decision procedure without the limiting data
is supplied.
