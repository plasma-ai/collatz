---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources
title: The irregular-source height gap
desc: Exact tests of perturbed Gaussian pairs, phase-supported repair and complete primitive determinants locate the unresolved height estimate beyond arithmetic ramps; a count bounds the product denominator for increments of every period.
created: 2026-10-28T15:31:21Z
updated: 2026-12-04T02:09:24Z
---

# The irregular-source height gap

The [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|arithmetic-ramp calibration]]
uses a nonzero integer auxiliary evaluated at one fixed original bank.
Its Gaussian cancellation is explicit and its coefficient height small
enough to contradict arbitrarily long such prefixes. Neither property
has been transferred to general actual H1 words. This page records exact
tests of that transfer, not an impossibility theorem for rational approximation.
All tabulated integers are recomputed by the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|retained evidence]],
except those of the subsection "Reported orders up to (48, 30)", which
are a report.

## Arithmetic ramps are not supplied by formal H1

Let $t_i$ be the parity of the number of ones in the binary expansion
of $i$, and prescribe unit stretches with depths

$$
d_i=4+i+t_i.
$$

The increments belong to $\{0,1,2\}$ and the depths tend to infinity.
With $c_{i+1}-c_i=d_i+1$, successive anchor scores have difference
$3(d_{i+1}-d_i)-2(d_i+1)<0$. Every future score maximum is attained.
A pd point of remaining depth $r_i$ in run $i$ must beat the next
anchor, which requires $5r_i\geq3d_{i+1}-2$. Even gap points are not
pd. Thus this formal tape has H1.

There are no three consecutive depths in arithmetic progression: their
binary perturbations would have to be constant, since a nonzero slope
cannot stay in $\{0,1\}$ for three terms. Every three consecutive
indices contain an aligned pair $2j,2j+1$, whose perturbations are
opposite. The tape therefore refutes arithmetic-window selection from
the word conditions alone. Its compatible two-adic source is not asserted
to be an ordinary integer. An additional selection theorem using that
integrality remains a different, unproved statement. Related finite-window
transport and its limitations are developed in
[[theory/g1_tower/L3290_finite_ramp_window_transfer/_index|L3290]].

## Literal and recomputed Gaussian pairs

At depths $d_i=4+i$, take the Gaussian denominator of orders $(m,n)=(8,5)$.
Changing only $d_7$ to $d_7+1$ makes its formerly vanishing coefficients
at degrees $9,10,11$ nonzero, with valuations $93,107,121$.
This is an exact failure of the old denominator, not of every adapted
denominator. A single finite defect can be bypassed by a fixed source
shift; infinitely many defects require a cumulative source charge.

For a general prescribed unit-stretch schedule, define its inverse-source
coefficients

$$
c_i=\frac{2^{K_i}3^{d_0}}{3^{d_0+\cdots+d_i}},
\qquad K_i=\sum_{j=1}^i(d_j+1).
$$

Recompute the rational Padé pair with $Q(0)=1$, $\deg Q\leq n$,
$\deg P\leq m$, killing degrees $m+1$ through $m+n$ of
$Q\sum c_iZ^i-P$. Evaluate at $Z=1$ and clear the pair by its
complete rational denominator and integer gcd. Let $V$ be the exact
residual valuation and $H$ the bit length of the larger primitive entry.

| Depth schedule | $(m,n)$ | $V$ | $H$ |
| --- | --- | --- | --- |
| $4+i$ | $(24,15)$ | 900 | 806 |
| $4+i+(i\bmod2)$ | $(24,15)$ | 928 | 1271 |
| $4+i+1_{i\equiv1\pmod3}$ | $(24,15)$ | 924 | 1422 |
| $4+i+t_i$ | $(24,15)$ | 928 | 1713 |
| $4+i^2$ | $(24,15)$ | 15100 | 59358 |

