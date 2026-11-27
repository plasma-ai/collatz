---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts
title: Literal graded kernels and the unpaid integral head coset
desc: A cofinal exact ternary selector and a second formal variable retain the whole literal staircase; the selected coset height and arbitrary-H1 coverage remain open.
created: 2026-10-28T23:00:00Z
updated: 2026-10-29T02:05:24Z
---

# Literal graded kernels and the unpaid integral head coset

The target remains the full tending-pd statement L527 in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|complete ancestry sketch]].
The current arithmetic construction asks for an exact integral head coset
at a paid height, using the literal ordered even letters. A cofinal
algebraic selector is proved; the needed quantitative lift is open.
All results and finite tests here are author-recorded.

## A source-independent ternary selector

Suppose $F$ has integer coefficients, all of them divisible by
$3^\sigma$, and $(F/3^\sigma)\bmod3$ is nonrational. By
[[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451's exact integral lift]],
at cofinally many $n$, with $m=\lfloor\rho n\rfloor$ and
$h=\sigma+1$, there is an integer weighted polynomial

$$
Q=\sum_{j=0}^{n-h}2^{\lfloor\beta j\rfloor}r_jz^j,\qquad
[z^k]QF=0\ (n<k\leq n+m),\qquad v_3([z^n]QF)=\sigma.
$$

For $P=[QF]_{\leq n}$ and $A=3^nP(2/3)$, $B=3^nQ(2/3)$,
this gives $v_3(A)=\sigma<v_3(B)$, including $B=0$.
Thus $A+CB\ne0$ for **every** ordinary integer $C$.
No choice of a new source or unknown sign is involved.

Every unit tape with run depths tending to infinity has
$c_{S_i}=2^i$. Its reduction modulo three has infinitely many nonzero
coefficients and unbounded zero gaps, so is nonrational: a rational series
over a finite field has a finite recurrence state and is eventually
periodic; an eventually periodic sequence with unbounded zero gaps is
eventually zero. The selector therefore applies with $h=1$.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|paid image implication]]
closes on $W_\beta$ if, at unbounded **same** supplied orders,

$$
\log_2\|r\|_1\leq(\eta-\varepsilon)n,\qquad
\eta=(1+\beta)(1+\rho)-\max(\log_2 3,1+\beta)>0.       \tag{E1}
$$

**Open:** this price for the specified exact integral head coset.
The adjugate lift costs at most $m\log_2 M+O(m\log m)$ bits for
matrix entries bounded by $M$; on quadratic unit support that is
$O(n^{3/2})$, an insufficient upper estimate, not an impossibility proof.
A short vector elsewhere in the homogeneous kernel does not select the coset.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|normal-contact degree-four construction]]
provides a complementary branch. At $N=2n-2$, square normal matrices
give cofinal formal heads at some finite cap, while distinct positive
source inputs pay the coefficient envelope without a matched profile.
The selected price at an affordable cap and full nonunit-H1 coverage
remain open there. The fixed-profile construction below keeps its own
stated hypotheses and quantitative gap.

## Keep the even count as a formal parameter

Retain every even letter in

$$
F(z,u)=\sum_{\text{even letters}}u^Ez^O,\qquad
\mathcal B(z,u)=\sum_{k\geq0}u^{E_{<k}}z^k,
\qquad z(u-1)F=(1-z)\mathcal B-1.                 \tag{1}
$$

Here $E_{<k}$ is the number of evens at odd coordinates less than $k$.
Each coefficient of $\mathcal B$ is one monomial. An even block of
length $r$ contributes $u^E(1+\cdots+u^{r-1})$, whose product with
$u-1$ is the difference of its two endpoint monomials. This proves
(1), including every internal letter. At $u=2$ it is the complete
binary staircase, not an arbitrary choice of odd coefficient units.

For unit words let $H$ count the even events through $n+m$. Seek

$$
Q(z,u)=\sum_{j=0}^{n-h}\sum_{a=0}^Lq_{j,a}z^ju^a
$$

and set every $u$ coefficient of $[z^k]QF$ to zero for
$n<k\leq n+m$. This zero-one integer system has
$N=(n-h+1)(L+1)$ variables and at most $R=m(L+H+1)$ rows.
If $H=o(n)$, take $L=\lceil\kappa(H+1)\rceil$ with
$\kappa>\rho/(1-\rho)$. Then $R/N$ stays below one.

There is a nonzero formal kernel vector with coefficient height polynomial
in $n$. Indeed the images of $\{0,\ldots,B_0\}^N$ lie in a box
with at most $(NB_0+1)^R$ points. Choose
$B_0^{N-R}>(2N)^R$; the difference of two equal images is a nonzero
kernel vector and $\log B_0=O(\log n)$.

Specialization at $u=2$ might kill all coefficients of $Q$. First divide
out the largest common power $(u-2)^t$. The cancellation identities
survive because the coefficient ring is an integral domain, and at least
one specialized coefficient is nonzero. Its value is the $t$th Taylor
coefficient at $2$, bounded by $3^L$ times the original coefficient
$\ell^1$ norm. Thus the resulting nonzero scalar kernel has norm
$2^{o(n)}$. This proves only homogeneous shortness; it does not establish
its head residue or escape from an integer root.

The weighted Mersenne version uses
$Q_j(u)=u^{\lfloor\beta j\rfloor}R_j(u)$. Under $W_\beta$, every
retained even exponent at odd coordinate $k$ differs from $\beta k$
by $o(n)$ uniformly through $n+m$, and the internal block widths are
$o(n)$. Each cancellation row has a centered exponent interval of width
$W_n=o(n)$. Taking $\deg R_j=O(W_n+1)$ again gives a fixed dimension
surplus and polynomial formal coefficient height. Division by common
$(u-2)^t$ preserves the monomial column factors and costs $2^{o(n)}$.
This is a literal realization of cheap homogeneous vectors, not a proof
of the inhomogeneous coset price (E1).

