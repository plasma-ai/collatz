---
name: theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_proof
desc: |
  Pair starts at common endpoints. Truncate before the final
  returns and bound the discarded mean square uniformly in
  depth. Separate a coprime pair from its multiples and use
  repeated laps to force unbounded frequencies on another cycle.
tags: []
sources: []
created: 2026-12-22T05:58:12Z
updated: 2026-12-22T05:58:12Z
---

# theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_proof

***

For [[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]]
we use [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
at $p=2$ and the source bounds in its proof. We follow
`paper/parts/p04_backward_tree/inverse_frequencies.tex` from
`frequency_coefficients` and `frequency_truncation` to
`frequency_mean`, `frequency_recovery` and `frequency_cycles`.

Write $g(x)=v_2(3x+1)$, $H_j(x)=\sum_{a=0}^{j-1}g(S^ax)$ and
$$
 c_j(x)=\ln Q_j(x)=\ln\frac{2^{H_j(x)}S^jx}{3^jx},\qquad
 E_n(t)=\|d_n(t)\|_2^2,\qquad
 A_{n,R}(\xi)=\frac1R\int_0^R e^{-\mathrm i t\xi}E_n(t)\,dt .
$$
By L14170 the bases are positive, the series converge absolutely,
the norms are finite and $E_n\to\mathcal D_2^2$ uniformly on
compact intervals. We use only odd endpoints above one.

## Ordered pairs

For positive odd $x,z$, $e,f\in\{0,1\}$ and $d\in\mathbb Z$ let
$I^n_{ef}(x,z;d)$ indicate
$$
 S^{n+e}x=S^{n+f}z>1,\qquad H_{n+e}(x)-H_{n+f}(z)=d.
$$
After meeting, the two durations have equal increments.
The common path remains above one until deletion, since $S1=1$.
Thus the indicator is one on an interval of dates, possibly
empty or infinite. Its eventual value $I_{ef}$ is one precisely
if the conditions hold at some $n\ge0$ and both starts miss one.
In particular $I_{11}=I_{00}$ since $I^n_{11}=I^{n+1}_{00}$.

In $E_n$ multiply the term from $x$ at $n+e$ by the conjugate
from $z$ at $n+f$ at a common endpoint. The weight is
$(-1)^{e+f}/(xz)$ and the frequency is
$$
 \omega=c_{n+f}(z)-c_{n+e}(x)
       =\ln(3^{e-f}x/z)-d\ln2 .                              \tag{1}
$$
The sum of absolute weights equals
$\|m_n(0)+m_{n+1}(0)\|_2^2<\infty$ by the bound
$m_j(0)(y)\le6^j/y$ in L14170. Thus the exponential series is
uniformly convergent for each $n$. In particular $E_n$ and its
locally uniform limit are continuous, giving integrability of
both integrands on every $[0,R]$.

Averaging termwise against $e^{-\mathrm i t\xi}$ selects exactly
$\omega=\xi$ in the limit $R\to\infty$. Denote the result by
$B_n(\xi)$. It is real, even by reversing the pair, and zero
unless $\exp(\xi)$ is rational. In the rational case write
$\exp(\xi)=2^{-d}u/v$ uniquely with $u,v$ coprime positive odd
integers. Reduce $3^{f-e}u/v=p_{ef}/q_{ef}$ to lowest terms.
Oddness fixes the duration difference $d$ in (1), so
$$
 B_n(\xi)=\sum_{e,f=0}^1\frac{(-1)^{e+f}}{p_{ef}q_{ef}}
   \sum_{a\ge1\ \mathrm{odd}}
       \frac{I^n_{ef}(ap_{ef},aq_{ef};d)}{a^2}.               \tag{2}
$$
For $X\ge1$ and $p=p_{ef}$, $q=q_{ef}$, the part with
$\max(x,z)>X$ costs at most
$$
 \frac1{pq}\sum_{a>X/\max(p,q)}a^{-2}
    \ll\frac{\max(p,q)}{pqX}\le\frac1X.                      \tag{3}
$$
For $x,z\le X$ only finitely many pairs and choices of $e,f$
occur. Each contributes at most one frequency over all dates,
and its contribution stabilizes. Thus $B_n$ converges uniformly
in $\xi$ to a real even function $B$ given by (2) with $I_{ef}$
in place of $I^n_{ef}$, zero in the irrational case.

## Truncation before the remaining returns

The absolute weight bound at a fixed date depends on $n$.
We first prove the estimate of `frequency_truncation`. Let
$k\ge1$ be integral, $r=\min(n,k)$. Keep in $m_{n+e}$ only
the terms satisfying
$$
 x\le2^{20k},\qquad S^{r+e}x\le3^k\qquad(e=0,1).
$$
Call the resulting difference $\widetilde d_{n,k}$. For every
$A>0$ we claim, uniformly in $n\ge0$ and $|t|\le\exp(k/10)$,
$$
 \|d_n(t)-\widetilde d_{n,k}(t)\|_2\ll_A k^{-A}.              \tag{4}
$$

Here are the inputs from the
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|source decomposition of L14170]],
equations (1), (2) and (4), corresponding to `mass_source` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
Use $L_t$ to push along $S$ with multiplier
$\alpha(x)^{\mathrm i t}$, $\alpha(x)=3x/(3x+1)$, deleting one.
It contracts the first norm. Put $\beta_0(x)=1/x$ and
$\sigma_i(t)=L_t\beta_i-\beta_{i+1}-[i=0]\beta_0$.
For $i,j\ge0$ we have
$$
 \begin{aligned}
 G_j&=d_j(t)-\beta_{j+1}=\sum_{i=0}^j L_t^{j-i}\sigma_i(t),\\
 \|\beta_i\|_2&\ll(2/3)^{i/2},\qquad
 |\beta_i(x)|\ll 2^i/x,\\
 \|\sigma_i(t)\|_1&\ll_A(1+i)^{-A-2}+(1+|t|)(2/3)^i .
 \end{aligned}
