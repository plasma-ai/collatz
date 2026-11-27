---
name: theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_proof
title: "L5196: Arithmetic budgets for a fixed number of actual bursts — proof"
desc: "The rational Subspace Theorem bounds fixed-run odd counts, with arbitrary even tails and an explicit treatment of exceptional subspaces."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5196: Arithmetic budgets for a fixed number of actual bursts — proof

***

Put $T(n)=(3n+1)/2$ on odd positive integers and $T(n)=n/2$ on even
ones. For each odd endpoint $n_i$, define the actual complete runs by

$$
n_i+1=2^{k_i}v_i,\quad v_i\text{ positive odd},\qquad
 e_i=v_2(3^{k_i}v_i-1),\qquad
 n_{i+1}=\frac{3^{k_i}v_i-1}{2^{e_i}}.
$$

Thus $k_i,e_i\ge1$. These are successive portions of one positive
integer orbit, including after it reaches the usual cycle. Write
$H=\log_2(n_0+1)$ and $a=\log_2 3$.

## Imported theorem and scope

We use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated on printed page 741 of Corvaja–Zannier, *On the length of the
continued fraction for values of quotients of power sums*, J. Théorie
Nombres Bordeaux 17 (2005), 737–748. For a fixed dimension $d$, fixed
independent rational linear forms $L_{j,p}$ at each $p\in\{\infty,2,3\}$,
and fixed $\delta>0$, the integer vectors $x\ne0$ with

$$ \prod_{p\in\{\infty,2,3\}}\prod_{j=1}^d|L_{j,p}(x)|_p
       \le \|x\|_\infty^{-\delta} $$

lie in finitely many proper rational subspaces. No primitive-vector
hypothesis is required. The published theorem is imported, not proved
here. Its statement was checked against the printed page. The applications
below supply the forms, height bounds and exceptional-subspace arguments.
Nothing in this import is uniform in growing dimension, and no effective
constants are asserted.

## Two odd runs and the intervening complete even tail

For every $\varepsilon>0$ there is $C_\varepsilon$ such that

$$ k_0+e_0+k_1\le(1+\varepsilon)H+C_\varepsilon. \tag{P2} $$

Set $x=3^{k_0}v_0$, $y=2^{e_0}$. The actual next odd cofactor gives
$x+y-1=2^{e_0+k_1}v_1$. On $(x,y,1)$ use coordinate forms at infinity
and three, and $(X+Y-Z,Y,Z)$ at two. The product is exactly

$$ \frac{v_0/3^{v_3(v_0)}}{2^{e_0+k_1}}
       \le 2^{H-k_0-e_0-k_1}. \tag{1} $$

The forms are independent. Also $y\le x\le(n_0+1)^a$. If (P2) failed
with no additive constant along infinitely many $n_0\to\infty$, the
vectors would lie in finitely many fixed rational hyperplanes. Choose
an infinite subsequence in one such plane.

If $e_0$ is bounded, fix its value and instead use $(x,1)$ with the
sum $X+(2^{e_0}-1)Y$ at two and coordinates at infinity and three.
The product remains (1). A proper rational line contains at most one
point $(x,1)$, whereas $x\to\infty$, a contradiction.

Otherwise pass to $e_0\to\infty$. Write the fixed plane as
$Ax+By+C=0$ with integer coefficients. Necessarily $A\ne0$. Since
$x\equiv1\pmod {2^{e_0}}$, reduction modulo $2^{e_0}$ forces $C=-A$.
It follows that $n_1=(x-1)/y=-B/A=c$ is one fixed positive integer;
in particular $k_1$ is fixed. The identity

$$ c2^{e_0}+1=3^{k_0}v_0 $$

implies $k_0=o(e_0)$: otherwise, on a subsequence with
$k_0\ge\eta e_0$ for some $\eta>0$, use $(2^{e_0},1)$, coordinate
forms at infinity and two, and $(cX+Y,Y)$ at three. Their product is at
most $3^{-k_0}$, so the two-dimensional theorem again gives finitely many
lines containing infinitely many distinct $(2^{e_0},1)$, impossible.
Consequently

$$ H=e_0-(a-1)k_0+O_c(1),\qquad
 k_0+e_0+k_1-H=ak_0+O_c(1)=o(H). $$

