---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits
title: Signed source repairs and the nonuniform cost gap
desc: Exact content gains survive in one signed witness; complete-cell elimination succeeds on linear bursts but tested nonuniform repairs lose degree or coefficient height.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# Signed source repairs and the nonuniform cost gap

This page records the tested limits of the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/_index|original-source argument]]. All finite statements have author standing.
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/_index|evidence]] regenerates the actual polynomials and exact rational
gains. No search below is asserted optimal or saturated.

## Volume, minima and the missing lift bound

An integer realizer $N\le b$ forces every literal source of cost
less than its certified dyadic divisor to vanish at $N$. This elementary
confinement statement holds for every word and all arithmetic controls.
It does not force a large independent cheap sublattice:
[[theory/g1_tower/L3504_volume_confinement_rank/_index|L3504]] supplies a rectangular counterexample of excess $128$ with
only one cheap direction and successive minima $1/1024,2,4$.

If a minima product estimate gives
$\nu_1\cdots\nu_{D+1}\le1/X$ and $\nu_{D+1}\ge1$,
then $\nu_1\cdots\nu_D\le1/X$ follows, but no individual
cheapness conclusion does. For a quotient body of literal radius
$r_0=2^K-\rho_0>0$, conversion of a scale $\nu$ back to a
lift cost pays $r_0\nu+\rho_0$, with a limiting epsilon for
an open body. A slicing comparison between a modular divisor and an
evaluation width additionally needs a covering-radius ratio bounded
strictly below one. Large volume and rank supply neither hypothesis.
The converse from absence of a small realizer to a cheap prescribed
source family is open, rather than an established equivalence or barrier.
The surviving rounding and slicing arguments, with every scale retained,
are stated and proved in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/finite_geometry|finite source geometry]].

## Exact defect transport and signed content

Increasing one run $d_s$ by one sends
$f$ to $f_{\rm def}=xf+(1-x)P_s$, with $P_s=f_{\le s}$.
An exact repair of $Af-B$ is

$$
A_{\rm def}=A,\qquad B_{\rm def}=xB+(1-x)AP_s.
$$

It raises order by one but pays degree
$\max(L+1,\deg A+S_s+1)$ and its full norm. Thus a single
defect does not destroy the operation algebraically. In the ramp
$d_j=j+2$, $g_j=1$, at $(r,m)=(20,12)$, the repaired gains at
defect offsets $-11,-6,0,6,11$ have integer logarithmic floors
$51,-52,-228,-461,-699$; all five sign guards survive. Here and in
the tables below, a floor $h$ means $2^h\le\mathcal G<2^{h+1}$,
an exact rational comparison, not rounded numerical evidence.

Positive products are another valid but limited operation. For each
Gaussian source with $\delta_i<1$, put
$\kappa_i=(1+\delta_i)/(1-\delta_i)$. Its positive evaluated
coefficients give
$|C_i(b)|\le U_i\le\kappa_i|C_i(b)|$.
Gauss's lemma makes the full content of a product of integer bank
polynomials equal the product of their contents; its source norm is at
least the absolute evaluated value. Hence
$\mathcal G_{\rm product}\le\prod_i\kappa_i\mathcal G_i$.
For small $\delta_i$ this cannot create unbounded gain per bank degree
from uniformly bounded single-window gains. The nine tested products do
not improve the best tested single row per degree. Signed sums escape
this particular argument.

For two evaluated pairs $v_i=g_i u_i$ at a common degree, with $u_i$
primitive, define

$$
c=\gcd(\alpha g_1,\beta g_2),\quad
\lambda=\alpha g_1/c,\quad\mu=\beta g_2/c,\quad
h=\gcd(\lambda u_1+\mu u_2).
$$

The full new content is $ch$, and $h\mid\det(u_1,u_2)$:
take determinants with each $u_i$ and use $\gcd(\lambda,\mu)=1$.
A zero determinant yields no new primitive direction. This proves where
extra content can come from, without providing small slopes or cheap lifts.

The concrete signed witness uses $d_j=j+2$, $g_j=1$, with $d_{20}$
increased by one. Take local sources from $(r,m,c)=(11,8,1)$ and
$(12,6,1)$. At common degree $113$ their contents are $25,45$.
The combination $3(A_1,B_1)-2(A_2,B_2)$ has

$$
L=113,\quad T=207,\quad g=9015=15\cdot601,
$$

and literal norm

