---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/anchored_square_lifts
title: Positive cubic anchors with paid first jets and contact
desc: A fixed initial gap of six permits cofinal positive cubic anchors with cutoff two; paying fewer linear contact equations repairs finite prices but leaves the selected asymptotic price open.
created: 2026-10-29T09:38:00Z
updated: 2026-10-29T10:06:45Z
---

# Positive cubic anchors with paid first jets and contact

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|L527 at the tending-depth horn]].
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|selected integral affine construction]]
requires a nonzero prescribed anchor, a sign certificate and an affordable
complete value at the same normal orders. The construction here supplies
the first two qualitatively when the **fixed original series** has initial
gap at least six. Its price is open. The assertions and finite evidence are
author-recorded, with no independent review or change to the target's standing.

Unlike the [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/tail_duals_and_window_lifts|zero-anchor square construction]],
the resulting form has a positive cubic constant anchor. Its source sign is
certified by a factorization; it need not pass the stronger coefficientwise
condition $H_C<tB$.

## An integral correction of the first jet

Put $\rho=2/3$, $c_0=F(0)\geq0$ and
$h=\operatorname{ord}_0(F-c_0)$. For a nonrational integer series, choose
the integral normal linear approximants of
[[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462, which supplies cofinal escape at the fixed source]]:

$$
 A_M(z,X)=Xq_M(z)-p_M(z),\quad
 \deg q_M\leq M-2,\quad p_M=[q_MF]_{<M},\quad
 A_M(z,F)=O(z^{2M-2}).
$$

Choose the pair primitive. Remove its common initial factor $z^v$, where
$v=\operatorname{ord}_0q_M$, and put $m=M-v$. The numerator has the
same initial zero factor by contact. After changing a common sign, write

$$
 A(z,X)=Xq(z)-p(z),\quad q(0)=a>0,\quad [z]q=b,\quad
 \deg p\leq m-1,\quad\deg q\leq m-2,\quad
 A(z,F)=O(z^{2m-2+v}).                              \tag{1}
$$

For a constant $q$ take $b=0$. If $b=0$ set $W=1$. Otherwise let
$g=\gcd(a,2b)>0$ and start with

$$
 w_0=a/g,\qquad w_1=-2b/g.
$$

When $w_0+w_1\rho>0$ use $W=w_0+w_1z$. Otherwise put

$$
 w_2=\left\lfloor\frac{-w_0-w_1\rho}{\rho^2}\right\rfloor+1,
 \qquad W=w_0+w_1z+w_2z^2.                         \tag{2}
$$

In every case $W(\rho)>0$, $W(0)>0$, $\deg W=L\leq2$, and

$$
 [z]\,(Wq^2)=2ab w_0+a^2w_1=0.
$$

Here $w_1=0$ for $W=1$. The multiplier is integral and primitive;
the division by $g$ occurs in both displayed integer coefficients and
does not discard any content of the constructed form.

Define

$$
 \mathcal Q(z,X)=(c_0-X)W(z)A(z,X)^2,\qquad
 n=2m+L,\quad t=w_0a^2>0.                         \tag{3}
$$

All five coefficient polynomials, including the zero fourth component,
have degree at most $n-2$. If $h\geq2$, the constant and first jets are

$$
 \mathcal Q(0,X)=t(c_0-X)^3,\qquad
 [z]\mathcal Q(z,X)=0.                            \tag{4}
$$

Indeed $p_0=c_0a$ and $p_1=c_0b$. Thus (4) is exactly the cubic affine
anchor with cutoff two, including its determined constant component.
The contact supplied by (1) is at least $4m-4+2v+h$. Consequently
the **same** normal order $N=2n-2$ is paid whenever

$$
 h+2v\geq2L+2.                                   \tag{5}
$$

