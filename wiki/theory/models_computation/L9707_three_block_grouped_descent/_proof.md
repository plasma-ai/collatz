---
name: theory/models_computation/L9707_three_block_grouped_descent/_proof
title: "L9707 proof"
desc: "Uniform, one-switch and paired-group maps preserve type, decrease every production and recover ordinary closure under explicit gates."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# L9707 proof

***

## Source cuts and ordinary recovery

Here $A=12$ and $B=123$; neither denotes the block $124$.
Their affine maps are

$$
F_A(x)=(9x+5)/8,\qquad F_B(x)=(27x+23)/64.
$$

The fixed points are $-5$ and $c=23/37$. Every ordinary macro
cut begins with the exact prefix 12, so $x\equiv11\pmod{16}$.
Requiring its successor cut also to have that prefix gives

$$
A:\ x\equiv123\pmod{128},\qquad
B:\ x\equiv139\pmod{1024}.
$$

In particular every cut is at least 11. Every A increases such a cut
and every B decreases it. The greatest macro cut $X$ follows A and
begins B. The largest unhalved production in either source macro is
$(9x+5)/2$, so $M=(9X+5)/2$.

For any positive exponent word, odd integer endpoints force every intermediate
label to be integral: forward iteration gives a denominator dividing a
power of two, while backward iteration gives a denominator dividing a
power of three. Every input before a positive exponent is odd, since its
production equals an even number; the next odd endpoint then makes the
exponent exactly its valuation. In a closed positive word one integer
cut therefore makes all phases ordinary. This also works for rational
labels of a fixed odd denominator after scaling the additive constant.

For a closed target of type $(n,E)$, its cut equals $N/D$, with
$D=2^E-3^n$ coprime to six. If an affine cut has coefficient denominator
dividing $d$, its value at an ordinary source cut has denominator dividing
$\gcd(d,D)$. This proves the sufficient gates below. One integral cut
is the exact criterion, even when the sufficient coprimality test fails.
For a nonterminal ordinary source all labels exceed one, and the product
formula gives $3^n<2^E<4^n$. Preservation of $E<2n$ excludes a
terminal target. All target words below have positive exponents and start
at a positive cut, so all their phases are positive.

## The uniform map

Put $H=(37x+3)/26$. Direct composition gives

$$
F_{21}H=HF_A,\qquad F_{222}H=HF_B.
$$

At $x\geq11$, the largest target production in both rows is
$3H(x)+1$. Thus

$$
M'=3H(X)+1=(111X+35)/26=(37M-40)/39<M.
$$

The denominator test gives $\gcd(D,13)=1$ as a sufficient criterion.
For an odd source cut, the exact remaining gate is
$x\equiv-5\pmod{13}$. In $u=x+5$ coordinates the source maps are
$u\mapsto9u/8$ and $u\mapsto27u/64+13/4$.
Modulo 13 their multipliers are 6 and $-1$. If the source has $r$ A's
and $q$ B's, then $13\mid D$ exactly when $r+6q\equiv0\pmod{12}$.
The identities alone do not force the gate on such a source.

## Moving one 12 to 21

Let $h\geq2$ divide every maximal A-run, $0\leq i<h$, and set

$$
\Delta=9^h-8^h,\quad S=9^{h-1-i}8^i,\quad
\lambda=\frac{37(3\Delta+S)}{104\Delta},\quad
H(x)=\lambda(x-c)+1
=\frac{37(3\Delta+S)x+35\Delta-23S}{104\Delta}.
$$

The numerator of the target group $A^i21A^{h-i-1}$ is
$5\Delta+2S$: the adjacent switch adds $2S$ to the numerator of
$A^h$. Its fixed point is $-5-2S/\Delta=H(-5)$.
Also $H(c)=1$, the fixed point of 222. Equal slopes now prove both
affine identities. Counts are unchanged in each row.

All these target group cuts increase on the positive domain. If $i<h-1$,
the final A production is $4H$ of the ending source cut and dominates
every earlier production, including the two productions of 21.
Every B target production is at most $3H(X)+1<4H(X)$.
The group ending at $X$ attains the bound, giving exactly

$$
M'=4H(X)=\frac{8\lambda}{9}M+4-\frac{1568\lambda}{333}.
$$

Since $\lambda>111/104$, this is strictly below $M$ whenever
$\lambda\leq9/8$, including equality in the leading coefficient.

If $i=h-1$, the cut before the final 21 is
$z=(8H(X)-7)/9$. The preceding A production $4z$ dominates the
two productions of 21 and also $3H(X)+1$, since $H(X)>37/5$.
Consequently

$$
M'=\frac{32H(X)-28}{9}
=\frac{64\lambda}{81}M+\frac49-\frac{12544\lambda}{2997}<M
$$

