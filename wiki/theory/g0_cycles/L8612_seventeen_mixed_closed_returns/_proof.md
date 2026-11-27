---
name: theory/g0_cycles/L8612_seventeen_mixed_closed_returns/_proof
desc: "Exact mixed-return rows, closed generator words, full-conductor integrality and primitive rank."
tags: []
sources: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# theory/g0_cycles/L8612_seventeen_mixed_closed_returns/_proof

***

For a positive exponent word $v$, put $k=|v|$, $a=\sum v_i$ and

$$
F_v(y)=\frac{3^ky+\rho(v)}{2^a},\qquad
\rho(v)=\sum_{i=0}^{k-1}3^{k-1-i}2^{v_0+\cdots+v_{i-1}}.
$$

At paired boundaries $x=18w+1$, source label $s$ gives

$$
2^{s+4}w'=3^{s+2}w+d_s,\qquad(d_0,d_1,d_2)=(0,1,5).
$$

Write $Z_{h,j,b}(w)=17\,2^h3^jw+b$. The states are

$$
\begin{gathered}
U=(1,0,3),\quad J=(4,-1,5),\quad H=(2,-1,1),\quad
W=(1,-1,7/3),\quad X=(3,-1,37/3),\\
T=(2,0,11),\quad V=(3,0,13),\quad B=(3,0,29),\quad
Q=(0,0,3),\quad G=(-1,0,1),\quad R=(0,0,2).
\end{gathered}
$$

## Complete identities

Each target string lists individual positive exponents.

| Initial | Source label | Target string | Final |
|---|---:|---|---|
| $U$ | 1 | 311 | $U$ |
| $U$ | 2 | 2121 | $U$ |
| $U$ | 0 | 1 | $J$ |
| $J$ | 1 | 5111 | $U$ |
| $J$ | 0 | 42 | $H$ |
| $H$ | 0 | 22 | $H$ |
| $H$ | 1 | 3111 | $U$ |
| $W$ | 1 | 122 | $W$ |
| $W$ | 2 | 1111 | $X$ |
| $X$ | 0 | 113 | $T$ |
| $T$ | 0 | 12 | $V$ |
| $V$ | 1 | 511 | $U$ |
| $V$ | 2 | 4121 | $U$ |
| $V$ | 0 | 3 | $J$ |
| $J$ | 2 | 6111 | $W$ |
| $H$ | 2 | 4111 | $W$ |
| $X$ | 1 | 1112 | $B$ |
| $B$ | 1 | 422 | $Q$ |
| $Q$ | 0 | 13 | $R$ |
| $Q$ | 0 | 14 | $G$ |
| $G$ | 0 | 22 | $G$ |
| $G$ | 0 | 21 | $R$ |
| $R$ | 2 | 311 | $W$ |

For every row $(h,j,b),s,v,(h',j',b')$, coefficient and constant
comparison is exactly

$$
k=s+2+j'-j,\qquad a=s+4+h-h',
$$

$$
\rho(v)=2^ab'-3^kb+17\,2^h3^{j'}d_s.
$$