$$
For $i\ge1$, $\beta_i(x)=[x>3^{i-1}]\nabla_i(x)/x$, where
$\nabla_i=\Pi_i-\Pi_{i-1}$ and each $\Pi_i$ is nonnegative
of period $3^i$, mean one and maximum at most $2^i$. With the
real multiplier $\alpha$ in place of $\alpha^{\mathrm i t}$,
the source $\sigma_i$ is supported through $3^i$. The change
of multiplier costs at most $(1+|t|)/(3x)$ per unit input mass.

In
$$
 d_n(t)=L_t^{n-r}G_r+\sum_{r<i\le n} L_t^{n-i}\sigma_i(t)
                +\beta_{n+1}
$$
the middle sum is empty for $n<k$. Otherwise its first norm
is $O_A(k^{-A})$ since $(2/3)\exp(1/10)<1$. To bound $G_r$
above $3^k$, observe that $Sx\le2x$. A real source at date
$i$ reaches at most $2^{r-i}3^i\le3^k$. A change of multiplier
on an input of $\beta_i$ can contribute above $3^k$ only if
$2^{r-i+1}x>3^k$. Therefore
$$
 \sum_{y>3^k}|G_r(y)|
 \ll (1+|t|)\sum_{i=0}^r 2^i\sum_{x>3^k/2^{r-i+1}}x^{-2}
 \ll (1+|t|)(k+1)(2/3)^k .
$$

If $n\ge k$, then $\beta_{r+1}$ vanishes through $3^k$ and
$\|\beta_{n+1}\|_2\ll(2/3)^{k/2}$. If $n<k$ retain
$\beta_{n+1}$ through $3^k$ at date $r=n$. Above this cutoff
its numerator has period dividing $3^k$ and mean square
$O(2^{n+1})$ by the mean and maximum bounds. Summing the
squares in blocks $(a3^k,(a+1)3^k]$, $a\ge1$, costs at most
$O(2^{n+1}3^{-k}\sum_{a\ge1}a^{-2})=O((2/3)^k)$.
Hence $L_t^{n-r}([y\le3^k]d_r(t))$ approximates $d_n(t)$
with the error in (4).

It remains to remove starts above $2^{20k}$ at dates $j=r,r+1$.
For such a start with $y=S^jx\le3^k$, the inequalities
$$
 x\le2^{H_j(x)}y,\qquad
 1/x=3^j Q_j(x)2^{-H_j(x)}/y\le4^j2^{-H_j(x)}/y
$$
give $H_j(x)>(20-\log_2 3)k=:h_*$ and a bound for its weight.
The list of $j$ gaps and $y$ determine at most one start.
Multiply by $(4/3)^{H_j(x)-h_*}>1$ and sum over all gap lists.
The omitted first norm is at most
$$
 \sum_{y\le3^k}\frac{4^j}y(3/4)^{h_*}
       \left(\sum_{g\ge1}2^{-g}(4/3)^g\right)^j
 \ll (k+1)8^{k+1}(3/4)^{h_*}.
$$
This is exponentially small since $h_*>18k$ and
$8(3/4)^{18}<1$. The bound survives the remaining $n-r$
returns by first norm contraction. This proves (4).

## A mean square estimate independent of the depth

Take any sublist of the retained terms, with their signs, and
expand its squared norm before introducing the character at
$-\xi$. A pair of nonzero frequency $\omega$ from (1) costs
at most $2/(Rxz|\omega|)$ in the mean on $[0,R]$. Group
$x,z$ in dyadic intervals $[Y,2Y)$ and $[Z,2Z)$, and take
$Y\ge Z$ by interchanging the two terms if needed.