This contradicts the selected proportional violations. Only finitely
many exceptions remain and their excess is absorbed in $C_\varepsilon$.

## Any fixed number of odd runs, with unrestricted even tails

For each fixed $r\ge1$ and $\varepsilon>0$ there is $C_{r,\varepsilon}$
such that

$$ \sum_{i=0}^{r-1}k_i\le(1+\varepsilon)H+C_{r,\varepsilon}. \tag{PB} $$

The case $r=1$ follows from $2^{k_0}\le n_0+1$. For $r\ge2$ put

$$
N=\sum_{i=0}^{r-2}k_i,\quad
D=\sum_{i=1}^{r-1}k_i+\sum_{i=0}^{r-2}e_i,\quad
A_j=\sum_{i=1}^{j}k_i+\sum_{i=0}^{j-1}e_i,\quad
B_j=\sum_{i=j+1}^{r-2}k_i,
$$

$$ X=3^Nv_0,\qquad U_j=(2^{e_j}-1)2^{A_j}3^{B_j}
       \quad(0\le j\le r-2). $$

The actual identities
$3^{k_i}v_i+(2^{e_i}-1)=2^{e_i+k_{i+1}}v_{i+1}$ compose to

$$ X+\sum_{j=0}^{r-2}U_j=2^Dv_{r-1}. \tag{PI} $$

All coordinates and the total sum are positive. The intermediate sums
retain the same path, and give

$$
v_2\left(X+\sum_{j<h}U_j\right)=A_h\quad(1\le h\le r-2),\qquad
v_2(U_h)=A_h,
$$

$$ A_{h+1}-A_h=e_h+k_{h+1},\qquad
D-A_{r-2}=e_{r-2}+k_{r-1}. \tag{PC} $$

In dimension $r$, use coordinate forms at infinity and three. At two,
replace the $X$ coordinate by the sum (PI) and keep the $U_j$ coordinates.
The form product is

$$
\frac{v_0}{3^{v_3(v_0)}}
 \frac{\prod_{j=0}^{r-2}(2^{e_j}-1)/3^{v_3(2^{e_j}-1)}}{2^D}
\le \frac{v_0}{2^{\sum_{i=1}^{r-1}k_i}}
=2^{H-\sum_{i=0}^{r-1}k_i}. \tag{FP}
$$

Thus even tails of arbitrary size are included in the product. For fixed
$r$ the coordinate height is at most $(n_0+1)^{C_r}$, since
$n_{i+1}+1\le(n_i+1)^a$ and each $k_i,e_i=O_r(H)$.
A proportional violation of (PB) therefore meets the imported theorem's
small-product hypothesis.

### Exceptional hyperplanes when all connecting gaps grow

Suppose each $g_i=e_i+k_{i+1}$ tends to infinity on a subsequence.
In a fixed hyperplane
$c_X X+\sum c_jU_j=0$, clear denominators. Since $U_0$ is odd and
$X+U_0$ is divisible by $2^{A_1}$, reduction modulo $2^{A_1}$ forces
$c_0=c_X$. (For $r=2$, use the final precision $D$ instead.)
Combine that prefix; its exact valuation is $A_1$ by (PC). Reduction at
the next precision, after division by $2^{A_1}$, forces the next coefficient
to equal $c_X$. Repeat, using the final precision $D$ for the last
coordinate. Each coefficient difference is divisible by an unbounded
power of two and hence is zero. The plane becomes
$c_X(X+\sum U_j)=0$, impossible for nonzero coefficients and positive (PI).

### Grouping bounded connecting gaps

Prove (PB) by induction on $r$. If it failed, there would be an infinite
sequence $n_0\to\infty$ with
$\sum k_i>(1+\varepsilon)H$. Pass to a subsequence on which every
$g_i$ is either fixed or tends to infinity. If the last gap is fixed,
$k_{r-1}$ is fixed; induction for $r-1$ with $\varepsilon/2$ contradicts
the violation for large $H$.

Otherwise join consecutive offset coordinates $U_j$ across every fixed
gap. A group with indices $s,\ldots,t$ factors as