Thus each row satisfies $F_vZ_{h,j,b}=Z_{h',j',b'}F_s$ as a rational
affine identity. These three equalities can be checked separately for
each displayed row; the evidence does so without a search or a carry bound.
Both count phases and the intercept telescope on a closed path.

## Closed generators and connectors

For $c\ge1$, the path $U\xrightarrow{0^c2}W$ has target

$$
1\mid6111\quad(c=1),\qquad
1\mid42\mid(22)^{c-2}\mid4111\quad(c\ge2).
$$

From $W$, source $2001$ gives $1111\mid113\mid12\mid511$ and
source $2002$ gives $1111\mid113\mid12\mid4121$, both ending at
$U$. After $200$, each additional zero first reaches $J$, then $H$,
where further zeros loop. The rows from $J,H$ to $U$ prove
$W\xrightarrow{2\,0^d1}U$ for every $d\ge2$.
The rows from $J,H$ to $W$ instead prove
$W\xrightarrow{2\,0^d2}W$ for every $d\ge3$.
This last generator has $2d-2$ target blocks against $2d+4$ source
blocks, a loss of six. Label one loops at $W$ with target 122.

The other closed $W$ generator, $211\,0^c2$, uses

$$
1111\mid1112\mid422\mid13\mid311\quad(c=1),
$$

$$
1111\mid1112\mid422\mid14\mid(22)^{c-2}\mid21\mid311
\quad(c\ge2).
$$

For $c=1$ its state path is $W,X,B,Q,R,W$. For $c\ge2$ the
zero segment passes through $G$, with $c-2$ loops there, before $R$.
In both cases source and target counts are

$$
K=2c+14,\qquad A=4c+22.
$$

There are $2c+8$ source blocks. The target has six blocks at $c=1$
and $2c+3$ for $c\ge2$. These formulas prove the all-length claims;
finite rational replays only check their implementation. Any sequence
of the closed generators concatenates at $W$. The connectors also
permit concatenation with paths based at $U$.

For example, source $1120002$ closes at $W$ with target

$$
122\mid122\mid1111\mid113\mid12\mid3\mid6111.
$$

It has counts $(20,34)$ and eight target blocks against fourteen
source blocks. Its target is
$7683786035/1956154969$, a rational calibration, not an ordinary cycle.

## One full conductor and original primitive rank

Let the presented source counts be its primitive $K,A$, and let
$\Delta=2^A-3^K$. A positive $3x+1$ source gives $\Delta>0$.
For a closed state path, the target counts are the same, hence its
starting value satisfies

$$
Y=\frac{\rho(v)}{\Delta}>0.
$$

Let $q$ be the original source's reduced denominator. The original
cycle numerator and $\Delta$ are odd and nonzero modulo three, so
$q$ is prime to six. Each chart boundary and every intermediate target
belongs to $(1/q)\mathbb Z[1/6]$. Each rotated closed-word equation
also gives its denominator as a divisor of $\Delta$. Intersecting
these denominator restrictions makes every reduced target denominator
a divisor of $q$, including all prime powers. For $q=1$ the target
is ordinary. The rotated numerators are odd, so its values are odd,
and every prescribed positive exponent is the native dyadic valuation.
The same argument proves native exponents on the rational source.

An ordinary nontrivial paired source has $w>0$ at its boundaries:
two preceding exponent-two steps force $x\equiv1\pmod {18}$,
and $x=1$ would give the trivial cycle. At least one label is nonzero,
since an all-zero source satisfies $w'=(9/16)w$ and closes only at
$w=0$. Thus $A<2K$; a count-matched ordinary target cannot be a
presentation of the fixed point one.

For any positive exponent word with excess $E=A-K$,

$$
b(v)=E-\sum_i\max(v_i-2,0).
$$

The paired source has $b=E$. A target exponent at least three therefore
gives a strict block loss. If the target is primitive, its second rank
coordinate decreases. If it repeats its primitive word $r>1$ times,
its primitive excess is $E/r<E$. Either case gives strict original
primitive rank descent. This proof uses one primitive source lap;
it makes no inference from average block loss across several laps.

## Controls and scope

The affine constants use multiplier three and positive unit forcing.
The strict positivity step uses both $\rho(v)>0$ and $\Delta>0$.
Neither the rows nor the positive-source hypothesis are transferred
unchanged to $3x-1$, $5x+1$, or negative $3x+1$. The evidence
reconstructs the positive $3x-1$ cycles through 5 and 17, the positive
$5x+1$ cycles through 13 and 17, and negative $3x+1$ cycles through
$-1,-5,-17$ in their native maps.

The result gives complete returns for its stated languages. The
existence of a closed strict path for an arbitrary ordinary paired
source is a separate, still open selection statement.