The evidence also checks orders $(8,5)$ and $(16,10)$ in each family.
These finite negative margins prevent inheriting the displayed ramp
estimate at these orders. They prove neither rationality nor an all-order
barrier for the irregular source series.

### Reported orders up to (48, 30)

*Report, not derived here.* The figures of this subsection come from an
earlier computation of the same pairs at the orders $(m,n)=(8t,5t)$,
$1\le t\le6$. They are computed; the program is not in the repository
and the figures were not rerun. The retained evidence does not recompute
them. At $(24,15)$ they are the rows of the table above. Each cell gives
$V$, then $H$. The schedule $4+i^2$ was computed for $t\le3$ only.

| Depth schedule | $t=1$ | $t=2$ | $t=3$ | $t=4$ | $t=5$ | $t=6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $4+i$ | 160, 130 | 458, 400 | 900, 806 | 1486, 1360 | 2216, 2044 | 3090, 2883 |
| $4+i+(i\bmod2)$ | 170, 154 | 480, 537 | 928, 1271 | 1523, 2435 | 2268, 4151 | 3145, 6482 |
| $4+i+1_{i\equiv1\pmod3}$ | 163, 151 | 464, 565 | 924, 1422 | 1497, 2777 | 2230, 4795 | 3137, 7690 |
| $4+i+t_i$ | 162, 156 | 467, 652 | 928, 1713 | 1499, 3445 | 2262, 6197 | 3145, 10061 |
| $4+i^2$ | 760, 1277 | 4810, 13604 | 15100, 59358 | not computed | not computed | not computed |

The same computation splits the complete rational denominator that
clears each pair into a power of 3 and a part prime to 6. It has no
factor 2 in any row. The exponent of 3 is:

| Depth schedule | $t=1$ | $t=2$ | $t=3$ | $t=4$ | $t=5$ | $t=6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $4+i$ | 83 | 255 | 516 | 866 | 1305 | 1833 |
| $4+i+(i\bmod2)$ | 92 | 255 | 536 | 872 | 1338 | 1842 |
| $4+i+1_{i\equiv1\pmod3}$ | 84 | 258 | 523 | 875 | 1316 | 1848 |
| $4+i+t_i$ | 87 | 265 | 525 | 889 | 1318 | 1863 |
| $4+i^2$ | 491 | 3375 | 10876 | not computed | not computed | not computed |

For $4+i$ the part prime to 6 is 1 at all six orders. For the other
schedules its bit length is:

| Depth schedule | $t=1$ | $t=2$ | $t=3$ | $t=4$ | $t=5$ | $t=6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $4+i+(i\bmod2)$ | 8 | 132 | 430 | 1059 | 2039 | 3572 |
| $4+i+1_{i\equiv1\pmod3}$ | 18 | 155 | 596 | 1392 | 2719 | 4765 |
| $4+i+t_i$ | 17 | 232 | 881 | 2036 | 4108 | 7108 |
| $4+i^2$ | 498 | 8257 | 42127 | not computed | not computed | not computed |

In every reported row $H$ is the bit length of the power of 3, plus the
bit length of the part prime to 6 where that part is not 1, minus the
bit length of the integer gcd removed, to within 3 bits. The gcd has at
most 26 bits. So the height that the three schedules with bounded
perturbations add to the ramp's is the part prime to 6.

What the figures show for those three schedules:

- The valuation stays near the ramp's. From $t=3$ on, each $V$ is within
  3.2 percent of the ramp's. At $t=1$ and $t=2$ the difference is at most
  6.25 percent.
- The power of 3 stays near the ramp's. From $t=2$ on, each exponent of 3
  is within 4 percent of the ramp's. At $t=1$ the difference is at most
  10.9 percent.
- The part prime to 6 grows faster than both. Divide its bit length by
  $n^3$, where $n=5t$ is the degree of the denominator. At $t=6$ the
  quotients are $0.1322...$ for $4+i+(i\bmod2)$, $0.1764...$ for the
  schedule of period three and $0.2632...$ for $4+i+t_i$. At $t=4$ they
  are $0.1323...$, $0.174$ and $0.2545$.

