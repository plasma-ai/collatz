---
name: theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction/_proof
title: Proof of L9165
desc: Exact reconstruction of one finite source guard gives a permanent count failure after an analytically certified height deadline.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Proof of L9165

Take the 61 symbols in the
[[theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction/_index|statement]].
Set $M=128^{61}$, start with residue $u=0$, and read the symbols in
reverse, replacing $u$ by $(128u-c_s)243^{-1}\pmod M$, with
$c_0=172,c_1=136$. The least representative at least two is $r$.
This constructs the unique source cylinder. The retained evidence then
checks every actual native source letter and every intermediate source
value against the original floor $r$, and computes the one output
$R=(13r-136)/128$ as an ordinary integer with $2\le R<r$.
No output branches are supplied independently.

At anchor $a=378$, exact iteration gives
$$
V=Y(a)=
10748386579879296764030501839946680581947965558756061959183904604048439011722300133071754112492838027706506681460543495234103433232384.
$$
Let $F(k)=5k-O_Y(a,a+7k)$. The relevant exact obligations are:

| $b,c$ | $C=50+\lceil21(b+c)/2\rceil$ | First lower-count failure $D$ | $F(D/7)$ | Height certificate |
| --- | --- | --- | --- | --- |
| $2,2$ | $92$ | $14$ | $-4$ | $V^3>2^{92+5\cdot13}$ |
| $8,8$ | $218$ | $42$ | $-9$ | $V^3>2^{218+5\cdot41}$ |
| $8,43$ | $586$ | $42$ | $-9$ | $V^3>2^{586+5\cdot41}$ |

Each row excludes **all** positive lengths. Indeed $S(y)\ge y/2$
for ordinary $y\ge2$, so $Y(a+N)\ge V/2^N$. For $N<D$ the listed
inequality gives
$$
Y(a+N)^3\ge\frac{V^3}{2^{3N}}>2^{2N+C},
$$
which fails the endpoint height payment. For $N\ge D$ the failed
count prefix remains among the prefixes tested by L9154. This argument
continues to hold beyond the source guard; it does not assume that the
ordinary source stays binary afterward.

The same literal computation gives $K_{54}=20$, $K_{60}=11$, all tested
block $K_i\ge0$, and
$$
B_{54}=9040159962668812,\qquad
\frac{c_{54}-128B_{54}}{13}=-\frac{1157140475221607800}{13}.
$$
The output depth is 19 and the rational shadow's first illegal binary
letter is at position 26, inside the remaining source guard. Nonnegative
absolute count therefore supplies no common lower count allowance at
this restart: the relevant quantity is its increment, here $-9$.

## Exact local repair price

The first 19 output letters after the anchor are all ones, and the
endpoint at $N=19$ is odd. Its product is
$3^{19}/2^{19}=1162261467/524288$. Exact integer comparison gives
$$
1322=\left\lceil\log_2(Y(a+19)^3)\right\rceil-38.
$$
This is the minimum integer $C$ for its height payment. With $b=8$,
$c=113$ gives $C=1321$ and fails, whereas $c=114$ gives $C=1331$.
The latter endpoint satisfies every count prefix, the odd-endpoint
condition, height and gain. Every smaller nonnegative $c$ has still
smaller $C$, so $114$ is minimal for this endpoint and fixed $b$.

The required witness is just the finite source code, retained as
`assets/restart_code.txt` beside the evidence. Its discovery used a
finite carry search; replay of that search is unnecessary because the
checker reconstructs the original and all the displayed inequalities
directly. The local repair is not a uniform bound for future anchors.
No infinite ordinary binary source or divergent finite prefix is claimed.
