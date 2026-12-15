---
name: theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_proof
desc: |
  Bound visits to sites where the weights are spread out.
  Sum the long paths over large sources and count short paths
  by averaging over residue classes.
tags: []
sources: []
created: 2026-12-15T06:06:59Z
updated: 2026-12-15T06:06:59Z
---

# theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_proof

[[theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_index|..]]

***

Use the [[theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_index|odd return and path weights of the statement]]. Fix $s>1$, put $X=3^\ell$ and $t=\lfloor v\ell/200\rfloor$, and let $\ell$ tend to infinity.

## A bound on distinct segments

For either sign let $T_\pm$ halve even inputs and send odd inputs to
$(3x\pm1)/2$. A length-$k$ parity word specifies one residue modulo
$2^k$. Indeed, the two lifts at step $i$ differ after $i$ steps by
$3^a$ for $a$ odd departures, so the next parities differ.
Among starts up to $Y$, at most
$$
(Y+2^k)e^{-.0162 k}
$$
have more than $.59k$ odd departures. For a uniform word the centered
count has exponential moment $\cosh(\lambda/2)^k\le e^{k\lambda^2/8}$,
so take $\lambda=.36$. All other images are at most
$$
Y(3^{.59}/2)^k+(3/2)^k
$$
by summing the absolute affine corrections.

With $Y=3^k$ this gives $O(Y^{.986})$ distinct images, since
$1-.0162/\ln3<.986$ and $1.59-\log_3 2<.98$. The iterate is injective
on periodic sites. It is also injective on any distinct orbit segment
after discarding the last $k$ positions. Hence $O(Y^{.986})$ bounds
both the number of periodic sites up to $Y$ and the number of sites
up to $Y$ on any distinct segment. Summing over successive bands of
ratio three bounds the sum of reciprocals on every such segment by
an absolute constant.

## Visits to roots with a branch bound

Along $x_i=U^i(z)$ with $x_m=n$, multiplication of the step identities
gives
$$
(3^m/2^A)^s=(n/z)^s\prod_{i<m}(1+1/(3x_i))^{-s}.
$$
Each source visits a nonperiodic root at most once, so
$n^{-s}\le H_s(n)=V_s(n)/n^s\le\zeta(s)$ there. At a periodic root
the same upper bound applies to the normalized first arrivals. Each
additional lap multiplies the weight by a fixed factor strictly
below one by the product formula, proving finiteness everywhere.

Put $d=.003v$. Let $B$ consist of all nonperiodic odd roots in
$[X,3X)$ with $M_s(n)\le1-(3X)^{-d}$. For $y=U(x)$ we have
$$
\ln H_s(y)-\ln H_s(x)=-\ln b_s(x,y)-s\ln(1+1/(3x)).
$$
The first term is nonnegative and at least $(3X)^{-d}$ on arrivals
in $B$. A path ending in $B$ has distinct shortcut sites, since any
repeat would make the endpoint periodic. The total loss from the
second terms is therefore $O_s(1)$. Telescoping through any arrival
in $B$ bounds the number of visits from $z$, including a possible
initial visit, by
$$
O_s\bigl(X^d(1+\ln z)\bigr). \tag{1}
$$
This uses no bound on the duration of the path.

## Paths of depth at least $\ell$

Set $u=1+v$, $Y=X^{1.01}$. Exclude all periodic roots in the band
and those members of $B$ reached from either of two sets of odd
sources. The first consists of $z\le Y$ with more than $.59\ell$ odd
departures in the first $\ell$ shortcuts. The second consists of all
odd sources below $X^{.98}$. The excluded set $E$ satisfies by (1)
$$
|E|\ll_s X^{.986}+X^d\ln X
\left(X^{1.01-.0162/\ln3}+X^{.98}\right).
$$
Every path of at least $\ell$ odd returns to $B\setminus E$ starts
above $Y$. Indeed, any remaining source up to $Y$ has
$T_+^\ell z<X^{.98}$ for large $\ell$, since
$1.60-\log_3 2<.98$. Its odd part still reaches the given odd
endpoint, which occurs no earlier than shortcut date $\ell$.