The fixed condition $h\geq6$ suffices for every branch of (2). It cannot
simply be dropped: the literal coefficient prefix
$F=1+2z^2+4z^6+O(z^{26})$, with $m=4$, $q=1+2z$,
$p=1+2z+2z^2+4z^3$, gives $W=1-4z+4z^2$ and $n=10$.
The resulting contact is exactly $14$, below the required $18$.
This prefix comes from even-run lengths one and odd-run lengths $2,4,20$.

## Cofinal positive anchors and every evaluation factor

Fix one positive integer $C$. At every escaping input order,

$$
 \mathcal Q(\rho,-C)=(C+c_0)W(\rho)A(\rho,-C)^2>0. \tag{6}
$$

The resulting orders $n$ are unbounded. Otherwise $m$ would be bounded
along an infinite set of escaping input orders $M$, while the contact of
the normalized pairs in (1) tends to infinity. Cross products of any two
sufficiently late normalized pairs then have bounded degree and higher
vanishing order, hence are zero. They represent one rational function that
matches $F$ to arbitrarily high order, contradicting nonrationality.
This proves cofinality without intersecting separately supplied order sets.

Let $I=3^{m-1}A(\rho,-C)$ and $J_W=3^LW(\rho)\in\mathbb Z_{>0}$.
The complete evaluation identity is

$$
 3^{n-1}\mathcal Q(\rho,-C)=3J_W(C+c_0)I^2.        \tag{7}
$$

Before removing $z^v$, the corresponding linear integer is exactly
$2^v I$. Thus the removal of the initial zero factor is paid, and (7)
keeps the complete multiplier, source and ternary factors. If the series
comes from the one ordinary source, $F(\rho)=-C$ in $\mathbb Q_2$;
normal contact implies that (7) is a positive multiple of $2^{2n-2}$.
The full affine anchor index $\chi$ therefore divides the constructed
$t$. No assertion that $t=\chi$ is needed or made.

This is a qualitative theorem for fixed sources satisfying $h\geq6$.
For other original sources both $h\geq2$ and condition (5) must be checked. No change of
source or return from a suffix is being assigned zero cost.

## The price and a repair using the initial depth

Write $\|p\|_\rho=\sum|p_a|\rho^a$ and let
$\|\mathcal Q\|_{\rho,1}$ include **all five** components. Then

$$
 \|\mathcal Q\|_{\rho,1}
 \leq(1+c_0)\|W\|_\rho(\|p\|_\rho+\|q\|_\rho)^2. \tag{8}
$$

On the fixed divergent ordinary source,
[[theory/g1_tower/L10463_finite_real_source_mass/_index|L10463 bounds the real sum]]
$S=F_{\mathbb R}(\rho)$, so $\|p\|_\rho\leq S\|q\|_\rho$.
The extra first-jet multiplier in (8) is a real cost. At the retained unit
input orders $M=32,48,64$, construction (3) gives $n=65,97,129$ and
full weighted prices between $2^{23}$ and $2^{24}$, between $2^{70}$
and $2^{71}$, and between $2^{129}$ and $2^{130}$. At the latter two
orders the anchor $t$ alone already exceeds the bare
$2^{(2-\log_2 3)n}$ scale. These are witnessed prices, not minima.

To repair this loss, spend the initial depth on the underlying linear
contact before squaring. For $m$ large enough put

$$
 R_m=2m-1-\lfloor h/2\rfloor.
$$

Choose an integral $q$ with $\deg q\leq m-2$ and
$p=[qF]_{<m}$ such that

$$
 qF-p=O(z^{R_m}),\qquad q(0)\ne0.                 \tag{9}
$$

For cutoff two require $h\geq2$ and also impose $q_1=0$; cutoff one
imposes no first-jet constraint. Now use

$$
 \mathcal Q=(c_0-X)(Xq-p)^2,\qquad n=2m,\qquad t=q_0^2.
 \tag{10}
$$

Since $2R_m+h\geq4m-2$, (10) has full normal contact. It has the
prescribed cubic anchor and the chosen cutoff. Whenever
$A(\rho,-C)\ne0$, its original-source value is positive. Formula (7)
holds with $J_W=1$, and (8) has no jet multiplier. This retains more
linear choices while paying their complete integral constant projection.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/cubic/_index|standalone exact replay]]
gives the following finite upper prices. Each literal family keeps one
unchanged source across every row.

