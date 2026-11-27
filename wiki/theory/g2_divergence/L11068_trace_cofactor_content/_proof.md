---
name: theory/g2_divergence/L11068_trace_cofactor_content/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11068_trace_cofactor_content/_proof

***

This proves [[theory/g2_divergence/L11068_trace_cofactor_content/_index|the stated conditional result]].

Set $q=2^m$, $P=q-1$, $k=q/2$, $s=q/4$, and let
$H=(e_{i+j})_{0\leq i,j<P}$, with subscripts modulo $P$.
A nonzero trace functional takes the value one on $q/2$ field
elements. For a nontrivial cyclic shift, the two trace functionals
are distinct nonzero linear functionals over $\mathbb F_2$, hence
independent. They simultaneously take value one on $q/4$ elements.
The zero element contributes to neither count. Therefore

$$
HH^T=s(I+J),\qquad H\mathbf1=k\mathbf1,
$$

where $J$ is the all-one matrix. Since $P+1=q$,
$\det(s(I+J))=s^Pq=k^2s^{P-1}$, giving

$$
|\det H|=ks^{(P-1)/2},\qquad H^{-1}=H^T/s-J/k.
$$

The inverse formula follows by direct multiplication, using $k=2s$.
Every inverse entry is $1/k$ or $-1/k$. Removing any one row of $H$
therefore gives a cofactor vector all of whose absolute coordinates
are $s^{(P-1)/2}$. Their complete gcd is exactly that number, not
merely a divisor of it; the primitive coordinates are all $\pm1$.

Reversal and cyclic permutation of columns identify the stated contact
matrix with $H$ with one row removed. The preceding numerator coefficient
$A_h=\sum_{i=0}^h\beta_i e_{h-i}$ is the missing-row pairing and has
absolute value $k$. The next contact defect at $2h+1$ is that same
missing row, so it is nonzero. Thus $\ell=2h+1$. Both $A_h$ and
$\det H$ are powers of two up to sign, so they are units at every
odd prime. The sum of the primitive coordinates has absolute value one:
the cofactor vector is proportional to an inverse column, whose sum is
$1/k$. Consequently $Q(B)=k$.

For any $0<x=b/a<1$, $|B(x)|<1/(1-x)$ and $K=h$.
By [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065's full source price]],

$$
\mathcal P_\xi(B)<\frac{\xi(a/b)}{1-x}(a/b^2)^h
+\frac{ck}{a^h}.
$$

For a fixed source $\xi$, this tends to zero when $a<b^2$;
$k=(h+2)/2$. When $\gcd(a,M)=1$, this price contradicts source nonvanishing:
for an odd prime $p\mid a$, the homogeneous numerator reduces to
$MA_hb^h\ne0$ modulo $p$. This is the situation for the three sparse
parameter pairs. For arbitrary positive odd $M$, the following direct
periodic-prefix argument proves the stated exclusion without that
coprimality assumption. Two complete trace periods give a periodic
prefix of length $2P$, with period $P=h+1$, and a fixed ordinary source
cannot have such prefixes at unbounded $P$ when $b^2>a$.

For completeness that bound follows by writing the periodic generating
function as $A(X)/(1-X^P)$. The nonzero positive integer
$a^{P-1}[a y_0(1-x^P)+MA(x)]$ is divisible by $b^{2P}$ by the actual
finite path and is less than $a^P(y_0+c)$. For rows secured by a trace
prefix of length $2h+1=2P-1$ only, the same argument yields
$b^{2P-1}<a^P(y_0+c)$, also contradictory as $P\to\infty$.

To construct a single infinite code, start with any finite prefix $U$.
Choose $m>|U|$, and complete $U$ to a nonzero word of length $m$.
The map

$$
z\longmapsto(\operatorname{Tr}(z),\operatorname{Tr}(z\alpha),\ldots,
\operatorname{Tr}(z\alpha^{m-1}))
$$

is an isomorphism of $m$-dimensional binary vector spaces. Indeed,
$1,\alpha,\ldots,\alpha^{m-1}$ are a basis, and the trace pairing
is nondegenerate: the trace polynomial is nonzero of degree $2^{m-1}$,
so some field element has nonzero trace; multiplication by nonzero
$z$ is bijective. The chosen nonzero length-$m$ word therefore selects
a nonzero $z$, a cyclic phase of the full trace word. Extend through
two complete periods and repeat with $m$ larger than the entire secured
prefix. Each step preserves all earlier digits and secures a new
prime-unit trace row. The limit has unbounded nonzero principal
Hankel determinants. An eventually periodic word satisfies a fixed
linear recurrence after a finite prefix, so its infinite Hankel matrix
has finite rank. Thus the limit is not eventually periodic.

The construction can begin with any finite prefix, but it freely chooses
later digits. It does not choose the unique ordinary continuation of
one given positive integer. Finite CRT realizations in the evidence
use their own explicitly priced sources; the nested two-stage test
uses one source for its entire finite guard and asserts nothing beyond it.