$$ G_{s,t}=\sum_{j=s}^tU_j=2^{A_s}3^{B_t}C_{s,t}. $$

Its coefficient $C_{s,t}$ is positive and odd. For each internal fixed
gap, refine the subsequence to fix its two positive summands
$e_j,k_{j+1}$. There are finitely many choices. The factorization then
shows

$$ 0<C_{s,t}\le C_*2^{e_t}, $$

where $C_*$ depends only on these fixed internal values. Indeed every
term except the last has fixed relative exponents, and the last has a
fixed multiplier times $2^{e_t}-1$.

Use $X$ and these grouped coordinates, again replacing $X$ by their
total sum at two. The product is

$$ \frac{v_0/3^{v_3(v_0)}}{2^D}
       \prod_{\text{groups }[s,t]}\frac{C_{s,t}}{3^{v_3(C_{s,t})}}
 \le C_*2^{H-\sum k_i}. $$

The internal fixed tails can be absorbed into $C_*$; all other even
exponents cancel against the denominator as in (FP). The height still
has a fixed power bound. Grouping preserves (PI) and the exact partial-sum
valuations (PC) at group endpoints. Every remaining gap between groups,
and the final gap, tends to infinity. The preceding coefficient-matching
argument excludes each of the finitely many exceptional hyperplanes.
This completes the induction. No bounded-tail assumption has entered.

## Consequences and limits

First, for the actual odd endpoints of any fixed positive integer orbit,
put $H_t=\log_2(n_t+1)\ge1$. The identity for a burst gives

$$ H_{t+r}\le H_t+(a-1)\sum_{i=t}^{t+r-1}k_i
 \le [1+(a-1)(1+\varepsilon)]H_t+C'_{r,\varepsilon}. $$

Fix $\varepsilon>0$ and take an arbitrarily large fixed $r$. Iterating
this inequality on each residue class modulo $r$ proves
$H_t=O_\delta(e^{\delta t})$ for every $\delta>0$, with constants allowed
to depend on the original. Therefore $\log H_t/t\to0$. This allows
ordinary exponential divergence in the integers and gives no stopping bound.

For a literal positive state $z$, let $m$ be its odd part and define
its canonical rank by $\rho(z)=(m+1)(2/3)^{v_3(m+1)}$. In particular
$\rho(z)\le z+1$. Second, consider any fixed actual source progression
whose boundary $x$ is a positive affine function of its original rank $R$. Define
$\mathcal B(x)=T^{\operatorname{bitlength}(x)}x$. For each fixed $r$, all
sufficiently large sources having no original-rank drop through two such
blocks must have more than $r$ completed bursts in that window.
If not, the window intersects at most $r+1$ odd runs, and (PB) bounds its
odd count $A$ by $(1+\varepsilon)\log_2R+O(1)$. No original-rank drop
implies that every literal state is at least $R-1$, since its canonical
rank is at most that state plus one. The total window length $S$ satisfies
$S\ge2\log_2(R-1)$ and $S=O(\log R)$; the latter uses $T(n)\le2n$.
The literal orbit identity gives

$$ \log_2 x_{\rm end}=\log_2 x+aA-S+O(S/R), $$

where the error sums $\log_2(1+1/(3x_t))$ over the odd steps. Choose
$a(1+\varepsilon)<2$. The right side is eventually less than
$\log_2(R-1)$, a contradiction. This is a qualitative divergence of the
burst count, with no rate. It applies in particular to the fixed source
progression used in L5195; it is not a uniform two-block payment theorem.

The proof uses actual integer vectors, positive coordinates and exact
intermediate valuations, not independent residue densities or a 2-adic
limit. Its fixed-$r$ constants may grow with $r$. Cycles in the control
maps remain compatible with such constants; their positive occupation
atoms are not excluded. The two-block consumer specifically uses the
literal multiplier three and the positive-one correction. No bound on
occupation energy, growing-dimension product, or convergence is claimed.

## Verification scope

The finite evidence checks the three-coordinate product, positive
multi-run identities, and every grouping at the tested dimensions on
actual paths. These checks can refute an algebraic mistake but do not
verify the imported theorem or the ineffective constants. The entire
application and its exceptional-subspace argument are author-recorded.
