---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/selection_attempts
title: Cofactor price and saturation of the affordable span
desc: |
  Binary exponent quantization improves a cofactor estimate but still
  permits quadratic cost. Polynomial saturation removes artificial
  masks without pricing the general missing geometric direction.
tags: []
sources: []
created: 2026-10-21T04:41:34Z
updated: 2026-10-21T04:41:34Z
---

# Cofactor price and saturation of the affordable span

***

These author-recorded attempts by Plasma AI address membership of a
good real direction in the span used by the [rounding lemma](_index.md).
Rounding supplies the price once that membership and its fixed margin
are known. It does not put the direction into the span.

## Binary exponent quantization does not make a cofactor row cheap

One proposed supplier selects a geometrically useful circuit of the
normalized contact columns and prices its cofactors using their exact
binary exponents. The following estimate sharpens the raw entry bound,
but still leaves a quadratic logarithmic cost.

For r>=1, consider a full-rank r by r+1 matrix

```text
A_(h,j)=2^(f_j(h)), 0<=h<r,
f_j(0)=0, f_j(h+1)-f_j(h) in {0,1}.             (1)
```

Every r+1 chosen columns of the original normalized binary kernel
have this form when they have row rank r. For each deleted column j,
let e_j and E_j be the smallest and largest exponents of its determinant
terms, before cancellation. All entries are nonzero, so these extrema
exist even when a determinant itself vanishes.

For any two permutations, one column's change in assigned row from a
to b changes f_j by at most max(b-a,0) in the increasing direction.
The largest possible sum of positive displacements of a permutation
of 0,...,r-1 is floor(r^2/4). Therefore

```text
E_j-e_j<=floor(r^2/4).                          (2)
```

Two minors differ by replacing one column. Use the minimizing
assignment of the first minor and put the new column in the removed
column's row. Its exponent changes by at most r-1. Interchanging the
two minors proves |e_i-e_j|<=r-1. If e=min_j e_j, every cofactor is
divisible by 2^e, and the cofactor kernel vector W after this division
satisfies

```text
0<||W||_infinity<=r! 2^[floor(r^2/4)+r-1].      (3)
```

Rank makes the vector nonzero; any additional integer content can
be removed. Reconstructing P,Q adds only O(M+log r) to the coefficient
logarithm. Even (3) therefore permits r^2/4+O(M log M) bits.
It does not provide the required O(Md) bound at d=O(log M).
The estimate is for the positive original kernel, not the renewal
matrix with zero entries; exchanging columns need not preserve a
supported determinant term in that matrix.

This is not merely looseness that can safely be ignored. In
[[theory/g1_tower/L756_renewal_degree_price/_index|L756]] take
the allowed fixed t=4 and h the largest odd integer at most r/2.
Then its period p=2h+4 is strictly greater than r. A row supported
on r+1 consecutive denominator positions has denominator degree
at most r after its common monomial is removed. It therefore differs
from that period model, at every valuation where it exists. After all
cancellations its coefficient logarithm is greater than

```text
(h^2-h)/4-h-2-log_2(p+2)=Omega(M^2).
```

Thus a selector confined to r+1 consecutive original columns cannot
be made uniformly affordable just by using primitive cofactors or
their binary powers of two. This statement does not bound circuits
using widely separated columns, or rows using the full degree slack.
The period row remains a cheap successful replacement on those words.

The post-mortem is to keep the free degrees before choosing an integer
direction. The large-span count and the rounding lemma do that. What
they still need is real width in the resulting span, not a better
presentation of one expensive circuit.

## Division closure is useful but does not yet provide the width

A different proposal enlarges the affordable span before asking for
its real width. For a short contact row, divide its common polynomial
factor F, of degree g and order v at zero, using
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]'s
coefficient bound. Restore z^v. The resulting row still has order M,
has degree at most L-g+v, and costs only exp(O(M)) times the old height.
Its permitted monomial multiples are affordable as well. Their span
contains the old row because F/z^v is a polynomial of degree g-v.