$$
U_1=2439820727580085790061898731290440822600552670316976242.
$$

Its evaluated coefficients are positive. Here $\lambda=5$, $\mu=-6$,
$h=601=3^6-2^7$, and the source determinant factors exactly as

$$
A_1B_2-A_2B_1=2^{18}x^{188}(2x^6-1)\prod_{i=1}^6(1-x^i).
$$

The integral quotient $(A_1-xA_2,B_1-xB_2)/(x-1)$ has degree
$112$, order $207$, content $3005$ and norm

$$
808418093657643410750551066760850243300469946484279334.
$$

Both gains lie between $2^{39}$ and $2^{40}$ and the quotient improves
the constant combination. Their primitive evaluated directions agree up
to sign: this final improvement is a source-presentation improvement.
The best single row in the tested footprint has gain between $2^{38}$
and $2^{39}$. Twenty-seven ramp parameters and five prefix replacements
check the limited robustness of the content law; the fixed slope is not
uniformly beneficial. Prefix transport preserves appropriate odd-prime
divisibility under a common invertible triangular change, but still pays
every coefficient of the prefix correction.

Signed pairs across two ramps separated by $0,3,6,12,24$ shallow
blocks were tested with coprime slopes from
$\{1,2,3,4\}\times\{-1,-2,-3,-4\}$ and a dyadically aligned
slope. All $8640$ tested nonzero pairs give new guarded directions, but
their best gains are below one. The $396$ additional combinations across
specified complete H1 burst prefixes do too. A previously useful source
remains available; these new directions do not inherit its cheap lift.

## Nonuniform complete cells

Keep $D_s=4s$, $s\ge1$, and consider

$$
h_s=2s+\tau(s-1),\qquad
h_s=2s+\lfloor\sqrt s\rfloor,\qquad
h_s=3s-\lceil\sqrt s\rceil,
$$

where $\tau$ is the Thue-Morse bit. These are called TM filler,
square-root filler and near-critical filler. The first is not the strict
Thue-Morse calibration $K$. They are H1: a necessary condition for a
point of depth $u$ in cell $s$ to be pd is
$5u\ge12s+10-4h_s\to\infty$; filler positions are beaten by the
next deep anchor, and future maxima are attained as in L3506. The exact
boundary $h_s=3s$ lacks this tending clearance and is not used as H1.

Compression is still exact, but neither
$C_{n+1}/C_n=YQ^n$ nor affine $D_n$ follows from H1 in general.
For these three words the actual two-phase coefficient systems can be
solved over $\mathbb Z[x]$. The cofactor construction divides every
exact common polynomial factor and then pays the complete evaluated
content and literal norm. At $(r,m)=(4k,k)$ its gain floors are:

| $k$ | TM filler | square-root filler | near-critical filler |
| --- | --- | --- | --- |
| 1 | 26 | 31 | 31 |
| 2 | 21 | 32 | 53 |
| 3 | -47 | 51 | 12 |
| 4 | -212 | -165 | -131 |
| 5 | untested | -411 | -404 |

All fourteen rows have no positive integer root. What fails at the larger
displayed sizes is paid precision, not the root guard. For example the
near-critical $k=5$ row has degree $2181$, order $3059$ and complete
content $497$. Applying L3506's linear-cell degree formula to this actual
row would be false. Existence of a better source remains open.

## Repairs of the nonuniform loss

To avoid imposing two separate phase constraints, let
$H(x,z)=\sum C_n(x)(x^{D_n}-x)z^n$ and cancel coefficients of its
actual signed combination. Substitute
$H(x,1)=(1-2x)f(x)-(1-x)$ only after forming the full source.
Coupled linear sources at $(r,m)=(4,2),(8,4),(12,6)$ have floors:

| $(r,m)$ | TM filler | square-root filler | near-critical filler |
| --- | --- | --- | --- |
| $(4,2)$ | -9 | -6 | -8 |
| $(8,4)$ | -138 | -125 | -103 |
| $(12,6)$ | -467 | -428 | -406 |

The nonlinear repair uses
$\sum_{k=1}^2\sum_{j=0}^m a_{k,j}(x)z^jH(x,z)^k$ and
cancels $2(m+1)-1$ coefficients after $r$. Full substitution produces
a quadratic in the original bank. Exact discriminants and divisibility
check its positive integer roots. All six guards pass, but the gain
per bank degree has floors:

