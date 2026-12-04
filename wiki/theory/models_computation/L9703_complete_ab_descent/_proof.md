---
name: theory/models_computation/L9703_complete_ab_descent/_proof
title: "Proof of L9703"
desc: "Separate A and B recurring states close every run and remove the resonant cut obstruction."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:14:00Z
---

# Proof of L9703

***

For a positive exponent word $t$, let
$F_t(x)=(3^{|t|}x+N_t)/2^{E(t)}$; words are in application order.
Thus $F_{uv}=F_v\circ F_u$. Set $A=(1,2)$ and $B=(1,2,4)$.

## Ordinary cuts and endpoints

Every source macro cut begins with 12, which forces $x\equiv11\pmod{16}$.
Its incoming exponent is 2 or 4, so $x\equiv1\pmod3$. Hence

$$
x=48w-5,\qquad w\in\mathbb Z_{>0}.
$$

The macro maps on $w$ are $w\mapsto9w/8$ and
$w\mapsto(27w+11)/128$. In particular an A input has $8\mid w$;
a B input has $w\equiv47\pmod{128}$. These are actual native source
conditions, not assumptions on a rational word's fixed point.

We use the following endpoint fact. If a positive exponent word maps a
positive odd integer to a positive odd integer, every intermediate label
is an integer: its denominator divides a power of two by forward
calculation and a power of three by backward calculation. Forward
calculation makes it positive. Each nonfinal label is odd because its
next numerator is even; the final label is odd by assumption. Therefore
every stated exponent is exact. For a closed positive word, one integral
cut suffices, since the same cyclic equations force its oddness as well.

## Two recurring states and transient entry and exit

Put

$$
H(x)=\frac{71x-5}{72},\qquad G(x)=\frac{71x-2}{27}.
$$

Direct affine composition gives all four identities

$$
F_{12}H=HF_A,\qquad F_{22}H=GF_B,\qquad
F_{232}G=GF_B,\qquad F_{222}G=HF_A.
$$

Pure A has fixed point $-5$ and pure B has fixed point $23/101$.
Thus an ordinary positive cycle contains both letters. At a maximal
B-run input the preceding A makes $9\mid w$. Together with the B
input congruence this implies $w\geq1071$. At this cut
$H(x)=(142/3)w-5$ is a positive odd integer. At the output of the first
A following that run, $9\mid w$ again, and $w\geq9$ suffices for
the same conclusion. The next macro starts with 12 at both cuts.

For every $q,r\geq1$, the identities therefore give the row

$$
B^qA^r\longmapsto22(232)^{q-1}222(12)^{r-1}.
$$

It has exactly $(3q+2r,7q+3r)$ as its type. The excursion through G
has positive odd integer endpoints at H, so the endpoint fact supplies
all ordinary native intermediate phases. The remaining A steps join
such endpoints. Gluing the rows around the source gives a closed
positive ordinary target. No separate integrality assumption on an
arbitrary internal G cut is needed.

Every label of a nonterminal positive ordinary cycle exceeds one.
Multiplying $2^{a_j}=3+1/x_j$ gives $2^E<4^n$, hence $E<2n$.
The target has the same type, so it cannot be a repetition of the
terminal cycle, whose type satisfies $E=2n$.

## Exact maximum, including every production

On either source macro the complete maximum at input x is
$(9x+5)/2$. For B, its third production is $(27x+23)/8$,
which is smaller when $x\geq1$; the other comparisons are immediate.
Let X be the greatest source macro cut. Then

$$
M=\frac{9X+5}{2}.
$$

A increases every positive cut, and B decreases every cut at least one.
Consequently X starts a B-run and follows an A-run. That A-run has
length at least two: otherwise $X=F_A(F_B(z))$ for some $z\leq X$,
where

$$
F_A(F_B(z))=\frac{243z+847}{1024},\qquad
\frac{243X+847}{1024}<X\quad(X\geq43).
$$

Across a B-run the source cuts decrease, and so do the target loop
inputs $G(x_j)$. Every production of a fixed word is increasing in its
input. Thus all loop and exit productions are bounded by the entry
followed by the first loop or by an immediate exit. These are the finite
words 22232 and 22222 from H(x). Exact affine expansion gives

$$
\text{every such production}\ \leq\frac{71x+19}{24}
\qquad(x\geq43).
$$

This coefficient certificate is stronger than a finite evaluation: for
each production $ax+b$, its slope is at most $71/24$ and the difference
from the displayed bound is nonnegative at $x=43$. Hence it holds on
the whole half-line. The local evidence reconstructs every coefficient.

The two productions of a neutral A from H(x) are

$$
\frac{71x+19}{24},\qquad\frac{71x+35}{16}.
$$

Since $F_A(x)\leq X$, we have $x\leq(8X-5)/9$, and both productions
are at most $(71X-5)/18$. This dominates $(71X+19)/24$ for
$X>77/71$. The final A before X is neutral because the A-run has
length at least two; its second production attains the bound. Therefore

$$
M'=\frac{71X-5}{18}=\frac{71M-200}{81}<M.
$$

The construction covers every run order and every conductor resonance
in the specified ordinary alphabet. H recurs on A and G on B; the
entry 22 and exit 222 are transient. There is no assertion that one map
recurs on both letters. The proof uses only the displayed elementary
identities and ordinary endpoints.

The signed A cut $-5$ is fixed by H and gives no positive strict-height
conclusion. The identities do not survive replacing coefficient three
by five. Rational closure alone does not supply the integer cut conditions
used above; no rational diagnostic is called an ordinary countercycle.
