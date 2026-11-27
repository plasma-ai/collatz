---
name: theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_proof
desc: Explicit polynomial rows, a nonzero rational determinant, its full denominator and its binary divisibility prove the structured exclusion.
tags: []
sources: []
created: 2026-10-29T08:40:46Z
updated: 2026-11-26T21:53:56Z
---

# theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_proof

This is a self-contained author proof of
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|L1568's independence and integer-source bound]].
Write $r_n=(-1)^{\operatorname{popcount}(n\mathbin{\&}(n\gg1))}$,
$s_n=(-1)^n r_n$, and $F=(1,R,S)^T$.
Splitting binary indices gives

\[
r_{2n}=r_n,\quad r_{2n+1}=s_n,\quad
s_{2n}=r_n,\quad s_{2n+1}=-s_n.
\]

Consequently, as formal series and in every convergent specialization,

\[
F(X)=A(X)F(X^2),\qquad
A(X)=\begin{pmatrix}1&0&0\\0&1&X\\0&1&-X\end{pmatrix}.
\tag{1}
\]

## An explicit polynomial matrix

Use the following three integer polynomial rows:

\[
\begin{aligned}
P_0={}&(-2-2X^2,\ 1-X^3,\ 1+X^3),\\
P_1={}&(-2-2X^2+8X^3,\ 2-X-X^2-2X^3,\ -X+X^2),\\
P_2={}&(2+2X^2-4X^3+8X^5,\
       -2+X+X^2-2X^4,\ X-X^2-2X^3+2X^4).
\end{aligned}
\tag{2}
\]

Their degrees are $3,3,5$, and their coefficient one-norms are
$8,20,28$, respectively. Multiplying (2) by $F$, using the binary
recurrence to obtain its first thirteen coefficients, gives

\[
P_0F=-4X^{12}+O(X^{13}),\quad
P_1F=-8X^{11}+O(X^{12}),\quad
P_2F=4X^{12}+O(X^{13}).
\tag{3}
\]

All remaining coefficients are integers. Direct polynomial expansion gives

\[
\det\begin{pmatrix}P_0\\P_1\\P_2\end{pmatrix}=16X^{11}.
\tag{4}
\]

These are finite polynomial and coefficient identities, rather than an
assumed asymptotic degree profile. In particular, (4) proves invertibility
at every nonzero rational argument.

## Uniform nonvanishing and the complete price

Put $\beta=q/p$, $t=2^n$, $W=\beta^t$, and

\[
A_n(\beta)=A(\beta)A(\beta^2)\cdots A(\beta^{2^{n-1}}).
\]

For $n=0$ the product is the identity. Its entries are polynomials in
$\beta$ of degree at most $t-1$, with integer coefficients.
It is invertible because $\det A(X)=-2X$.
In the real absolute value, its induced row norm satisfies

\[
\|A_n(\beta)\|_\infty
\leq\prod_{i<n}(1+\beta^{2^i})
=\frac{1-\beta^t}{1-\beta}\leq\frac p{p-q}.
\tag{5}
\]

Let $a=(a_0,a_1,a_2)\in\mathbb Z^3\setminus\{0\}$ and suppose
$aF(\beta)=0$ in $\mathbb Q_2$. Set $h=aA_n(\beta)$.
This rational row is nonzero. By (4), some two of the three rows
$P_j(W)$, together with $h$, form an invertible matrix $M$.
The omitted row may depend on $n$; no fixed choice is required.
Every possible retained pair has degree sum at most eight.

Let $g=F(W)$. The first component of $g$ is one and
$Mg=(0,P_j(W)g,P_k(W)g)^T$. Every entry of $M$ is a 2-adic
integer, because $p$ is odd. By (3), the last two components of
$Mg$ are divisible by $q^{11t}$ in $\mathbb Z_2$.
Cramer's identity in column zero therefore gives

\[
v_2(\det M)\geq 11t\,v_2(q).
\tag{6}
\]

If the retained degrees are $d_j,d_k$, all denominators are cleared by

\[
Z=p^D\det M\in\mathbb Z\setminus\{0\},\qquad
D=(t-1)+(d_j+d_k)t\leq9t-1.
\tag{7}
\]

Multiplication by this odd power of $p$ does not change (6). A
nonzero integer with this divisibility has absolute value at least
$q^{11t}$. The determinant is at most the product of its row one-norms.
Equations (2) and (5) give the full real estimate

\[
q^{11t}\leq |Z|
\leq \frac{560\|a\|_1}{p-q}\,p^{9t}.
\tag{8}
\]

If $q^{11}>p^9$, (8) is impossible as $n\to\infty$, with the
same integer row $a$ throughout. Clearing the fixed denominators of
any rational relation reduces it to this case. Thus $1,R(\beta),
S(\beta)$ are linearly independent over $\mathbb Q$.