Fix $z,e,f$ and put $c=3^{e-f}$. Modulo $\ln 2$ the points
$\ln(cx/z)$ are separated by at least a constant times $1/Y$.
Indeed consecutive integers have this logarithmic spacing
and the last integer is at most $2Y-1$, below twice the first.
Any nonzero distance to zero on this circle is also $\gg1/Y$.
For the nearest multiple $j\ln2$ we have $j\ge-3$ since
$cx/z>1/6$. Thus $cx$ and $2^jz$ become integers of size
$O(Y)$ after clearing bounded denominators. If distinct their
logarithms differ by $\gg1/Y$. At distance zero, a nonzero
$\omega$ has $|\omega|\ge\ln2$.

It follows that the $l$th smallest nonzero $|\omega|$ is
$\gg l/Y$. Indeed an arc of radius $s$ about zero holds
$O(1+sY)$ points, and the preceding lower bound handles the
first few. Thus summing $2/(Rx|\omega|)$ over $x$ costs
$O(\ln(2Y)/R)$. Summing $1/z$ over its interval costs $O(1)$.
There are $O(k^2)$ pairs of intervals and $\ln(2Y)=O(k)$,
so all nonzero frequencies together cost $O(k^3/R)$.

At $\omega=0$ the absolute weights sum to $O(1)$ by (2).
With starts above $X\ge1$ they sum to $O(1/X)$ by (3).
For the sublist $V$ of terms with $x>X$ we have therefore
proved
$$
 \frac1R\int_0^R\|V(t)\|_2^2\,dt\ll X^{-1}+k^3/R.
$$
For the complete list the bound is $O(1+k^3/R)$.

## Taking both limits

Set $k=\lceil20\ln(R+2)\rceil$. For fixed $X$, all terms with
$x\le X$ pass both cutoffs for sufficiently large $R$ uniformly
in $n$, since $S^{r+e}x\le2^{k+1}X$. Write $E_{n,X}$ for the
squared norm using only these starts. The complete retained
list has first norm $O(k)$ by summing $1/x$ twice through
$2^{20k}$. As $R\le\exp(k/10)$, (4) costs $O_A(k^{1-A})$
in the squared norm throughout $[0,R]$. Removing $V$ costs
at most $2\|\widetilde d_{n,k}\|_2\|V\|_2+\|V\|_2^2$.
By Cauchy-Schwarz and the mean square bounds, with $A>1$,
$$
 \limsup_{R\to\infty}\sup_{n\ge0}\frac1R\int_0^R
             |E_n(t)-E_{n,X}(t)|\,dt\ll X^{-1/2}.             \tag{5}
$$

At fixed $X$ only finitely many trigonometric polynomials
$E_{n,X}$ occur by the interval property of the pairs.
For each fixed real $\xi$, averaging against
$e^{-\mathrm i t\xi}$ therefore extracts their coefficients
uniformly in $n$. These coefficients differ from $B_n(\xi)$
by $O(1/X)$ by (3). The character has modulus one, so (5)
and then $X\to\infty$ give
$$
 \lim_{R\to\infty}\sup_{n\ge0}|A_{n,R}(\xi)-B_n(\xi)|=0.
$$
Together with $B_n(\xi)\to B(\xi)$ this proves the joint
limit without a growth condition and the iterated limit
taking $R$ first. For fixed $R$, local uniform convergence
gives
$$
 \lim_{n\to\infty}A_{n,R}(\xi)
      =\frac1R\int_0^R e^{-\mathrm i t\xi}\mathcal D_2(t)^2\,dt .
$$
The same uniform estimate shows that this tends to $B(\xi)$
as $R\to\infty$. No spacing assumption on $\xi$ was used.

## Recovering an individual pair

Take coprime positive $u,v$ prime to six, $d\in\mathbb Z$ and
$\xi=\ln(u/v)-d\ln2$. In (2) the mixed dates give ratios
$u/(3v)$ and $3u/v$ already in lowest terms. Using the eventual
indicators and $I_{11}=I_{00}$ gives
$$
 \begin{aligned}
 uv B(\xi)=\sum_{a\ge1\ \mathrm{odd}}\frac1{a^2}\bigl(
    &2 I_{00}(au,av;d)\\
    &-\tfrac13 I_{10}(au,3av;d)
     -\tfrac13 I_{01}(3au,av;d)\bigr).
 \end{aligned}
$$
The two negative terms together lie in $[-2/3,0]$. Since
$$
 \sum_{j\ge1}\frac1{(2j+1)^2}
       <\sum_{j\ge1}\frac1{4j(j+1)}=\frac14 ,
$$
$I_{00}(u,v;d)=1$ gives $uv B(\xi)>2-(2/3)(1+1/4)=7/6$.
Otherwise the positive terms give $uv B(\xi)<2/4=1/2$.

