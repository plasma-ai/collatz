---
name: theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_proof
desc: |
  Count endpoints with a fixed middle word from both ends.
  One end limits the number of sources, the other the number
  of possible outputs.
tags: []
sources: []
created: 2026-12-19T03:44:52Z
updated: 2026-12-19T03:44:52Z
---

# theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_proof

[[theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_index|..]]

***

## 1. Exact counts and levels

Use the notation of the card. For a word of $n$ parities
$e_0,\ldots,e_{n-1}$ with $J_i$ ones before position $i$ and
$J_n=h$, put
$$
 B=\sum_{e_i=1}2^i3^{h-J_{i+1}},\qquad 2^ny=3^h x+B.
$$
The second identity follows by iteration from source $x$ to
endpoint $y$. Each word fixes its source modulo $2^n$ and
occurs at exactly one class of positive endpoints modulo $3^h$.
Indeed solve the displayed relation for $x$. Integrality
suffices for the prescribed parities, as successive reductions
modulo two force each bit. Reverse steps from a positive
integer remain positive when integral. Putting the ones last
maximizes each summand of $B$ at its given rank, hence
$$
               0\le B\le2^{n-h}(3^h-2^h).                   \tag{3}
$$

The level $h_n(y)\ge h$ is exactly the set admitting a word
of count $h$. For an arrival with surplus ones remove the
initial segment through the last surplus one. Restore its
length with initial halvings by multiplying the new source
by the corresponding power of two. Consequently
$$
 d_h\le3^{-h}\binom nh,\qquad
 |N_h(I)-Xd_h|\le\binom nh .                                   \tag{4}
$$
The rounding error is at most one per occupied class.
This also proves periodicity of the maximum with period $3^n$.

## 2. Two cuts in the same word

Write $r=\lfloor\log_3 X\rfloor$. For $h=r+t>r$ put
$\ell=\lfloor\theta t\rfloor$ and $a=n-\ell$. First suppose
$\ell\le r$. Select one word of count $h$ per endpoint in
$I$ on the level. Its first $a$ positions contain at least
$t$ ones. Cut after the $t$th one at length $R$, and again
at length $a$. If the last part contains $j$ ones the
middle contains $r-j$.

Fix $R,j$ and the middle word.

* Specifying the last part fixes the whole suffix after $R$,
  with $r$ ones. It fixes $y$ modulo $3^r$. There are at
  most three such endpoints since $X<3^{r+1}$.
* Specifying the first part fixes the prefix through $a$.
  It fixes $x$ modulo $2^a$. By (3) all the possible sources
  lie in one interval of length at most
  $2^n X/3^h+2^{n-h}\le4\cdot2^a$, since $h\ge\ell$.
  Thus there are at most five sources, each giving just
  one endpoint.

Using the smaller bound gives
$$
 N_h(I)\le5\sum_{R,j}\binom{a-R}{r-j}
              \min\left\{\binom Rt,\binom\ell j\right\}.        \tag{5}
$$
This comparison requires no independence of the two outer parts.

## 3. Summation

Put $u=5/8$, $v=3/8$. Take $w/3<q<w$ and define
$$
 A=(1+q)^{1/u}-1,\qquad D=\frac{(1+q^{1/v})^v}{1+q}<1.
$$
Replace the minimum in (5) by the geometric mean with
exponents $u,v$. By the binomial theorem,
$$
 \left(\binom Rt\right)^u\le(1+q)^R A^{-ut},\qquad
 \left(\binom\ell j\right)^v\le(1+q^{1/v})^{v\ell}q^{-j},
 \qquad \binom{a-R}{r-j}\le(1+q)^{a-R}q^{j-r}.
$$
Hence each summand including its factor five, multiplied
by $w^h/(XG^n)$, is at most
$$
 5D^{-1} F\left(w A^{-u}D^\theta\right)^t,\qquad
 F=\left(\frac{1+q}{G}\right)^n\left(\frac{w}{3q}\right)^r.
 \tag{6}
$$
The floor in $\ell$ costs at most $D^{-1}$.