The real estimate in (8) concerns rational polynomial evaluations.
It does not identify a real series value with its 2-adic value.
No leading-coefficient valuation equality or regular-singularity theorem
is needed.

## A finite original-source bound

Suppose integer states obey the recurrence in the claim through $N$
steps. Telescoping the complete recurrence gives

\[
p(2y_0+1)+\sigma(p-q)\sum_{j<N}r_j\beta^j
=p\beta^N(2y_N+1).
\tag{9}
\]

The right side has valuation $N v_2(q)$. The omitted infinite series
has valuation at least $N v_2(q)$, so the integer row
$a=(p(2y_0+1),\sigma(p-q),0)$ satisfies
$v_2(aF(\beta))\geq N v_2(q)$. The same Cramer argument works
when $N\geq11t$: all three entries of $Mg$ have the required
valuation. The determinant is still nonzero for some retained pair,
since the rational row $h=aA_n(\beta)$ is nonzero.

For this particular row the first coordinate is unchanged by $A_n$,
while the sum of the absolute values of its other two coordinates is
at most $p-q$ times the product in (5), hence at most $p$.
Therefore

\[
\|h\|_1\leq p(2|y_0|+1)+p=2p(|y_0|+1).
\]

Together with (2) and (7) this proves, for every allowed $t$,

\[
q^{11t}\leq1120(|y_0|+1)p^{9t}.
\tag{10}
\]

The source $y_0$ is unchanged as $t$ increases. Under the strict
inequality, an infinite integer chain contradicts (10).

## Distinct forcing values and fixed suffixes

Let $C_j=(U+V)/2+(U-V)r_{j+b}/2$, with distinct integers
$U,V$ and fixed $b\geq0$. If an infinite integer chain
$q y_{j+1}=p y_j+C_j$ existed, its terminal term
$\beta^N y_N$ would tend to zero in $\mathbb Q_2$.
The complete recurrence would give

\[
p y_0+\sum_{j\geq0} C_j\beta^j=0.
\]

Since $\sum\beta^j=p/(p-q)$ is rational and $U\ne V$,
the suffix series $\sum r_{j+b}\beta^j$ would be rational.
But it equals

\[
\beta^{-b}\left(R(\beta)-\sum_{j<b}r_j\beta^j\right),
\]

contradicting independence. Interchanging the two forcing values merely
changes the sign. This argument pays every fixed prefix by a fixed
rational expression; it does not let the prefix grow with $t$.

## Native applications and controls

Composing a fixed shortcut parity word of length $\ell$, with $o$
odd steps, gives $2^\ell x'=3^o x+B$, with integral carry $B$.
The two words in each pair below have the same slope and distinct carries:

| Pair | $p,q$ | Carries in displayed order | Strict inequality |
| --- | --- | --- | --- |
| $110,101$ | $9,8$ | $5,7$ | $2^{33}>3^{18}$ |
| $1101110,1110110$ | $243,128$ | $287,251$ | $2^{77}>3^{45}$ |
| $11110111000,11110110100$ | $2187,2048$ | $2363,2491$ | $2^{121}>3^{63}$ |

Thus a Rudin-Shapiro ordering of any one pair cannot be the complete
block history of an infinite integer shortcut orbit. A fixed suffix
starting inside a word can first be advanced to its next word boundary.
This excludes only the stated orderings, not arbitrary binary orderings.

The constant word is a necessary degeneracy control. For
$f(X)=1/(1-X)$, its order-twelve two-row system contains the frozen
relation $(-1,1-X)$ and the row $(-X^{11},X^{11})$.
At the constant-forcing solution $y=-1$, the transported source row
is $p(-1,1-W)$. Retaining the frozen row makes the determinant zero;
the only nonzero omission keeps the costly row. Thus invertibility of
an approximation basis by itself does not give (8). The three uniformly
priced directions in (2) are essential.

The strict numerical criterion fails at $p/q=3/2$, since
$2^{11}<3^9$. Nothing here excludes general ceiling-map orbits.
The periodic $3x-1$ and $5x+1$ control cycles have no supplied
Rudin-Shapiro forcing history. The determinant argument applies to
such a map only when its actual block coding meets all the displayed
hypotheses; it gives no general control-map exclusion.

## Relation to the literature

Väänänen and Wu, *On linear independence measures of the values of
Mahler functions*, Proceedings of the Royal Society of Edinburgh A
148 (2018), 1297–1311, use Hermite-Padé determinants for related real
value questions; their Section 1.4 treats $R(z)$ and $R(-z)$.
The [primary manuscript](https://arxiv.org/abs/1604.01630) is context
for the method. No theorem from it is consumed here, no p-adic lifting
is inferred from its real statement, and no claim of priority is made.