The report reads the three quotients as tending to $(\log_23)/6$ times
$1/2$, $2/3$ and $1$, that is to $0.1320...$, $0.1761...$ and
$0.2641...$. This is a reading of six orders at the one ratio $5/8$ of
the degrees. The corpus has no proof that the part prime to 6 grows like
$n^3$, and none of the three constants. If it does grow so, the loss of
the fully determined pair at one point is of a larger order than its
valuation, which is quadratic in $n$, and is not a constant factor.

The report gives a cause. The coefficients of the denominator
normalized by $Q(0)=1$ solve the linear system with matrix
$(c_{m+i-j})_{1\le i,j\le n}$. Each $c_k$ is a power of 2 over a power of
3. By Cramer's rule the part prime to 6 of the denominator of each
coefficient divides the numerator of the determinant of that matrix, and
the numerator polynomial inherits the same bound. The report adds that
this determinant is a product of powers of 2 and 3 on the arithmetic
ramp. That sentence is not right as stated. On the ramp
$c_k=q^{\binom{k+1}2}x^k$ with $q=2/3$ and $x=32/81$, and the identity
$\binom{m+i-j+1}2=\binom{m+i+1}2+\binom j2-(m+i)j$ makes the determinant
a monomial in $q$ and $x$ times the Vandermonde determinant of the nodes
$q^{-j}$, which is a power of $q$ times
$\prod_{1\le j<j'\le n}(1-q^{j'-j})$. Since $1-q^k=(3^k-2^k)/3^k$, the
numerator has the factor $9-4=5$ from $n=3$ on. What holds on the ramp
is that this factor cancels. The determinant is not zero, so the pair is
unique, and it is the explicit Gaussian one of the
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|arithmetic-ramp calibration]].
The coefficients of that pair are polynomials in $q$ and $x$ with
integer coefficients, so only powers of 3 occur in its denominators. On
the other schedules the report's figures show that the part prime to 6
does not cancel.
Other constructions on this page behave differently: the mixed-grid
determinants and the kernels that are not fully determined are not
covered by this report.

## Phase-supported linear repair

For $d_i=d+i+(i\bmod2)$, put $q=2/3$ and
$S(k)=dk+\binom{k+1}{2}+\lceil k/2\rceil$, so $c_k=2^kq^{S(k)}$.
A two-step shift has exact ratio

$$
\frac{c_{k-2j}}{c_k}=4^{-j}q^{-2kj+2j^2-2j-2dj}.
$$

For $m\geq2n$, choose

$$
B_{2j}=(-1)^j4^jq^{(2m+3+2d)j-j^2}{n\brack j}_{q^2},
\qquad B_{2j+1}=0,
\qquad P=[B\sum c_kZ^k]_{\deg\leq m}.
$$

The ratio formula and finite Gaussian product give
$\operatorname{coeff}_{Z^k}(B\sum c_kZ^k)=c_k\prod_{s=m+1}^{m+n}(1-q^{2(s-k)})$
for $k>m$. Hence the intended cancellation window is restored exactly.
The first surviving evaluated term and a clearing exponent are

$$
V=m+n+1+S(m+n+1)-n(n+1),\qquad E=S(m)+n^2+n.
$$

Later terms have strictly greater valuation. To check the denominator
bound, a degree-$k$ product summand has maximal $q$-exponent
$S(k)+(2(m-k)+1+2n)j-j^2$; for $k\leq m$ its maximum is at most
$S(m)+n^2+n$. This also clears $B$ itself. Six exact pairs with
$d=4$, up to $(m,n)=(36,10)$, check these identities.

The displayed clearing bound is too costly. As $m/n\to z\geq2$,

$$
\frac VE\longrightarrow\frac{z^2+2z-1}{z^2+2}
 <\frac32<\log_2 3.
$$

