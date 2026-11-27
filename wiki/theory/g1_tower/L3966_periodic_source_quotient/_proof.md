---
name: theory/g1_tower/L3966_periodic_source_quotient/_proof
desc: "Exact circuit quotients and endpoint replacement over both the reals and the localization at two."
tags: []
sources: []
created: 2026-10-28T07:31:25Z
updated: 2026-10-28T07:31:25Z
---

# theory/g1_tower/L3966_periodic_source_quotient/_proof

All vector spaces initially have rational data and are considered over the
reals when defining a norm. Put $K=\ker C$ and

$$
\|b\|_W=\sum_i W_i|b_i|,\qquad
h(z)=\min\{\|b\|_W:b\in K,\ Eb=z\}.
$$

Positive weights make the relevant sublevel sets compact, so the minimum
exists. Its unit ball is $E(K\cap\{\|b\|_W\le1\})$. If $E(K)$ is
proper, this is a norm on that subspace, not an asserted norm on the whole
plane. The zero-dimensional case is allowed.

## The complete section and its projected price

A nonzero vertex $b$ of the section has $\|b\|_W=1$. Let $S$ be its
support. If the kernel supported on $S$ has dimension at least two, choose
a nonzero supported kernel vector $u$ with
$\sum_{i\in S}W_i\operatorname{sign}(b_i)u_i=0$. For sufficiently small
$\epsilon>0$, both $b+\epsilon u$ and $b-\epsilon u$ have the same signs
on $S$, weighted norm one and contact value zero. This contradicts being
a vertex. Hence the supported kernel is one dimensional and $S$ is a
minimal dependent column support: a circuit.

Conversely a normalized circuit vector is a vertex. In any midpoint
decomposition into two section points, equality in the weighted triangle
inequality forces both points to vanish outside $S$ and to have its signs.
The one-dimensional supported kernel then forces both to equal $b$.
The section is therefore the convex hull of zero and the two normalized
vectors on each circuit. Including zero also covers $K=\{0\}$, when
there are no circuits. Projecting proves the stated unit-ball formula. If $C$
has row rank $r$ and every $r$-column minor is nonzero, the circuits all
have $r+1$ columns and can be written by cofactors. Without this hypothesis
one must include smaller circuits, including zero-column singletons.

The defining linear program for rational $z$ has rational coefficients,
so an attained basic optimal solution is rational. If each $W_i$ is at
least the absolute column sum of $E_i$, then
$h(z)\ge\|z\|_1$ by the triangle inequality.

Here is the exact primitive price, without an integrality shortcut.
Let $b$ be any rational lift of a nonzero rational image $z$. Let $L$ be
the least denominator clearing $z$, let $G=\gcd(Lz)$, and choose $T$
clearing every coefficient of $b$ and every coordinate of $z$. Then
$E(Tb)=Tz$ has full gcd $(T/L)G$. Its primitive image is $(L/G)z$ and
its paid coefficient cost is

$$
\frac{T\|b\|_W}{(T/L)G}=\frac LG\|b\|_W.
$$

Removing a common coefficient gcd first changes neither ratio. At a fixed
source, multiplying the image by $L/G$ changes its actual value valuation
by exactly $\nu_2(L/G)$. In particular an even image divisor cannot give
free precision. Applying this to an optimal rational lift proves the
price statement for the quotient norm.

## Simultaneous replacement of contacts, image and weights

Write an augmented column as $v_i=(C_i,E_i)$. On one phase chain suppose

$$
v_\ell=v_*+R^{-\ell}(v_0-v_*),\quad
W_\ell=W_*+R^{-\ell}(W_0-W_*),\qquad 0\le\ell\le m.
$$

For $m>0$ put

$$
\theta_\ell=\frac{R^{m-\ell}-1}{R^m-1}.
$$

Then $v_\ell=\theta_\ell v_0+(1-\theta_\ell)v_m$ and
$W_\ell=\theta_\ell W_0+(1-\theta_\ell)W_m$. Since $R>0$ and
$R\ne1$, $0\le\theta_\ell\le1$ whether $R$ is above or below one.
Singleton chains require no replacement.

Let $P$ replace every such column by its two endpoint coefficients, and
leave all other columns unchanged. If $A=[C;E]$ and $A'$ consists of
the retained columns, then

$$
A'P=A,\qquad W'P=W,
$$

with $P$ entrywise nonnegative. Consequently $b'=Pb$ has the same
contacts and image as $b$, while
$\|b'\|_{W'}\le\|b\|_W$. Conversely a retained lift extends by zeros
to an original lift with identical cost. These two inequalities prove
equality of the complete quotient norms, not just a comparison for a few
sampled image vectors.

Now let $\mathbb Z_{(2)}$ be the rationals with odd denominator. Because
$\nu_2(R)>0$, $R^m-1$ is an odd unit in this ring. Both
$\theta_\ell$ and $1-\theta_\ell$ lie in $\mathbb Z_{(2)}$. Thus
$P$ is a matrix over $\mathbb Z_{(2)}$. Replacement and retained-column
inclusion show equality of the complete augmented column modules over
this ring. Taking the slice whose contact coordinates are zero gives

$$
E(\ker_{\mathbb Z_{(2)}}C)
 =E'(\ker_{\mathbb Z_{(2)}}C').
$$

Every linear evaluation at a fixed two-adic source therefore has the
same value ideal before and after compression. Any index or source
congruence determined by this local image is identical. Clearing the
replacement coefficients uses only odd denominators and loses no
dyadic precision. These assertions do not identify the image with a
particular congruence lattice without a separate source-image check.

## Why complete periodic pieces supply phase chains

Inside a repeated parity cell with $L>0$ total letters and $O$ odd
letters, moments at the same phase in consecutive cells satisfy
$a_{j+q}=R a_j$ with $R=2^L/3^O$, where $q$ is the number of runs in
the cell. Fixed-phase partial sums of these geometric moments are affine
functions of $R^\ell$. Moving a coefficient column forward by one cell
shifts every contacted moment backward by that cell, so its moment
coordinates are proportional to $R^{-\ell}$ and its head coordinates
are affine functions of $R^{-\ell}$.

For the positive original-source column
$(1,1+c\,\mathrm{head})$, its weight is $2+c\,\mathrm{head}$.
Thus contacts, image and weights have exactly the chain form. A fixed
complete positive-map prefix acts by a fixed linear map on the image;
the weights with its full absolute coefficients obey the same affine
identity. Boundary columns, and any column whose contact footprint
crosses an irregular boundary, must remain. At most two columns per
phase suffice within a qualifying chain. The algebra applies equally
to multiplier-five moments with $R=2^L/5^O$, but it supplies no useful
height bound or orbit exclusion there.

## Scope of the integer implication

Compression does not assert existence of a positive integer source.
When there is one, all retained forms still evaluate at that same
original integer $M$. A nonzero form satisfies
$2^{\nu_2(UM+V)}\le |UM+V|\le M h(U,V)$ for $M\ge1$.
The theorem preserves exact zeros as well as nonzero values. Hence the
seed-seven and signed-seventeen cycles do not contradict it: the
additional cofinal nonzero-gain hypothesis is absent. The universal
supplier of that hypothesis remains open.