The terms at $h\le r$ in (1), divided by $XG^n$, total
$O(F)$ by (4) and $\binom nh\le(1+q)^n q^{-h}$, summing
the geometric progression of ratio $w/q>1$ up to $r$.
This holds also when $r>n$. The corresponding mean terms
$w^h d_h/G^n$ at $h>r$ sum to $O(F)$ using ratio
$w/(3q)<1$. It remains to handle the actual counts at $h>r$.

## 4. The two weights

At $w=5$ take $q=7/3$. Since $r\ge83n/125-1$ and
$\theta<8/5$, we have $\ell<r$ throughout $h>r$ for
$n\ge22$. The smaller $n$ can be absorbed into the constant
in (1) by (4). Here
$$
 F=(5/4)^n(5/7)^r,\qquad (5/4)^{125}<(7/5)^{83}.
$$
Thus $F$ decays exponentially. The base raised to $t$ in
(6) is less than one. Indeed, raising to integer powers gives
$$
 A>5.864,\quad q^{8/3}<9.58,\quad D<(10.58)^{3/8}(3/10)<.727,
 \quad \theta>19/12,\quad 5^{24}(.727)^{38}<(5.864)^{15}.
$$
Only polynomially many triples $h,R,j$ occur, giving (1).

At $w=4$ take $q=\alpha/(1-\alpha)$. The function $H_2(x)/x$
decreases from infinity to zero, with derivative
$\log_2(1-x)/x^2$. We have $.609<\alpha<.610$ by comparing
$1000^{1000}$ with $i^i(1000-i)^{1000-i}3^i$ at $i=609,610$
(the former is larger at $609$ and smaller at $610$).
Thus $1.55<q<1.57$. The root equation gives $1+q=(3q)^\alpha$,
so $F=(4/(3q))^{r-\alpha n}$ decays exponentially for every
fixed $\beta>\alpha$. The function $A$ increases with $q$,
and $D$ increases for $q>1$ by logarithmic differentiation.
Substitution at $1.55$ for $A$ and $1.57$ for $D$ gives
$$
 A^u>2.17,\qquad D<.675,\qquad 4(.675)^{19/12}<2.17
$$
by raising to integer powers. This proves the required bound
for $\ell\le r$.

If $\ell>r$, cut after the $t$th one and pad the suffix with
initial halvings to length $n-t$. It has $r$ ones, so
$N_h(I)\le3\binom{n-t}r$. Since $3^{63}<2^{100}$,
$$
 h>r(1+1/\theta)>.992n
$$
for all large $n$. Hence
$$
 \binom{n-t}r=\binom{n-t}{n-h}
 \le (129/128)^n128^{.008n}<2^{.07n},
$$
using $(129/128)^{500}<2^7$. The contribution of each such
level divided by $XG^n$ is at most
$3\cdot2^{(2+.07-\alpha(\theta+2))n}$ with negative exponent
coefficient. This finishes (1).

## 5. Relative error

Put $x_*=5/8$ for five and $x_*=\alpha$ for four.
Let $j=\lfloor x_* n\rfloor$ and take $n$ large enough
that $j\ge1$. Choose a uniform unit modulo $3^{n+1}$, with
positive representative $y$. Let $C$ count all length $n$
arrivals at $y$ with $j$ ones. Every such word gives a
unit class modulo $3^j$ since its last odd step gives
$2\bmod 3$ and any remaining halvings preserve units.
The full count therefore satisfies
$$
 \mathbb E C=\frac32\binom nj3^{-j}=2^{nf+o(n)},\qquad
 f=H_2(x_*)-\theta x_*\le0.
$$
By [[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|L14051 (3)]]
at order $1/2$ for full arrivals,
$\mathbb E\sqrt C=2^{nf+o(n)}$. Cauchy-Schwarz gives
$\Pr(C>0)\ge(\mathbb E\sqrt C)^2/\mathbb E C=2^{nf+o(n)}$.
Passing to all endpoints by periodicity yields
$$
 \frac{R_n(w)}{3^n}\ge\frac23 w^j\Pr(C>0)
 \ge G^n\exp(-o(n)),
$$
since $H_2(5/8)+(5/8)\log_2(5/3)=\log_2(8/3)$ and
$f=0$ at $\alpha$. Finally use
$w^m=1+\sum_{h=1}^m(w^h-w^{h-1})$ on both intervals.
The constant terms cancel in the difference of means,
and (1) divided by the period lower bound gives (2).