L10451 concerns the full scalar kernel. It does not place its head vector
in this formal submodule at the proposed degree cap. Both cofinal
availability of the required head at an affordable formal degree and the
height of its exact integral lift remain unproved.

## Exact first tests and failed shortcuts

For $d_i=4+i+t_i$, where $t_i$ is the Thue--Morse bit, let
$m=\lfloor4n/5\rfloor$. The expanded integer matrix is processed by
HNF, retaining its complete kernel; LLL weights each $u^a$ column by
$2^a$. Every formal equation and every specialized equation is checked.

| $n$ | $L$ | Degree defect | Kernel rank | Evaluated rank | Least observed head-vector norm bits |
| --- | --- | --- | --- | --- | --- |
| 24 | 16 | 0 | 96 | 2 | 2 |
| 48 | 4 | 0 | 4 | 2 | 12 |
| 64 | 8 | 0 | 53 | 2 | 10 |
| 64 | 8 | 1 | 49 | 2 | 10 |
| 96 | 12 | 0 | 125 | 2 | 16 |

These norms are finite upper bounds, not optimal or cofinal estimates.
For $n=64,m=51,L=4$ the matrix already has full column rank modulo
three, hence no formal kernel. The larger $L=8$ repairs that particular
failure. Its degree-defect-one row has native evaluated pair size 104
bits against contact at least 116. Evaluating the same $Q$ at $2/5$
gives size 148 bits, changing the displayed margin from $12$ to $-32$.
The formal word is not asserted to be an actual five-map orbit.

For the complete nonunit tape with $r_i=\lfloor d_{i+1}/2\rfloor$,
$W_{1/2}$ holds. At $n=32,m=25$, denominator degree at most $31$,
the centered formal width is five. With $L=8$, the 332 by 288 matrix
has zero kernel. With $L=32$, the 932 by 1056 matrix has kernel rank
129, evaluated rank two and 87 sampled head-unit vectors, the least
observed weighted norm having 23 bits. The empty-kernel case is retained
as a real failure of that formal-degree cap.

For the [[theory/g1_tower/L10447_sparse_source_head_obstruction/_index|same-support rational-value control]],
replace $2^i$ by $2^iu_i$ with all its exact positive odd units.
At $n=48,m=38,L=4$, the kernel rank remains four, but the least
observed head-vector norm has 250 bits rather than 12. The modular rank
is 231 and rational rank 241: ten ternary rank losses cannot be discarded
when lifting a modular kernel. These comparisons are finite, not a theorem
of asymptotically better literal prices.

Two proposed simplifications are false at explicit scopes. The literal
zero-one matrix is not totally unimodular: at $(n,m,L)=(64,51,8)$,
columns $(j,a)=(38,5),(48,6),(60,7)$ and rows
$(k,\ell)=(86,11),(98,12),(108,13)$ give the minor

$$
\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix},\qquad\det=-2.
$$

Also, binary expansion of the control's $u_i$ makes a zero-one bivariate
series of formal degree $o(n)$ with the same rational dyadic value.
It fails the single-monomial staircase condition: already $u_0=47$
gives $\mathcal B_1(u)=u^4-u^5+u^6$, whose value at two is $48$,
instead of the literal $\mathcal B_1(u)=u$. Thus zero-one entries and
small formal degree alone cannot supply (E1).

## Whole-word coverage and the next link

[[theory/g1_tower/L10452_formal_h1_oscillating_profile/_index|L10452]]
constructs a formal word satisfying the full tending-pd condition, real
convergence and multiplier growth but no fixed $W_\beta$.
[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|L10453]]
gives a different formal H1 word on $W_0$ with
$(F/3)\bmod3=1+z^{25}$, and polynomial primitive reduction after every
finite exit cut. The latter invalidates a word-only nonrational-reduction
supplier even before price is considered. Neither example provides an
ordinary integer realizer or rules out adaptive coverage.

The live next construction is an exact integral lift of the required head
coset in the graded kernel, using (1) **and** its single-monomial
coefficients. It must pay the formal degree, every integer correction,
and specialization. Its first tests survive; the height bound is open.
For words outside the primitive hypothesis, the broader paid-image
condition remains available but unproved. Actual-source coverage without
a fixed profile is a separate gap. No recognized external open-problem
implication of this unpaid estimate is known.

| Link in the full sketch | Standing |
| --- | --- |
| Complete ancestry, positive mass, exact source identity | Held at their cited standing. |
| Homogeneous weighted shortness and nonzero image | L10446 and L10450; no root escape follows. |
| Cofinal unrestricted rank | L10449, no height bound. |
| Exact ternary head under primitive nonrationality | L10451, no height bound. |
| **E1: paid integral head or independent image** | Open at the stated same cofinal orders. |
| **W: arbitrary actual-H1 coverage** | Open; both formal supplier shortcuts above fail. |
| Nonzero ordinary-integer contradiction from E1 and W | Proved conditionally. |
| Original charge CC, unbounded-block debt D, cumulative prefix P | Open; not supplied by the new selector. |

The rational native and negative-three cycles have no escaping head;
their primitive reductions are rational and their roots remain.
The seed-seven root and multiplier-dependent closing margin are retained.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|evidence collection]]
reconstructs every table and countercontrol without a saved success log.