Let $L(n)$ be the weight at exponent $u$ from sources above $Y$ at
all depths. By (1) and the path identity,
$$
\sum_{n\in B} L(n)\ll_s X^{u+d}\sum_{z>Y}z^{-u}(1+\ln z)
\ll_s X^{u+d}Y^{1-u}\ln X.
$$
For $1\le j\le t$ let $C_j$ consist of odd $n\in[X,3X)$ with
$3^j\mid n+1$. Its size is $X/3^j\ge X^{1-.005v}$. Dividing the
two whole-band bounds by this size yields uniformly
$$
\frac{|E|}{|C_j|}\ll_s X^{-1/2000},\qquad
\mathbb E_{C_j}[1_B L]\ll_s X^{-.002v}\ln X. \tag{2}
$$
Here $.01+.008v\le .014$ and $.0162/\ln3>.0145$.

## Short paths outside the first branch

Read an inverse word from the root, using $R_a(n)=(2^a n-1)/3$
when integral, $a\ge1$. Let $D_u$ count the weight of the empty
path and all words whose first exponent differs from one. Let $S$
be its part of depth less than $\ell$. We claim
$$
\mathbb E_{C_j} S\ll_s 1. \tag{3}
$$

The $X$ odd roots in the band represent every residue modulo $3^\ell$
once. A word of length $m$ is admissible on one residue modulo $3^m$.
Indeed, shifting an admissible root by $3^i$ changes the site after
$i$ inverse steps by $2^{A_i}$, where $A_i$ sums the first $i$
exponents. Hence exactly one of the three lifts permits the next
specified step. Thus through depth $j$ the allowed words are exactly
those at the signed root $-1$. For each allowed prefix of length
$j$, an extension of length $k$ with $j+k<\ell$ occurs on a fraction
$3^{-k}$ of $C_j$. Summing the mean weights over these extensions
multiplies the prefix weight by
$$
\gamma^k,\qquad \gamma=\tfrac13\sum_{a\ge1}(3/2^a)^u
=3^{u-1}/(2^u-1)<1.
$$
The inequality follows by strict concavity of
$\ln(2^u-1)-(u-1)\ln3$ between its zeros at one and two.

Negating the sites of a word at $-1$ whose first exponent exceeds one
gives a path to one under the odd return of $T_-$. It is a first
arrival because one is fixed and the first inverse step avoids its
self-loop. All shortcut sites through that arrival are distinct.
For its source $z$ and odd sites $z_i$ the weight is
$$
z^{-u}\prod_{i<m}(1-1/(3z_i))^{-u}\ll_s z^{-u}
$$
by $-\ln(1-1/(3z_i))\le1/(2z_i)$ and the reciprocal bound.
Each source supplies at most one first
arrival over **all** depths. Their total weight is therefore bounded
by a constant times $\zeta(u)$. Including the empty path and
multiplying the depth-$j$ contribution by at most $1/(1-\gamma)$
proves (3). All weight sums are nonnegative.

## Comparing the full branch fractions

Put $w=(3/2)^u$. On $C_j$ the first $j$ inverse exponents can all
equal one because $R_1(n)+1=2(n+1)/3$. This gives
$V_s(n)\ge w^{js/u}$. If $M_s(n)\le1-\delta$, then
$$
D_u(n)^{s/u}\ge D_s(n)\ge\delta V_s(n)\ge\delta w^{js/u},
$$
where the first inequality raises individual weights to $s/u\ge1$.
For $(3X)^{-d}\le\delta<1$ every such root outside $E$ belongs to
$B$ and has $D_u\le S+1_B L$. Thus (2), (3) and the first moment
bound give
$$
\Pr_{C_j}\bigl(n\text{ periodic or }M_s(n)\le1-\delta\bigr)
\ll_s X^{-1/2000}+\delta^{-u/s}w^{-j}. \tag{4}
$$

For fixed $\epsilon$ take $j\ge1$ least with
$K_s\epsilon^{-u/s}w^{-j}\le1/4$, where $K_s\ge1$ bounds the
implicit constant in (4). Eventually $j\le t$ and at least half
of $C_j$ passes. Taking $3X\le N<9X$ gives lower density among
odds at least $1/(9\cdot3^j)\gg_s\epsilon^{1/(sc)}$.

For the second assertion take $j=t$ and $\delta=(3X)^{-\beta}$.
Since $\beta\le d$, we have $(3X)^{-d}\le\delta\le n^{-\beta}$
throughout the band. The proportion of exceptions is therefore
$O_s(X^{-1/2000}+X^{-u(cv/200-\beta/s)})$, which tends to zero.