when $\lambda\leq81/64$. This last-position inequality holds for
every $h\geq2$: $S/\Delta=1/[8((9/8)^h-1)]$ decreases, and
at $h=2$ the value of $\lambda$ is $2183/1768<81/64$.

The sufficient integral-recovery condition is
$\gcd(D,13\Delta)=1$. If $13\nmid\Delta$, the factor 13 cancels
from both coefficients exactly when $3\Delta+S\equiv0\pmod{13}$.
Powers modulo 13 show this for

$$
h\equiv3\pmod{12},\ i=h-1;\qquad
h\equiv10\pmod{12},\ i=h-2.
$$

In the second family $\lambda<9/8$ at $h=10$ and decreases thereafter.
The denominator then divides $8\Delta$, so $\gcd(D,\Delta)=1$
suffices even if $13\mid D$. The first examples are

$$
H_{3,2}(x)=\frac{2035x+471}{1736},\quad\Delta_3=217;
\qquad
H_{10,8}(x)=\frac{21033426075x+6229508191}{19304340616},
\quad\Delta_{10}=2413042577.
$$

## Pairing two A groups

Let $r\geq2$, $p=9^r$, $q=8^r$, $a=p/q$ and define

$$
U_r=1A^{r-1}1,\quad V_r=22A^{r-1},\quad T_r=U_rV_r,
\qquad
\lambda=\frac{37(7p+9q)}{312(p+q)},\quad H(x)=\lambda(x-c)+1.
$$

In $u=x+5$ coordinates these target words act as

$$
U_r:u\mapsto2au-8a/3-2,\qquad
V_r:u\mapsto(a/2)u+7a/3,
$$

so $T_r:u\mapsto a^2u-(4/3)a(a-1)$. Its fixed point is
$-5+4a/[3(a+1)]=H(-5)$, and $H(c)=1$ again proves the B row.
Thus $A^{2r}\mapsto T_r$ and $B\mapsto222$ preserve both counts
and close at the same state.

For a group ending at cut $X$, let $z$ be its target cut between
$U_r,V_r$. The first production $3z+1$ of $V_r$ dominates all
$U_r$ productions and both productions of 22. The remaining A
productions are bounded by their last one, $4H(X)$. Both bounds
are attained in that group, and all B productions are smaller. Solving
the $V_r$ formula gives

$$
3z+1=(6/a)(H(X)+5)-28,\qquad
M'=\max\{(6/a)(H(X)+5)-28,\ 4H(X)\}.
$$

To see the dominance uniformly in r, let v be the cut before the
last exponent 1 in $U_r$. Its preceding A productions increase to
$4v$, and that last exponent produces $2z$, where $z=(3v+1)/2$.
The first $V_r$ production is $(9v+5)/2>4v$ and also exceeds
$2z$. Its second production is $(9z+7)/4<3z+1$ for $z>1$.
The subsequent A cuts increase to the ending cut. All these cuts
exceed one because the starting $H(x)>1$ and the displayed prefixes
preserve that domain.

Here $a\geq81/64$,
$259/312<\lambda\leq14097/15080$, and
$\beta=1-23\lambda/37<151/312$.
It follows that $6\lambda/a<9/2$ and $4\lambda<9/2$.
The intercepts have the respective upper bounds

$$
\frac{6}{81/64}\left(\frac{151}{312}+5\right)-28
=-\frac{2108}{1053}<\frac52,\qquad
4\beta<\frac{151}{78}<\frac52.
$$

Both production bounds are therefore strictly below $(9X+5)/2$.
The coefficient denominator divides $312(p+q)$, yielding the gate
$\gcd(D,13(p+q))=1$. For $r\equiv3\pmod{12}$, cancellation of
13 and 3 leaves a denominator dividing $8(p+q)$. At $r=3$ this is

$$
T_3=112121221212,\qquad H(x)=\frac{9213x+4201}{9928},
\qquad p+q=1241=17\cdot73.
$$

## Scope and exact resonance tests

The positive-conductor words $A^6B$, $A^{60}B^{12}$ and
$A^{60}B^{10}$ have types $(15,24),(156,252),(150,240)$.
Their conductor gcds with $(13,217,\Delta_{10},1241)$ are respectively
$(13,1,1,1),(13,7,1,73),(13,217,11,1)$.
Each next displayed map can therefore avoid a denominator factor that
blocks an earlier sufficient test, with the required grouping available.
These are rational fixtures, not observed ordinary cycles.

The exact evidence verifies all production forms for 447 admissible
one-switch choices with $2\leq h\leq30$ and 29 paired choices with
$2\leq r\leq30$. The formulas and inequalities above prove the
unbounded parameter statements. Coefficient-five substitutions fail the
identities. The signed A fixed point is mapped to a signed target point;
the positive height argument is not applied to it. No universal source
parse or resonant ordinary quotient is inferred.
