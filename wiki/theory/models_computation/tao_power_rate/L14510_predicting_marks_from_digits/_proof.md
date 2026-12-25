---
name: theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_proof
desc: |
  Center the marks on adjacent intervals. The shift law makes
  the rows asymptotically orthogonal. Calculate conditional
  variance for messages and bound the rank of the acceptance
  matrix for successive passes.
tags: []
sources: []
created: 2026-12-23T23:29:22Z
updated: 2026-12-23T23:37:00Z
---

# theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_proof

***

For [[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
we derive both assertions from the uniform shift law
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]].
The matrix below occurs also in `digit_gram` of
`paper/parts/p06_certificates/automatic_relations.tex`.

## Marks on adjacent intervals

Write $a(x)=f(x)-d(f)$, and set $A_{uv}=a(mu+v)$ for
$0\le u<R$, $0\le v<m$. At fixed $R$,

$$
\frac1m AA^{\mathsf T}\longrightarrow\sigma^2 I_R. \tag{1}
$$

Indeed the diagonal limits follow by subtracting two initial
sums of $a^2$, which has natural mean $\sigma^2$ by L14137.
For $u<u'$ put $h=(u'-u)m$. For either $c=u$ or $c=u+1$ with
$c>0$, divide $[0,cm)$ into intervals

$$
[2^{-j}cm,2^{1-j}cm),\qquad j=1,2,\ldots .
$$

For each fixed $j$ the ratio of $h$ to the left endpoint is
fixed and positive. Hence L14137 gives mean product
$a(x)a(x+h)$ tending to zero there. After the first $K$ intervals
the remaining sum, including the input zero, is $O_f(2^{-K}cm+1)$.
Divide by $m$, let $m$ grow and then let $K$ grow. Subtraction
gives the off-diagonal limit, with an empty lower interval if $u=0$.

## A message about the interval

The conditional mean minimizes the mean square error by expanding
the square. Given the message $J$ and the position $V$, replacing
$U$ by $U'$ gives an independent draw with the same law. Thus the
minimum equals

$$
\frac12\mathbb E[(A_{UV}-A_{U'V})^2].
$$

Given $U,U'$ the position $V$ is uniform. The mean squared distance
of two distinct rows tends to $2\sigma^2$ by (1), and rows with the
same index have distance zero. Finitely many entries of
the matrix in (1) control the error for every message rule.

For at most $r$ possible messages, summing only over those of
positive probability gives

$$
\Pr(U=U')=\sum_j\Pr(J=j)\sum_u\Pr(U=u\mid J=j)^2
\le\sum_j\max_u\Pr(U=u,J=j)\le r/R.
$$

Each nonempty class of a deterministic partition contributes
exactly $1/R$ to the equality probability. This gives the optimum.
For the binary example take $R=2^k$, $m$ a power of two and $r=2$.

## A bounded number of passes

For $X$ of length $n$, fix $1\le k<n$ and set $R=b^k$,
$m=b^{n-k}$. A high block encodes a row and a low block a column.
Fix a final state $s$. Record the state after each block on each
pass. Given the record, the starting state for each block is fixed
and the condition on that block concerns only its digits. The
inputs producing the record thus form a product of rows and
columns. Distinct records are disjoint. The indicator matrix $H$
for state $s$ has rank at most $D=q^{2p-1}$, since the last of
the $2p$ entries is fixed.

Suppress every row not fully contained in $[0,X]$. This does not
increase the rank. Let $P$ project orthogonally onto the column
space of this truncated $H$. By (1) the largest eigenvalue of
$AA^{\mathsf T}$ is $m(\sigma^2+o(1))$. Thus

$$
\|PA\|_F^2=\operatorname{tr}(PAA^{\mathsf T})
\le m D(\sigma^2+o(1)),
$$

where the squared Frobenius norm sums the squares of the entries.
Taking the inner product with $H$ uses only $PA$. Cauchy–Schwarz
and $\|H\|_F\le\sqrt{Rm}$ bound the absolute sum of $A_{uv}H_{uv}$
divided by $Rm$ by $\sqrt{D/R}(\sigma+o(1))$. The zero input
and at most one incomplete row cost $O_f(1/R)$ in this normalization.
Since $X\ge Rm/b$, letting $n$ grow and then $k$ grow gives

$$
\mathbb E[f(x)\mathbf 1_{\{S=s\}}]-d(f)\Pr(S=s)\longrightarrow0
$$

uniformly over readers. The limit in (1) is needed only for each
fixed $k$.

For each value $z$ of $G$ the indicator of $x>0$ and $G(x)=z$
is a mark, since the union of the defect sets is finite. Its mean
is the mass of $z$ by L14137.
Sum the last estimate over the $q$ states and any fixed finite
set of values. The range of $G$ is countable, and the laws through
$X$ converge to $\mu$ in total variation. The mass outside such a
finite set can therefore be made arbitrarily small in both joint
laws. This proves the assertion.