Given $v>1$ prime to six, the integer
$u=4^bv+(4^b-1)/3$ is odd for $b\ge1$ and satisfies
$u\equiv v+b\bmod3$ by expanding $(1+3)^b$. If
$v\equiv1\bmod3$, take $b=1$, giving $u=4v+1$ prime to $3v$.
If $v\equiv2\bmod3$, choose $s\ge1$ with $4^s\equiv1\bmod v$,
which exists since multiplication by four permutes the residues.
Take $b=3s-1$. Then $3\nmid u$ and for every prime $p\mid v$
we have $p>3$ and $4^b\equiv4^{-1}\not\equiv1\bmod p$.
Hence $p\nmid u$ and $\gcd(u,3v)=1$.

For every admissible $b$ the identity $3u+1=4^b(3v+1)$ gives
$Su=Sv$ and $g(u)-g(v)=2b$. Thus $I_{00}(u,v;2b)=1$ exactly
when $v$ misses one. A first return to one itself deletes
both paths. The preceding inequalities at $d=2b$ are the
two assertions at $\lambda_v$.

## Bounded frequencies in the absence of another cycle

If $1,2$ is the only shortcut cycle, each path ending at an
odd site above one has distinct shortcut sites. Any repetition
would trap it on that cycle. We give the uniform reciprocal
bound needed here from `lemma_reciprocal_bound_distinct_sites`
and `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`.

On any segment of distinct sites consider the sites in
$[2^l,2^{l+1})$ for integral $l\ge1$. At most $l$ of them
have fewer than $l$ steps remaining. Among the rest, a site
with $j\le3l/5$ odd departures in the next $l$ steps has image
below $2\cdot3^j+(3/2)^j\le3\cdot3^{3l/5}$. Indeed the linear
part has factor $3^j/2^l$ and the added terms total at most
$\tfrac12\sum_{a=0}^{j-1}(3/2)^a$. These images are
distinct since they are still in the segment.

Over the entire interval each parity word of length $l$ occurs
once. Changing the start by $2^l h$ keeps the first $l$ parities
and changes the image by $3^j h$, since the difference stays
even until the last step. Taking $h=1$ gives opposite next
parities for the two lifts, proving the assertion by induction.
Thus the number with $j>3l/5$ is bounded by
$$
 (2/3)^{3l/5}\sum_{j=0}^l\binom lj(3/2)^j
       =\left(\tfrac52(2/3)^{3/5}\right)^l .
$$
Both exponential bases $3^{3/5}$ and $\tfrac52(2/3)^{3/5}$
are below two. After multiplication by $2^{-l}$ the three
counts sum over $l$ to an absolute constant. Adding a possible
site one proves a uniform reciprocal sum bound. It follows
from $\ln(1+1/(3x))\le1/(3x)$ that all retained paths have
$0\le c_j(x)\le C$ for some absolute $C$. By (1) all their
frequencies lie in $[-C,C]$, and the same holds for the
nonzero coefficients of $B$.

## An additional cycle

Choose an odd site $u$ on such a cycle. It exceeds one and
is prime to three as an odd image. Write $k$ for the number
of odd returns and $\ell$ for the shortcut duration per lap.
Then $\ell\ln2-k\ln3=c_k(u)>0$. By the construction above
choose $w=4^bu+(4^b-1)/3$ prime to $3u$. For $m\ge1$ put
$n=mk$. Then $S^nw=u$ with $H=H_n(w)=m\ell+2b$.

Set
$$
 D=2\cdot3^n,\qquad v=w+2^H u\,\frac{2^D-1}{3^n}.
$$
Starting from $2^2\equiv1\bmod3$, each cubing gains a factor
of three in the difference from one. Thus $3^{n+1}\mid2^D-1$.
It follows that $v$ is odd and congruent to $w$ modulo $3u$
and modulo $2^H$. In particular it is prime to $3u$. By the
parity calculation above, the first $H$ departures agree in
parity and contain $n$ odd ones. Hence
$$
 T^Hv=T^Hw+3^nu\,\frac{2^D-1}{3^n}=2^Du .
$$
The next $D$ halvings end at $u$. They extend the final gap,
so $S^nv=u$ with $H_n(v)=H+D$. Both paths miss one.
Consequently $I_{00}(u,v;-2b-D)=1$, and recovery gives
$uv B(\xi)>7/6$ at
$$
 \begin{aligned}
 \xi&=\ln(u/v)+(2b+D)\ln2\\
    &\le -m(\ell\ln2-k\ln3)-\ln(1-2^{-D}).
 \end{aligned}
$$
The inequality uses only the second summand defining $v$ as
a lower bound. The right side tends to $-\infty$ as $m$ grows.
Evenness supplies arbitrarily large positive frequencies too.
This proves the converse with no assumption on escaping paths.