The first inequality follows from $(z-2)^2+4>0$, and the second from
$2^3<3^2$. At $(36,10)$ the exact values are $V=1277$, $E=938$.
This is a failure of these explicit estimates. It leaves open additional
primitive content or a different auxiliary, rather than forbidding all
phase-supported constructions.

**Every period.** The same count holds for increments of every period.
Let the increments of the depth schedule have period $k$, so that the
source splits into $k$ Gaussian series
$\gamma_j\sum_{t\ge0}Q^{\binom t2}z_j^tW^t$, $0\le j<k$, with one common $Q$.
Take $\nu\ge1$ and $m\ge k\nu-1$. The denominator of degree $k\nu$ that
kills the coefficients $m+1,\ldots,m+\nu$ of its product with each series
is explicit:

$$
\sum_{i=0}^{k\nu}b_iW^i,\qquad
b_i=Q^{-i(i+1)/2}\,[Y^i]\prod_{j<k}\ \prod_{t=m+1}^{m+\nu}(1-z_jQ^tY).
$$

Indeed $\binom{t-i}2=\binom t2-ti+i(i+1)/2$, so for $t\ge k\nu$ the
coefficient of $W^t$ in the product with the $j$th series is

$$
\gamma_jQ^{\binom t2}z_j^t\prod_{j'<k}\ \prod_{s=m+1}^{m+\nu}
\bigl(1-(z_{j'}/z_j)Q^{s-t}\bigr),
$$

and the factor $j'=j$, $s=t$ vanishes for $m<t\le m+\nu$. Put
$m=\mu\nu$ with $\mu\ge k$, and suppose $|v_2(z_{j'}/z_j)|<v_2(Q)$, as
holds for the phases of one ramp. At $t=m+\nu+1$ each of the $k\nu$
factors has a negative valuation, $v_2(z_{j'}/z_j)-(t-s)v_2(Q)$, and
later coefficients are deeper because $t>k\nu$. So the residual has
valuation

$$
V=v_2(Q)\,\nu^2\,\frac{(\mu+1)^2-k}{2}+O(\nu).
$$

For the height, the term $b_i\,\gamma_jQ^{\binom{t-i}2}z_j^{t-i}$ of a
numerator coefficient has the power of 3 in its denominator largest at
$t=m$, $i=k\nu$, and the denominator itself needs less by
$v_3(1/Q)\nu^2(\mu-k)^2/2$. So the least power of 3 that clears the pair
has exponent

$$
E=v_3(1/Q)\,\nu^2\,\frac{\mu^2+k}{2}+O(\nu),
$$

and the cleared entries are at most $3^{E}$ times a constant. In units
of $v_2(Q)$ for the valuation and $v_3(1/Q)$ for the height,

$$
\frac VE\longrightarrow\frac{(\mu+1)^2-k}{\mu^2+k}
\le\frac{(\mu+1)^2-2}{\mu^2+2}\le\frac{1+\sqrt{17}}4=1.2808\ldots
\qquad(k\ge2),
$$

since the middle expression decreases in $k$. At $k=1$ the ratio is
that of the
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|arithmetic-ramp pair]],
at most $1.618\ldots$. At $k=2$ it is the limit displayed above, with
$z=\mu$. The exponents stated in
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|L776 (tier 0), at $\mu=2$]],
and in
[[theory/g1_tower/L3967_mixed_gap_certificates/_index|L3967 (tier 0), at $\mu=4$]],
are its values $7/6$ and $23/18$, at bases where less is needed:
$\log_89=1.0566\ldots$ for $Q$ a power of $8/9$, and
$(4/5)\log_23=1.2679\ldots$ for $Q=2^{10}/3^8$.

The largest value of the ratio over $\mu$ is $(s+2k+1)/(s+2k-1)$ with
$s=\sqrt{1+4k^2}$, at $\mu=(2k-1+s)/2$. It equals $1/(1-\Gamma(k,0))$
for the window $\Gamma(l,\sigma)$ of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|the Satz of Väänänen and Wallisser (1989), whose statement was read on the print and whose proof was not]].
In that theorem's terms, with one point for each phase, the condition
that the best ratio exceed the need is
$\gamma=1-v_2(Q)/\log_2\operatorname{den}(Q)<\Gamma(k,0)$. So the
product denominator reaches exactly the window of the Satz, which gives
the linear independence of 1 and the $k$ values with a measure, and
this count adds nothing to its reach. For $Q$ a power of $2/3$,
$\gamma=0.3690\ldots$ lies between $\Gamma(2,0)=0.2192\ldots$ and
$\Gamma(1,0)=0.3819\ldots$. For $Q$ a power of $8/9$,
$\gamma=0.0536\ldots$ lies between $\Gamma(10,0)=0.0487\ldots$ and
$\Gamma(9,0)=0.0540\ldots$: nine phases pass and ten do not.

For the reset tapes of this page $Q$ is a power of $2/3$, and an
exclusion needs a ratio above $\log_23=1.5849\ldots$. So a product
denominator with $\nu$ zeros for each phase excludes no schedule whose
increments have period $k\ge2$, at any $\mu\ge k$, unless the two
cleared entries share a factor whose bit length grows like $\nu^2$. The
count above bounds the primitive height from above only and does not
exclude such a factor. It is a statement about this one construction:
the mixed-grid determinants of the next section, and pairs that are not
fully determined, are not covered by it.

**What reaches period two.** Theorem 1.1 of Rochev (2011) does, where
the Satz and the product denominator stop at one value.
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Its threshold]]
for two values without derivatives has $\alpha=5/24$ and
$\gamma>\beta=7/54$, so it exceeds
$(2/3+5/24)/(2/3-7/54)=189/116>8/5>\log_23$.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|The page on two-phase schedules applies it to every reset tape whose depths are eventually $a+Dt$ and $b+Dt$ in turn]],
with the printed theorem as a premise from outside: its statement was
checked against the print and its proof was not read. So increments of
period two are excluded on that premise.
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves the cases $(a,b,D)=(d,\,c+d+1,\,2c)$, the depths $cj+d+(j\bmod2)$, with no outside premise]],
by a mixed-grid determinant of the kind in the next section. For three
values the threshold has $\alpha=7/54$, $\beta=3/32$ and
$\gamma<829/7200$, so it is below $17200/11913<3/2<\log_23$:
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|increments of period three are outside the theorem's threshold, as the lead on its perimeter records]].

