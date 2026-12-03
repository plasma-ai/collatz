---
name: research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence
desc: |
  Keeping the whole denominator of the digit-deficit row gives a harmonic
  inequality for J_h; with exact enclosures of J_3 to J_17 and a finite profile
  below 2^30 it proves J_h <= 6 2^97 h^-7 and E(m) <= 2^97 m^-6, and Hellinger
  control of the finite-level densities.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 5: A harmonic-mean recurrence for the whole information profile.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

The single-scale recurrence above uses only one lower bound for every ratio in a
row of digit deficits. Keeping the full denominator is much more effective.

**Theorem 5.1.** For every integer $m\ge1$,

$$
\boxed{J_h\le6\cdot2^{97}h^{-7}\quad(h\ge1),\qquad
E(m)\le2^{97}m^{-6}.}
\tag{11}
$$

*Proof.* Let $C(r)=\frac12\log(40r)+3\log3+13/10$. The argument leading to (10),
with its nonnegative digit deficits, proves

$$
a_0\sum_{l>r}\left(
\frac{J_l}{J_{l-r}}-\mathbb P(N(L_r)<l)\right)_+\le C(r).
\tag{12}
$$

If an information value in a denominator is zero, all later information values
vanish by monotonicity and the desired conclusion is immediate. Otherwise fix
$h>r$, retain $r<l\le h$, and use $J_l\ge J_h$. This gives the harmonic
inequality

$$
\boxed{J_h\le
\frac{C(r)/a_0+\sum_{l=r+1}^{h}\mathbb P(N(L_r)<l)}
{\displaystyle\sum_{s=1}^{h-r}1/J_s}.}
\tag{13}
$$

Every previously proved upper bound $J_s\le U_s$ gives the useful lower bound
$1/J_s\ge1/U_s$ in its denominator.

**Rational control of the missing conductor.** For a geometric sum the
lower-tail rate, for $1<a<2$, is

$$
I(a)=a\log\frac{2(a-1)}a-\log(a-1).
$$

Its value and first derivative vanish at two and $I''(a)=1/[a(a-1)]\ge1/2$, so
$I(a)\ge(2-a)^2/4$. For $z=400r-317h>0$ and $l=h-j$, the bound
$\log_2 3<317/200$ therefore gives

$$
\mathbb P(N(L_r)<l)
\le\exp\left(-\frac{(z+317j)^2}{160000r}\right).
$$

Dropping the positive quadratic term in $j$ and summing a geometric series
proves

$$
\sum_{l=r+1}^{h}\mathbb P(N(L_r)<l)
\le e^{-z^2/(160000r)}
\min\left(h-r,1+\frac{80000r}{317z}\right).
\tag{14}
$$

Here $1/(1-e^{-x})\le1+1/x$. For entirely rational calculations replace the
exponential by $2^{-b}$, where
$b=\min(128,\left\lfloor z^2/(112000r)\right\rfloor)$, using $\log2<7/10$.

In the finite calculation choose $r=\left\lfloor ah/1000\right\rfloor$,
$a=793,\ldots,900$, discarding $r=0$ and $z\le0$. Then $r\le0.9h$, so
$C(r)\le\frac12\log h+\log162+13/10 <\frac12\log h+32/5$. Since $a_0>9/10$, and
with $c=\left\lceil \log_2h\right\rceil$, the numerator of (13) is at most

$$
B(h,r)=\frac{7c+128}{18}
+2^{-b}\min\left(h-r,1+\frac{80000r}{317z}\right).
\tag{15}
$$

The logarithm comparisons are checked by rational positive exponential or atanh
series; $3^{200}<2^{317}$ is an integer comparison.

**Exact initial information values.** The first two values are $J_1=2/3$,
$J_2=2/7$. For the second, write the first gap as its parity representative plus
twice a nonnegative geometric variable. The latter variable modulo three has
probabilities $(16,4,1)/21$, independently of parity. Convolving its affine
permutation with the next root-digit law gives the conditional vector
$(2,8,11)/21$, up to a permutation. Its chi-square is
$3(2^2+8^2+11^2)/21^2-1=2/7$.

The kernel `certify_small_digit_information.cpp` of the evidence proves $J_h<2/p_h$ for $3\le h\le17$,
with

$$
\begin{array}{c|rrrrrrrr}
h&3&4&5&6&7&8&9&10\\ \hline
p_h&9&12&16&20&24&29&34&40\\[2pt]
h&11&12&13&14&15&16&17&\\ \hline
p_h&46&53&61&69&79&89&100&
\end{array}
$$