| Word | $n$ | Cutoff | Complete linear $q_0$ index | Selected $t$ | Approximate $\log_2\|\mathcal Q\|_{\rho,1}$ |
|---|---:|---:|---:|---:|---:|
| Unit, $h=6$ | 64 | 2 | 1 | 1 | 4.895 |
| Unit, $h=6$ | 96 | 2 | 1 | 158404 | 23.284 |
| Unit, $h=6$ | 128 | 2 | 1 | 321831559204 | 47.452 |
| Unit, $h=6$ | 128 | 1 | 1 | 138438756 | 33.085 |
| Primitive, $h=25$ | 128 | 2 | 21 | 441 | 14.796 |

The complete linear index $21=3\cdot7$ is paid in the last anchor as
$21^2$. It is not identified with the full degree-four index. At the
primitive input $m=24$, by contrast, (9) forces $q_0=0$ for either
cutoff: its row at degree $25$ is $12q_0=0$. Thus this particular square
subspace does not provide a nonzero anchor at every order.

The unit forms at $n=64,96,128$ with cutoff two are positive but have
$H_C\geq tB$. They are exact counterexamples to treating the sufficient
harmful-cost sign test as necessary. The factorization (6) supplies their
sign. Their full coefficient prices and all helpful terms are still payable.
The unit source has 327 bits, and the primitive source has 5152 bits;
the large fixed source constants prevent a finite contradiction.

## What the repair still needs

The next sufficient quantitative input is a sequence satisfying (9),
with the chosen cutoff, $q_0\ne0$ and $A(\rho,-C)\ne0$ at the same
unbounded orders, for which

$$
 \log_2\|\mathcal Q\|_{\rho,1}
 \leq(2-\log_2 3-\epsilon)n+o(n)                  \tag{11}
$$

for one $\epsilon>0$. Indeed positivity and integrality would give

$$
 2^{2n-2}\leq3^{n-1}\mathcal Q(\rho,-C)
 \leq3^{n-1}\max(1,C^3)\|\mathcal Q\|_{\rho,1},
$$

contradicting (11) for large $n$. This is a sufficient supplier for the
anchored route, not a strictly weaker keystone or a theorem covering the
missing fixed-source initial-gap cases. Its first finite tests survive;
neither the cofinal selected price nor its derivation from actual H1 is
proved. A bound for the weighted coefficient norm does not provide the
separate native unweighted interface.

For a specific control, start $y_0=-127$, take $c_0=1$, $c_1=\cdots=c_5=0$,
$c_6=2$, and then choose $c_l\in\{1,2\}$ to match the parity of $y_l$,
with $y_{l+1}=3(y_l-c_l)/2$. This has $h=6$, bounded real mass and
$F(\rho)=-127$ in $\mathbb Q_2$. It is nonrational by the finite-state
recurrence argument for bounded rational series: eventual periodicity would
make its positive real and negative dyadic rational values agree. Its later
digits do not meet the literal cumulative power-of-two condition. At $n=128$
the selected relaxed square prices have logarithms about $64.665$ and
$97.341$ for cutoffs one and two, both above the bare normal scale.
More decisively, the fixed-source integer floor excludes (11) on this
control. Initial gap and finite real mass alone therefore cannot supply
the price. The literal ongoing H1 arithmetic is still required.

The native seed-seven control keeps $\Delta(s)=9(s-7)/4096$ and exit
source $C=27$. For the negative-three cycle control, $c_0=1$ and
$C=-9$, the factor $C+c_0$ in (6) is negative, and the normal linear
forms are eventually captured by its rational series. Native repeated
cycles also have rational series and do not meet the nonrational premise.
Multiplier five changes the closing rate to $2-\log_2 5<0$. None of
these controls is excluded by the construction.
