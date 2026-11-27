---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_boxes
title: "Weighted contact boxes and an irregular transition"
desc: "An exact full-coefficient counting criterion, its regular-slope consequence, and a capped-weight repair for a specified irregular H1 profile."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Weighted contact boxes and an irregular transition

***

These author-recorded counts supply one nonzero formal contact. They
do not supply a nonzero specialized value or a cheap prescribed
character class in the
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_normality|original-bank consumer]].

Let $f$ have nonnegative integer coefficients, $q=2/3$,
$F_L=\sum_{i\le L}f_iq^i$, and $L<N$. The unknowns are
$A_i$, $0\le i\le L$, the equations are $[Af]_n=0$ for
$L<n\le N$, and $B=[Af]_{\le L}$. All norms below include $B$.

## Exact box criterion

Choose $0\le t_i\le\log_2(3/2)i$ and an integer $h\ge0$.
In each nonempty row $n$, let $d_n$ be the minimum valuation of
its nonzero coefficients and $k_n$ their number. At support
exponents put $H_s=\lceil\log_2 f_s\rceil$, and define

$$
 C_n=\max_{i:f_{n-i}\ne0}(t_i+H_{n-i})-d_n,\qquad
 D=\sum_{n\text{ nonempty}}(C_n+\lceil\log_2(2k_n)\rceil)
       -\sum_{i=0}^L t_i,
 \qquad r=L+1-\#\{n\text{ nonempty}\}.
$$

If $r>0$ and $rh>D$, there is a nonzero integer contact relation
with

$$
 W(A,B)\le3^L2^h\left(\sum_{i=0}^L2^{t_i}q^i\right)(1+F_L).
$$

For the proof, use inputs $0\le A_i\le\lfloor2^{h+t_i}\rfloor$.
Their number is at least $2^{(L+1)h+\sum t_i}$. Divide each output
row by $2^{d_n}$. Its maximum is at most $k_n2^{h+C_n}$; since
$C_n\ge0$, its number of integer values is at most
$2^{h+C_n+\lceil\log_2(2k_n)\rceil}$. The strict hypothesis
forces a collision. The difference has $|A_i|\le2^{h+t_i}$.
Nonnegative convolution bounds the full $B$ norm by the $A$ norm
times $F_L$, proving the displayed bound. Dependent rows make this
count conservative, never invalid.

## Regular slopes

For a complete word suppose $F_L=2^{o(L)}$ and

$$
 d_j=o(S_j),\qquad G_j=\gamma S_j+o(S_j),\qquad
 0\le\gamma\le\log_2(3/2).
$$

For $\gamma=0$ the mesh hypothesis is unnecessary. For positive
$\gamma$ it makes both the height and valuation of the coefficient
at support exponent $s$ equal to $\gamma s+o(L)$, uniformly
through degree $O(L)$. Taking $t_i=\gamma i$ and
$N=\lfloor\rho L\rfloor$, $1<\rho<2$, each normalized row
has at most $2^{h+\gamma L+o(L)}$ outputs. The input exponent
has the extra term $\gamma L^2/2+o(L^2)$, so one may choose

$$
 h/L\le\max\!\left(0,\frac{\gamma(\rho-3/2)}{2-\rho}\right)+o(1),
 \qquad W\le3^L2^h2^{o(L)}.
$$

The complete-word valuation from the contact-normality page gives
$\nu_0=N+1+\gamma(N-L)+o(L)$. At $\rho=17/10$ this yields

$$
 \nu_0-\log_2 W\ge
 (17/10-\log_2 3+\gamma/30)L-o(L)>0.
$$

For the multiplier-five analogue, paying $5^L$ and optimizing this
same scalar-weight expression over $1<\rho<2$ and
$0\le\gamma\le\log_2(5/2)$ gives a margin at most
$1-\tfrac12\log_2 5<0$. The argument therefore supplies no
multiplier-five orbit exclusion. More basically, the count in either
case supplies no specialized nonvanishing.

## A capped repair at a low-to-high gap transition

Let $d_j=j+4$. Use $g_j=1$ in a long low-gap block and
$g_j=\lfloor .58d_j\rfloor$ in a subsequent high-gap block.
All gaps satisfy $1\le g_j\le .58d_j$. If $r$ odd steps remain
at a present-dominated position, comparison with the next run gives

$$
 5r\ge3(d_j+1)-2g_j\ge d_j+3.
$$

Even positions are dominated by the next start. Future discounted
depth tends to minus infinity because time grows quadratically and
depth linearly. Thus this entire formal word has tending pd depths;
no ordinary positive integer realizer is asserted.

Choose scales where the switch is at $.7L+o(L)$, all earlier
high-gap history is $o(L)$, and the high block continues beyond
$1.63L$. In the odd-step coordinate the profile is uniformly

$$
 G(s)=\gamma(s-.7L)_++o(L),\qquad \gamma=.58.
$$

Such scales can occur cofinally in one word by choosing alternating
low and high blocks much longer than all their predecessors.
No shallow or deep letters are deleted. Set
$N=\lfloor1.63L\rfloor$ and $t_i=\gamma\min(i,.65L)$.
The row gcd valuations before $N-L$ are $o(L)$. The unnormalized
row exponent is bounded by
$\gamma\max(n-.7L,.65L)+o(L)$: the low part contributes at
most $\gamma .65L$, and in the high part
$\min(i,.65L)+(n-i-.7L)\le n-.7L$.

The output integral minus the input integral is

$$
 \gamma\bigl[\tfrac12(.93)^2-(.65)^2\bigr]L^2
   =.00995\gamma L^2.
$$

The row-count overhead is $O(L\log L)=o(L^2)$ and
$r=.37L+O(1)$, so the exact criterion permits
$h\le .00995\gamma L/.37+o(L)$.

Both input weights and source coefficients are bounded by
$2^{.58i}$. The exact inequalities
$2^{58}200^{100}<299^{100}$ and $3^{200}<2^{317}$ give
$2^{.58}<299/200$ and $\log_2 3<317/200$.
Their $q$-weighted sums are less than $300$, hence
$W<90300\,3^L2^h$. Contact $N+1$ alone has surplus at least
$.0294L-o(L)$.

This repairs the formal count for this specified irregular profile.
It does not establish a useful box on arbitrary H1 profiles, nor put
the cheap relation outside the original-bank root sublattice.