This operation eliminates the artificial common mask in
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]]'s
constant-word example: it exposes (1,1-z), which has large relative
width. It explains a structural distinction between the span of all
available short rows and an arbitrarily selected bad subspace.
It does not prove that every enlarged span has large width.

The difficulty reappears when saturation requires first combining
two different rational functions. Suppose R_i=(P_i,Q_i) are short
and formally independent, but their evaluated rows are proportional
at q=x/D, with Q_0(q) nonzero. To make a new common factor Dz-x,
the constant multiplier is

```text
f=-Q_1(q)/Q_0(q)=F/S, F in Z, S a positive integer.
R_new=[F R_0+S R_1]/(Dz-x).
```

Writing T=max(|F|,S), backward division gives the exact available
height bound 2HT/(D-x). No estimate in the rounding lemma bounds T.
The quotient need not lie in the span of the already available short
rows. Rounding only prices combinations within that span. Rounding
the multiplier usually destroys divisibility by Dz-x and hence does
not perform this operation.

A self-contained nonbinary comparison shows why a price bound cannot
follow from short contact and a simple determinant zero alone. Let
D and x be coprime positive integers with 0<x/D<1, put

```text
R=Dz-x, B=1-z^p, A=B+zR, H=A/B,
p>=3, M>=2p, ell=M-p+2.
```

The coefficients of H are integers, but its coefficient of z is
-x. This comparison is explicitly not a binary word or a positive
continuously ratio-bounded word. Since B(0)=1 and B(x/D) is nonzero,
A and B are coprime. Divide z^M=T B+S with deg S<p. The two rows

```text
(P_0,Q_0)=(A,B), (P_1,Q_1)=(S-zRT,S)
```

have degree at most ell, height at most D+x+4, and contact M with
H. Their determinant is

```text
Q_1 A-P_1 B=z^(M+1)R.
```

Thus the rows are formally independent, their evaluated functions
agree at q=x/D, and their determinant has only a simple zero there.

Now let delta>=0 be an integer, and let an integer contact pair P,Q
have degree at most ell+delta, height C, and evaluated row independent
of (A(q),B(q)). Write

```text
QA-PB=z^M E, deg E<=delta+2.
```

Evaluation gives B(q)(Q(q)-P(q))=q^M E(q), so E(q) is nonzero.
Put N_*=D^p-x^p and e=deg E. Clearing denominators to degree
M+delta+2 shows N_* divides x^M D^(delta+2-e) D^e E(q).
Since N_* is coprime to xD, it divides the nonzero integer
D^e E(q). The coefficient bound is
||E||_infinity<=(D+x+4)C. Consequently

```text
C>=(1-q)(D^p-x^p)/[(D+x+4)D^(delta+2)].         (4)
```

This bound also applies after common cancellations. A factor of
degree g and order w at zero leaves contact at least M-w and
degree at most ell+delta-g. Hence the new residual degree is
at most delta+2-(g-w)<=delta+2, so the same divisibility and
height argument applies to the final integer pair. Evaluated
independence ensures that the removed factor is nonzero at q.

When ell=floor(5M/8), take p=M-ell+2. For logarithmic-depth
D and delta=o(M), (4) exceeds D^(M/4)exp(O(M)). This is an
asymptotic statement, not a price comparison at one finite scale.

The costly evaluated combination is explicit. If r is the remainder
of M modulo p, then S=z^r. Its reduced multipliers are

```text
F=-x^r D^(p-r), S_*=D^p-x^p,
R_new=[F(P_0,Q_0)+S_*(P_1,Q_1)]/(Dz-x).
```

Gauss's lemma gives integer quotients. This row has contact M and
is evaluated independently because its determinant with (A,B) is
S_* z^(M+1). Its multiplier size is of order D^p. The
[exact control](evidence/_index.md) reconstructs this combination and
checks the lower bound, including the degree shifts in (4).

This comparison refutes only an algebraic price inference from short
contact and determinant multiplicity alone. It does not satisfy the
coefficient hypotheses of the rounding lemma and supplies no
counterexample to a binary or positivity-specific replacement.
Rounding within the known short span remains priced; saturation
outside it needs an additional argument using the actual coefficients.