## Full primitive determinant repair

Keep the entire inhomogeneous source pencil

$$
a_0=-3^{d_0},\quad b_0=-1,\qquad
a_j=(3/2)^{d_j}a_{j-1},\quad
b_j=(3/2)^{d_j}b_{j-1}-2^j.
$$

For entries indexed by $\ell+ri+sj$, $0\leq i,j<n$, form
$Z(M)=\det(a_{\ell+ri+sj}M+b_{\ell+ri+sj})$. Clear its full
rational denominator and divide by its **complete coefficient gcd**,
including factors outside two and three. Let $H$ be the bit length of
its integer coefficient $\ell^1$ norm and $V$ its exact valuation
at the compatible original source. For an actual source with
$Z(M)\ne0$, the useful estimate would be

$$
V\leq\log_2\|Z\|_1+\deg(Z)\log_2 M.
$$

Thus a growing precision-height surplus, its size relative to degree,
and nonvanishing are all required. A small coefficient norm alone is
insufficient. The mixed-grid mechanism is already developed in
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335]];
its control values $(V,H)=(411,314),(1224,963)$ at $n=6,9$ are
reproduced before interpreting the new finite tests.

For the alternating schedule, $r=1,s=2,\ell=0$ gives
$(V,H)=(133,98),(794,606),(2343,1764)$ at $n=3,6,9$.
This repairs the tested linear margins. These are the determinants of
L13539's proof at slope 1 and offset 4, and clause (e) of that claim
excludes the schedule, the case $(a,b,D)=(4,6,2)$ of "What reaches
period two".
For $d_i=4+i+t_i$, the same primitive construction gives:

