---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/ordered_prefixes
title: Complete source prefixes and persistent integer-root directions
desc: Source residues decode the entire finite word; exact numerator updates and a native counterexample delimit a local lattice-turn repair.
created: 2026-10-28T20:41:00Z
updated: 2026-10-28T20:41:00Z
---

# Complete source prefixes and persistent integer-root directions

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|Complete ancestry sketch]]

This is an exact reformulation and a tested repair of the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|arithmetic escape gap]].
It retains one unchanged source and all raw letters. It proves no
cumulative upper charge under H1.

## A source residue determines the full word

Use $y=x+1$. An odd-$x$ letter sends $y$ to $3y/2$; an even-$x$
letter sends $y$ to $(y+1)/2$. For a word of $v$ letters starting at
$y_0=3^{d_0}M$, exact unrolling gives

$$
2^vy_v=3^{d_0+O}M+U,\qquad
r=-U\,3^{-(d_0+O)}\pmod{2^v}.                       \tag{1}
$$

Every word of length $v$ has exactly one residue $r$ because its
coefficient of $M$ is odd. Conversely a residue of $M$ determines the
first letter by parity; each branch consumes one binary digit and has
odd slope after that division. Induction determines all $v$ letters.
Thus this is a bijection between words and residues. Requiring $M$ odd
selects those starting with the even-$x$ letter. Adding $2^v$ to a
residue gives a positive finite realizer, with no assertion of a common
infinite realizer. Exhaustive evidence checks 6,138 words of lengths
one through ten at $d_0=1,4,7$.

Consequently $(v,r,d_0)$ determines $O$ and the complete $U$ by replay.
Keeping $U$ explicitly is useful, but adds no independent information
to a known residue and precision. A generic lattice estimate can fail to
use the recoverable word structure; this is not information loss in the
residue itself.

## Exact updates at individual even visits

Before even letter $j$, let $O_j$ count preceding odds and put
$v_j=O_j+j$. Define

$$
Z_j=\sum_{h<j}\frac{2^{v_h}}{3^{d_0+O_h}},\qquad
U_j=3^{d_0+O_j}Z_j,\qquad
r_j=-U_j3^{-(d_0+O_j)}\pmod{2^{v_j}}.
$$

If $d=O_{j+1}-O_j$, then

$$
U_{j+1}=3^d(U_j+2^{v_j}),\qquad v_{j+1}-v_j=d+1.     \tag{2}
$$

Repeated values of $O$ inside an even block remain separate terms.
For a fixed actual source $M$, the quotient
$X_j=(3^{d_0+O_j}M+U_j)/2^{v_j}$ is the odd positive $y$ just before
that even letter. Therefore

$$
d=v_2(X_j+1)-1,\qquad
X_{j+1}=\frac{3^d(X_j+1)}{2^{d+1}},                  \tag{3}
$$

and the complete ternary contents are

$$
v_3(X_{j+1})=d+v_3(X_j+1),\qquad
v_3(U_{j+1})=d+v_3(U_j+2^{v_j}).                     \tag{4}
$$

The latter valuation is used when its argument is nonzero. No extra
factor in (4) is deleted. These formulas are the actual shortcut dynamics
at even visits, not a bound on its cumulative cost.

## Lattice stabilization and a local counterexample

The nested lattices

$$
L_j=\{(a,b)\in\mathbb Z^2:3^{d_0}\mid b,
                  \ a+br_j\equiv0\pmod{2^{v_j}}\}
$$

have determinant $3^{d_0}2^{v_j}$ and successive index
$2^{v_{j+1}-v_j}$. If the word has the fixed ordinary source $M$, each
contains $u=3^{d_0}(-M,1)$. For any transverse $w\in L_j$,
$\det(u,w)$ is a nonzero integer multiple of $\det L_j$, so

$$
\|w\|_2\geq\frac{2^{v_j}}{\sqrt{M^2+1}}.
$$

If $2^{v_j}>3^{d_0}(M^2+1)$, this is larger than $\|u\|_2$.
The unique shortest direction is then $(-M,1)$, up to sign, and
remains so at every later prefix of that source, regardless of future
depths. The sufficient missing theorem that full H1 forbids this eventual
integer direction is still win-sized; the lattice notation makes it no
weaker.

A deep local run alone need not turn the direction. Take $d_0=2$,
$M=199$, with original anchor $x=4M-1=795$. The actual word has

| Cut | $v$ | $O$ | $j$ | $U$ | $X$ |
| --- | --- | --- | --- | --- | --- |
| Before the run | 24 | 15 | 9 | 54134123 | 1535 |
| After the run | 33 | 23 | 10 | 465249295179 | 19683 |

Here $d=v_2(1536)-1=8$, $U'=3^8(U+2^{24})$, and
$X'=3^8(X+1)/2^9=3^9$. Both new ternary contents are nine, including
the extra factor three. Since $2^{24}>9(199^2+1)$, exact Gauss
reduction retains primitive direction $(-199,1)$ on both sides.
The next run has depth one. This refutes the local depth-eight turn
inference; it is neither an arbitrarily deep counterfamily nor a
counterexample to a cumulative H1 theorem.

For comparison, unit automatic support cuts at indices $4,8,12,16,24,32$
have precisions $33,81,144,225,432,705$ and shortest primitive denominator
greater than one in each finite test. Native cycle source one has
direction $(-1,1)$; negative three has $(1,1)$ with the changed source
form. An actually iterated five-map source seven gives $(-7,1)$ at
precisions $32,64,128,256$. No infinite five behavior is inferred.

## A complete time shear and its failed leading-unit selector

Another complete coordinate is $G(z)=\sum_j3^jz^{v_j}$. Term by term,
$3^j(2/3)^{O_j+j}=2^j(2/3)^{O_j}$, so its dyadic value is the same
$-3^{d_0}M$. No even letter is combined or removed. This coordinate
does not by itself price arbitrary H1 kernels.

Let $v_1$ be its first positive support index. Its coefficient is three;
all later nonzero coefficients are divisible by nine. If $v_1\leq m$,
the convolution row at $k=n+v_1$, with columns $0,\ldots,n$, has
whole gcd three and reduces modulo three to $(0,\ldots,0,1)$.
Thus every integral kernel vector has $3\mid q_n$. Dyadic column
weights are units modulo three and preserve the obstruction. The
proposed leading-unit selector in this coordinate is false.

Exact checks at binary precision 240 retain 17, 81 and 75 even letters
for the unit, even-half and shallow automatic families. The cleared-row
obstruction holds at $n=32,64,128$ for each. Iterated ternary carries or
different column weights would require a new paid evaluation estimate;
the shear supplies none here. The live remaining question is cumulative
arithmetic restriction on the decoded literal word, or the transverse
price in the original weighted kernels.

All finite inputs are reconstructed in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/_index|exact evidence]].
The identities and failed local repair are author-recorded. The full
H1 exclusion, the source charge and L527 remain open.