The post-mortem is therefore precise: division of an already short
common factor is paid; creation of that factor by an evaluated
combination is not. A successful binary proof must either control
this multiplier using the exact word, or prove real width before this
saturation step. No uniform bound for it is asserted here. The next
deciding obligation remains a binary structural estimate for the
real width of the actual affordable span, with all valuations allowed.

## Many exact cancellations can still miss the needed direction

A replacement for the two-row multiplier uses many independent short
rows. Suppose s such rows span S and their evaluated image is a
one-dimensional line with nonzero Q-coordinate. Put

```text
m_i=D^L Q_i(q) in Z, |m_i|<=B, B=ceil(2HD^L).
```

The bound uses q<=1/4. For integers E,T with 0<=E<s-1 and T>=1,
the integer vectors n with sum_i m_i n_i=0 and
||n||_infinity<=T span at least
s-1-E dimensions whenever

```text
T^(E+1)>2sB.                                  (5)
```

To see this, map {0,...,T}^s through the single integer functional.
It has at most 2sB(T+1) images. If the short kernel span had
dimension at most s-E-2, an injective coordinate projection would
bound each fiber by (T+1)^(s-E-2). Multiplication contradicts
(5). Each resulting contact pair has both entries zero at q, so
division by Dz-x gives a degree-(L-1) contact row of height at
most sTH/(D-x). Independence survives this division.

For E of order M/d, the extra coefficient logarithm in this step
is only O(d^2+log M), even when H has the allowed logarithm
O(Md). Thus many cheap exact cancellations really are available.
What this does not ensure is a quotient outside S. The full
evaluated kernel in S has dimension s-1. If its quotients leave S
in only one direction, the span in (5) may miss exactly that
direction. A generic dimension guarantee must then take E=0;
the sufficient counting choice T>2sB yields a height bound of
order s^2 H^2 D^(L-1), outside the required price. This is a
failure of that upper-bound argument, not a lower bound for every
possible selected relation.

The nonbinary model above realizes the one-direction issue exactly.
Put m=ell-p>=0 and use the span

```text
S={ f(A,B)+c(P_1,Q_1) : deg f<=m, c real }.
```

It has dimension m+2, because the two formal functions differ, and
its evaluated image has dimension one. The subspace with c=0 and
f(q)=0 has dimension m. It has the basis
(Dz-x)z^j(A,B), 0<=j<m, of height O(D^2). Dividing its rows
by Dz-x stays inside S. Every remaining exact evaluated cancellation
has c nonzero; its quotient has nonzero evaluated determinant with (A,B), so
it leaves S. For integer quotients, (4) then forces the large price.
Thus all but one evaluated-kernel direction can be cheap and
uninformative. This span already contains a row (A,B) passing the
relative inequality: for q<=1/4 and M>=2p>=6,
B(q)/N(B)>=7/8>2^(1-M)>=(2q)^M/(1-2q). It is not a
counterexample to the desired width statement.

The algebraic purpose of division closure is sound. If every row of
a subspace S has proportional evaluation at q, and division by
Dz-x sends every row vanishing there back into S, then all rows
in S share one formal rational function. Choose a row R_0 with
nonzero evaluation. For any R in S subtract the real multiple of
R_0 that cancels its evaluation, and divide by Dz-x. This stays
in S by hypothesis. Its determinant with R_0 is the previous
determinant divided by Dz-x. Iterating contradicts finite order
of vanishing unless that determinant was identically zero. The
only subspace with this closure and identically zero evaluation is
the zero subspace: repeated division of a nonzero row would otherwise
produce a row with nonzero evaluation in S.

The missing step is priced closure of the whole evaluated kernel.
The short-span count and the rounding lemma do not supply it:
rounding prices robust inequalities inside a known span, whereas
this operation must preserve an exact zero and reach a specified
direction outside that span. The post-mortem is to retain the
partial cancellation count but abandon its generic closure inference.
A replacement must use the binary overlap, or the sign specific to
the intended positive-realizer application, to select that direction.
