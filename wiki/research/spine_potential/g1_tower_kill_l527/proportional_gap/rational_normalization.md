---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization
desc: Exact rational images and a degree-two source normal form leave one cofinal escaping-height
  bound open.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T16:15:43Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization

***

The target is the single growing tape $d_i=10+i$,
$g_i=\lceil3(11+i)/10\rceil$. Its integer exclusion remains open.
This route keeps the original bank and replaces inversion of a field-valued
leading coefficient by nineteen rationality equations. It has positive
finite margins with complete denominators and content, and an exact
source normal form. The remaining task is a cofinal ordinary norm estimate
for an image polynomial that cannot vanish at the hypothesized integer.
All results are author-recorded, tier 0 where filed; finite reductions
provide neither independent review nor an asymptotic theorem.

## End-to-end sketch

1. [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 forces one realizing original integer bank to equal the compatible dyadic bank]].
2. [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 expresses that bank as a two-source field projection and constructs a rational affine image]]. Its common denominator and lower value are exact; for at least two field coefficients the image has rank two.
3. [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 reduces the full source map to three field coefficients]]. Its explicit relations expose the zero-output directions that a homogeneous dimension argument may find.
4. [[theory/g1_tower/L3665_proportional_gap_input_height/_index|L3665 bounds the complete input height and gives a positive coefficient budget at multiplier three]]. **[GAP RATIONAL HEIGHT]** Bound cofinally one residue-escaping image, or two independent images, with lower value minus full primitive log-norm tending to infinity.
5. [[theory/g1_tower/L3662_residue_escape_height/_index|L3662 gives integer nonvanishing and the closing value-height inequality]]. This contradicts one fixed positive integer $M=\rho$ if step 4 is supplied.

Rank, denominator normalization, source reduction and a lower value have
complete arguments. Shortness of an escaping image remains unknown. The
route bypasses exact centered packet selection; it does not close that
separate question or the older mixed-minor norms.

## Construction and finite positive evidence

Use $t^{20}=2$, $r=t^{26}/a$, $z_0=t^{295}/a^{11}$,
$z_1=z_0a/2$ and the projection of L3663. For $h\ge1$, $N=2h$,
$\ell\ge0$, $m\ge N+\ell$, put

$$H(v)=\prod_{s=0}^1\prod_{k=m+1}^{m+h}(v-r^{-k}/z_s).$$

Write $U=\sum_{j=0}^{\ell}u_jv^j$, $u_j\in\mathbb Z[t]$.
The coefficient twist in L3663 produces $A_U(z)$ and the two truncated
source products $B_{s,U}(z)$. Impose $A_U(1)\in\mathbb Q$ before
projection. On the $20(\ell+1)$ power-basis input vectors, clear the
common denominator of the nineteen rationality coordinates and two
output coordinates. Integer HNF gives the exact rational image; LLL
reduces its two-coordinate norm. No compatible-bank digits enter this
construction. A separate evaluation checks its certified lower values.

For $a=3$, $\eta=1$, $\ell=1$, $m=5h+2$, the two primitive output
rows are as follows. Here $H$ in a table denotes the bit length of the
full coefficient 1-norm, so $K-H$ is a conservative certified margin.

| $h$ | lower value before content | first $(V_{\rm lower},H,V_{\rm lower}-H)$ | second |
|---|---:|---|---|
| 1 | 136 | $(135,130,5)$ | $(134,128,6)$ |
| 2 | 296 | $(291,248,43)$ | $(295,253,42)$ |
| 4 | 749 | $(748,585,163)$ | $(747,587,160)$ |

Every listed polynomial is constant nonzero modulo three. The first
rows have diagnostic dyadic values $135,292,748$, respectively.
Those larger values are not used for the lower certificates. With
$\ell=2$, $m=5h+4$, the two margins are $28,26$ at $h=2$ and $145,146$
at $h=4$. Extra coefficients are not automatically beneficial.

With $\ell=0$ and $m=5h$, the primitive norms at $h=1,2,4$ have
bit lengths $1024,2617,7536$, and certified margins
$-912,-2353,-6834$. This reproduces the losing field-inverse direction;
the comparison keeps the different $m$ values explicit.
At $h=2,\ell=1$, the offset $\eta=-1$ gives $43,42$, while
$a=5,\eta=1$ gives $-6,-6$. The multiplier-five chart is still
$2^dM\equiv\eta\pmod3$. These are finite tests, not conclusions about
all orbits of either control map.

## An explicit projector and its exact failure point

To force $A_U(1)=1$ without reducing an image lattice, choose
$e=0$ or $N$ and interpolate a degree-$N$ polynomial $F(X)$ with

$$F(r^{-i})=\begin{cases}r^{e(e+1)/2}/H_e,&i=e,\\0,&i\ne e.\end{cases}$$

Both endpoint coefficients of $H$ are monomials. Lagrange's formula
therefore inverts only monomials and explicit products of powers of $r$.
Set $u_j=F_jr^{j(j+1)/2}$. Substitution gives $A_U(1)=1$ exactly.
Both annihilation windows are checked before projection. Every
projection denominator and the complete final content are charged.
For rational field coefficients, the lower value uses their actual
dyadic orders in the termwise tail minimum.

| $h$ | endpoint $0$ margin at $m=5h$ | endpoint $N$ margin |
|---|---:|---:|
| 1 | -58 | -54 |
| 2 | -164 | -152 |
| 4 | -441 | -404 |
| 8 | -1517 | -1380 |