| $(r,m)$ | TM filler | square-root filler | near-critical filler |
| --- | --- | --- | --- |
| $(4,1)$ | -63 | -62 | -65 |
| $(8,2)$ | -304 | -301 | -316 |

The final near-critical row has degree $864$, order $749$ and content
one. These failures concern displayed sources, not every nonlinear
auxiliary in either the compressed description or the strict theta hierarchy.

Releasing one cell coefficient retains $2m$ equations with $2m+2$
unknown polynomials. The two adjacent cofactor rows, their polynomial
reductions and small signed combinations give sixteen candidates in each
of nine tests. Improvements come only from the alternative earlier window.
Retaining all maximal cofactor circuits gives twenty candidates at
$(8,2)$ and twenty-two at $(12,3)$ for each filler, $126$ in total.
The best paid rows remain those same window sources.

Degree reduction alone can be expensive: for the TM filler at $(12,3)$
the initial source has $(L,T)=(680,1035)$ and gain floor $-47$.
Two reduced rows have degree $594$, orders $916,910$ and gain floors
$-778,-786$. Their large integer coefficients consume the degree saving.
This is an explicit failure of degree-only reduction as a paid-gain repair.

Finally, integer reduction uses the literal coefficient weights
$b2^i3^{L-i}$ for $A$ and $2^i3^{L-i}$ for $B$. Inputs are first
aligned in dyadic order on the sources themselves. The integral reduction
matrix, every resulting source, its full content and actual roots are
checked exactly. At $(12,3)$ the TM filler has no good row for $b=1$
or $1024$ (best floors $-47,-56$). At $b=1024$, the square-root
filler has two good rows and best floor $43$; the near-critical filler
has one good row and best floor $4$. Those two finite bounds are covered.
Their best rows are already cofactor sources, and no cofinal estimate is
inferred from these finite successes.

The remaining input is a bound on the original coefficient cost of new,
root-separating directions through arbitrary H1 blocks. A wider jointly
weighted source space remains possible; these finite circuit and integer
reductions prove no saturation or optimality. The first test for a larger
space is the TM-filler $(12,3)$ instance, which passes root guards but
still lacks a good paid row in the tested spaces.

## Separate strict-theta and pd-skeleton limits

In the strict calibration, $4S_j=3j^2+5j+2\eta_j$ makes the
actual ramified series $K(w^2)$ invariant under $w\mapsto-w$.
This is true for an arbitrary dyadic value, not just a rational one.
Writing $A=A_e+wA_o$, $B=B_e+wB_o$, the norm is

$$
(A_et-B_e)^2-x(A_ot-B_o)^2.
$$

At $x=2/3$, its valuation is
$\min(2v_2(E),1+2v_2(O))$ for $E=A_et-B_e$, $O=A_ot-B_o$,
because the finite valuations have opposite parity. This descent removes
$w$, not any of the extra actual shifted theta values. A finite hierarchy
with free leaf variables has zero elimination ideal in its single top
scalar: a leaf with nonzero coefficient can be solved for any top value.
That statement does not assert algebraic independence of the actual
analytic functions. A successful nonlinear norm needs their additional
correlations.

The binary substitution matrices
$\left(\begin{smallmatrix}4&0\\0&2\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}4&0\\4&2\end{smallmatrix}\right)$ do not
commute; their four length-two products have lower-left entries
$0,8,16,24$. All $2^h$ formal addresses survive through the checked
levels $h\le6$. No eligible finite Mahler system or applicable dyadic
value theorem is supplied. This does not rule out another representation.

Strict TM has no exact AP half-window $m\ge2$, since any three
consecutive Thue-Morse bits include a complementary pair. Adaptive
absorption of residual monomials and small signed sums have also been
tested with negative paid gains. These results reject the tested Gaussian
implementations, not every Gaussian-derived or nonlinear value mechanism.

Nor does H1 force a bounded quadratic exponent defect. The formal word
$d_j=j^2+4$, $g_j=1$ has decreasing anchor scores because
$3(d_{j+1}-d_j)-2(d_j+1)=-2j^2+6j-7<0$ and tending clearance
to its next anchor, so it is H1. Its support
$S_j=j(j-1)(2j-1)/6+4j$ has third difference $2h^3$ at spacing
$h$. Approximation by a quadratic at four such points with error
$\epsilon$ would require $\epsilon\ge h^3/4$. This is a
word-level counterexample, not a positive integer orbit. An arithmetic
estimate using the same original integer remains a possible repair.