The computation is an enclosure of exact probabilities, not a sample. Here are
the full error rules. Set the fixed-point scale to $M=2^{48}$ and truncate gaps
at 64. Starting from the exact level-zero density, apply each affine branch to
an integer lower density and round each contribution $3a/2^g$ downward. The true
density operator has supremum norm at most two: the admissible gaps have one
fixed parity, and $3\sum_{g\ {\mathrm{odd}}}2^{-g}=2$, while
$3\sum_{g\ {\mathrm{even}}}2^{-g}=1$. Thus $\|\rho_n\|_\infty\le2^n$. If
$e_{n-1}$ integer units bound the preceding error, a valid new error is

$$
e_n=2e_{n-1}+64+\left\lceil 3\cdot 2^{48+n-1-64}\right\rceil,\qquad e_0=0.
\tag{16}
$$

The three terms are propagation, at most one rounding unit per retained branch
at a cell, and the omitted gap tail.

Finally

$$
J_n=3^{-n}\sum_y\frac{\rho_n(y)^2}{\rho_{n-1}(y\bmod3^{n-1})}-1.
$$

Use the fine upper enclosure in the numerator and coarse lower enclosure in the
denominator, round the quotient upward, and omit the exactly zero nonunit
parents. This yields the printed rational upper bounds. For example

$$
J_{17}\le
\frac{721826295116164556505}{36349724372835319676928}<\frac1{50}.
$$

The C++ implementation guards its potentially large products and sums; all level
moduli are below $3^{17}<2^{27}$. A separate Python checker cross-multiplies
every printed rational bound before using the compact table. The output file is
reproducible by running the kernel, and is not an unverified numerical input.

**The finite harmonic profile.** Maintain increasing grid points $x_i$ and
integers $p_i$ with $J_s\le2/p_i$ on $[x_i,x_{i+1})$. Begin at one and two with
$p=3,7$, then use $x_{i+1}=\left\lceil 101x_i/100\right\rceil$, starting from
three; this includes every integer through seventeen. At a new point $h$,
compute exactly

$$
S=2\sum_{s=1}^{h-r}\frac1{U_s},\qquad U_s=2/p_i
\quad(x_i\le s<x_{i+1}),
$$

by integer prefix sums. The harmonic inequality proves the new bound $J_h\le2/p$
for $p=\left\lfloor S/B(h,r)\right\rfloor$. Maximize over the stated rows, the
previous reciprocal bound, and the applicable small-digit value. Monotonicity
extends it to the next grid point.

The checker tests all 1683 bins below $2^{30}$ against

$$
\frac{2x_{i+1}^7}{p_i}<A,\qquad A=6\cdot2^{97}.
$$

There are 179748 candidate row comparisons. The maximum ratio to $A$ is less
than $0.810529$, in the bin $[16930649,17099956)$. Every comparison uses
integers and rational numbers, including the reciprocal prefix sums and the
row-tail bound.

**Closing the infinite range.** Use strong induction for $h\ge H=2^{30}$,
choosing $r=\left\lceil 4h/5\right\rceil$ and
$m=h-r=\left\lfloor h/5\right\rfloor\ge h/6$. The denominator of (13) is at
least $A^{-1}\sum_{s=1}^m s^7\ge m^8/(8A)$. The coarse Chernoff exponent is at
least $9h/160000$; $e^x\ge x^2/2$ and $2\cdot160000^2\le81H$ imply
$he^{-9h/160000}\le1$. For $2^k\le h<2^{k+1}$, the row numerator is therefore at
most $(7k+153)/18$. It follows that

$$
J_h\le Ah^{-7}\frac{8\cdot6^8(7k+153)}{18h}\le Ah^{-7}.
$$

The last inequality holds at $k=30$ by an integer comparison and persists since
$2^k$ doubles while the numerator grows linearly. This proves the information
envelope at all larger indices. Integrating $Ax^{-7}$ from $m$ to infinity
proves $E(m)\le2^{97}m^{-6}$. $\square$

This consumer of the entropy deficit retains the entire previous information
profile. The reciprocal sum is concentrated at the later, smaller information
values. Its useful ratio of total depth to suffix depth can approach about
$4.819$, whereas the simple recurrence used ratio twelve. The change is in the
inequality used to propagate information, before any choice of numerical
parameters.

**Corollary 5.2 (Finite-level Hellinger control).** For $n\ge m\ge1$, with
coarse densities lifted to $G_n$,

$$
\mathsf H^2(\rho_n,\rho_m):=
\langle (\sqrt{\rho_n}-\sqrt{\rho_m})^2\rangle_n
\le\operatorname{KL}(\rho_n\Vert\rho_m)\le E(m).
$$

*Proof.* The relative-entropy chain rule and
$D(p\Vert U_3)\le \chi^2(p\Vert U_3)$ bound the KL divergence by
$\sum_{h=m+1}^nJ_h$. The inequality $\mathsf H^2\le\operatorname{KL}$ for
probability densities follows, for example, from Jensen applied to their
Hellinger affinity. All densities here live on finite groups. $\square$