The cases $m=7h,10h$ and the two controls at $h=2,m=10$ are also
negative. The missing input for this explicit formula is a useful
complete denominator cancellation rate. It is unproved here, not
refuted cofinally by the finite table. The positive rational-image
family above survives this test.

## Exact source kernel and its consequence for counting

Let $E_-(v)=\prod_s(v-r^{-m}/z_s)$ and
$E_+(v)=\prod_s(v-r^{-(m+h+1)}/z_s)$. L3664 proves that

$$U_j(v)=v^j\bigl(E_-(v)-r^{N+j+3}vE_+(v)\bigr),\qquad j+3\le\ell,$$

has zero $A(1),B_0(1),B_1(1)$ and hence zero affine output.
The full source map has rank three over $\mathbb Q(t)$, and these
relations span its kernel. Every auxiliary has a unique degree-at-most-two
representative with the same three source values. The normal form
requires dyadic denominators; it is not a denominator-free reduction.
For fixed $\ell$ their log-size is only $O_\ell(h)$.

The exact tests cover $(h,\ell)=(1,6),(2,6),(4,6),(4,24),(8,24)$ and
both controls at $(2,6)$. They check every relation, all four
$A,B_0,B_1,C$ components, the nonzero source determinant and the normal
form of every monomial through degree $\ell$. At $\ell=24$, the first
primitive relation has coefficient norm bit length $268$ at $h=4$ and
$344$ at $h=8$. The $v^{24}$ remainders require dyadic denominator
orders $2523$ and $3240$.

For fixed $\ell$, $m=5h+2\ell$, L3665 gives

$$K_h=22.1h^2+O_\ell(h),\qquad
\log_2\max|\text{cleared input coordinate}|
\le13.5\log_2(a)h^2+O_{a,\ell}(h).$$

At $a=3$ the remaining budget
$\delta=22.1-13.5\log_2(3)>0.703$ is positive; at $a=5$ it is
negative. A sufficient supplier is an integral preimage with rational
$A$, coefficient log-norm at most $(\delta-\epsilon)h^2$, and a
primitive integer-escape certificate. Alternatively bound the actual
rational image directly, allowing cancellation of large preimage
coefficients. The finite positive examples use this second flexibility.

Nineteen rationality equations alone give a nonzero input vector by
box-pigeonhole with coefficient-height coefficient
$209\log_2(a)/(20\ell+1)$. At $a=3$, $\ell\ge24$ this fits the
budget numerically. **The implication to a useful output is false.**
The displayed $U_j$ are nonzero integral solutions after clearing,
have only $O_\ell(h)$-bit height, and have zero output. The apparent
saving may lie entirely in these null directions. This exact
counterexample does not refute a source-dependent escape theorem on
the three-coefficient normal forms.

## First test of reducing the preimage norm

An unweighted LLL reduction of the exact integer kernel of the nineteen
rationality equations gives the following finite test. This minimizes
field-coefficient size before computing output size, unlike image LLL.

| $(h,\ell)$ | kernel dimension | smallest coefficient norm bits | best certified output margin |
|---|---:|---:|---:|
| $(2,1)$ | 21 | 128 | -158 |
| $(4,1)$ | 21 | 354 | -386 |
| $(2,2)$ | 41 | 75 | -154 |
| $(4,2)$ | 41 | 197 | -291 |

All basis rows in these tests have nonzero images, and the images span
rank two. Their output norms are too large. Thus reducing preimage
size alone has not recovered the positive margins of image reduction.
No asymptotic barrier to every kernel reduction is asserted.

## Controls, integrality and next link

For the actual cyclic banks $(3,-1,2,1,1)$ and $(5,1,2,3,1)$,
$\Phi(z)=(1-q)/(1-qz)$, $q=2^{d+g}/a^d$, is the bank generating
function with $\Phi(1)=1$. Its annihilator kills the full tail, so
every rationally normalized projected form is a multiple of $x-1$.
The image has rank at most one and cannot escape the bank. Direct
field-coefficient tests also check
$\eta(1-2^{-g})=4(1-q^{-1})$. The positive starting integers are
$5$ and $1$ respectively.

The open supplier must use the actual growing source structure to bound
an escaping rational image. A concrete continuation is a weighted
reduction of the three field coefficients after the explicit source
relations, with ordinary output size and a residue character controlled
together. Its structural first tests are the normal-form identities and
the positive image margins above; neither refutes it. No missing paper
or change of frame is needed to attempt that bound.

The final implication uses only one fixed positive integer $M=\rho$:
$2^{v_2(Q(\rho))}\le|Q(M)|\le M\|Q\|_1$ after nonvanishing is
certified. The real theta evaluation, another rational or dyadic bank,
or a different finite realizer is not this premise. Arbitrary depth
increments, other proportional-gap words and the remaining L527
domains remain separate open obligations.


## Five-condition weighted continuation

[[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|Five descent equations suffice because the source occupies six power-basis classes]].
Keeping the same two root windows and degree-two input yields rank 55.
A weighted input/linear-output norm and a rational real-tail bound give a
positive quadratic budget without requiring the full nineteen-equation
rational normalization. Nonzero input still does not imply integer escape.
[[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|The exact bad-residue index and Gram criterion]]
make a cofinal ordinary basis bound sufficient; its finite first tests pass
at orders six and eight. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection|source connection and explicit local saturation]]
leave that basis bound open. The earlier rational-image route remains an
alternative; no equivalence of their sufficient height hypotheses is claimed.