| $n$ | $r=1,s=1,\ell=0$: $V-H$ | $r=1,s=2,\ell=0$: $V-H$ | $r=1,s=3,\ell=0$: $V-H$ |
| --- | --- | --- | --- |
| 3 | 6 | -1 | -4 |
| 6 | -26 | -93 | -209 |
| 9 | -164 | -387 | -845 |

The $n=6,s=2$ polynomial is also evaluated at one actual integer
realizing a 30-edge prefix. Its bank has 631 bits and the exact evaluation
valuation is 610. The complete bank, depths and primitive polynomial are
retained in the evidence asset. All raw tolls in this witness are one,
so its height deficit occurs before any ternary normalization debt.

The identity $\sum_{j=1}^{2k+1}t_j=k+1$ makes the odd-index homogeneous
exponents quadratic. Keeping those phases still does not remove the
inhomogeneous prefix carries. The six menus

$$
(r,s,\ell)\in\{(2,2,1),(2,4,1),(4,4,1),(4,4,3),(2,2,0),(4,2,3)\}
$$

all have negative margins at $n=3,6,9$. The direct odd-index choice
$(2,2,1)$ gives $-25,-255,-945$. These 18 cases refute inheritance
of a useful margin for these grids only. A singular leading matrix in
the wider menu is reported as such, not as a zero full determinant.

## Complete bounded adaptive menus

Take indices $\ell+R_i+C_j$ with
$0=R_0<\cdots<R_{n-1}\leq R_{\max}$, and the same constraints on
$C$. Enumerate every increasing pair, identifying a pair with its transpose.
For each, form the full pencil above, clear all denominators and remove
the complete coefficient gcd. The following are maxima of exact $V-H$
over the whole indicated menus, not selected favorable examples:

| Depth schedule | $n=3$, $R_{\max}=6$, $0\leq\ell\leq2$ | $n=4$, $R_{\max}=8$, $0\leq\ell\leq3$ | $n=5$, $R_{\max}=9$, $0\leq\ell\leq3$ |
| --- | --- | --- | --- |
| $4+i$ | 39 | 87 | 164 |
| $4+i+(i\bmod2)$ | not tested | 73 | not tested |
| $4+i+t_i$ | 7 | 3 | -8 |

The automatic-tape menus contain 360, 6384 and 32004 minors, respectively.
None has a singular leading matrix or an uncertified zero contact.
Their median margins are $-31,-89,-147$. The best margin is attained
by a contiguous block. Thus adaptivity within these tables does not
retain the desired growing height surplus. Larger sizes, non-sum index
patterns and products of pencils are outside this result's scope.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates shows, on the ramp of slope 4 with the Thue–Morse bits, that the determinants on the grids $L(i+j+1)-1$ have a negative margin at infinitely many sizes, and bounds the number of levels that a grid can separate on that tape]].

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|evidence entry point]]
recomputes the entire seven-menu census. A polynomial still needs a
nonvanishing value and a margin exceeding its degree times source height;
a positive finite margin alone does not exclude a source.

## Replacement and remaining input

Fully determined Padé kernels in the formal source variable also lose
the margin at their tested orders: for $n=48,64,96,128$, the automatic
tape gives $V-H=-2,-9,-49,-93$. Requiring fewer cancellation equations
leaves freedom to seek short integer vectors. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|complete-word kernel route]]
uses that freedom and separates a proved coefficient price from an open
arithmetic escape condition. Its weighted nonunit first tests survive.

The full target still requires arbitrary complete actual words, including
nonunit carries and source absorption. A result restricted to one formal
automatic tape is not the supplier for all actual H1 orbits. Both cofinal
escape and prices beyond the stated profile remain open.
