---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms
title: Normal-contact forms and the remaining selected price
desc: A source bound without a fixed profile, cofinal original-source escape and exact formal heads retain their full specialization costs; the selected price remains open.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T07:46:42Z
---

# Normal-contact forms and the remaining selected price

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
with depths tending to infinity at every sufficiently late pd time.
It remains open. All new positive statements here are author-recorded.
The construction retains one unchanged ordinary positive source and the
complete ordered even-letter series. Its homogeneous price needs no
fixed binary profile. The price of a selected escaping form remains open.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|original-source character construction]]
supplies qualitative escape at exact normal contact even outside
primitive nonrational reduction.

## Complete sketch and its exact gaps

Write $\alpha=\log_2 3$, $\beta=\alpha-1$ and $z_0=2/3$.
Start at the original odd-run exit $x_0=3^{d_0}M-1$ and put $C=x_0+1$.
With $O,E$ the counts before each letter, set

$$
 F(z)=\sum_{\text{every even letter}}2^Ez^O=\sum_{l\geq0}c_lz^l.
$$

There is no added constant. A full even block of length $r$ contributes
$2^E(2^r-1)$, including every internal letter and shallow run.

| Link | Statement and standing |
| --- | --- |
| Ancestry and depth mass | L10441--L10445 retain their complete normalization and conditional charge statements; L1453 supplies H1 depth mass. No new upper loss bound follows here. |
| Original integer | The literal identity gives $F(2/3)=-C$ in $\mathbb Q_2$ and integral coefficients in $(F+C)/(2-3z)$. |
| Source size | L10454 gives $\sum_{l<m}c_lz_0^l\leq B_C(m+1)^{1/6}$ from distinct positive inputs. L10463, using L6000, strengthens this to a finite real sum on every divergent positive integer orbit. |
| Homogeneous price | Degree-four forms below have norm exponent $\beta/2$ at $N=2n-2$, and $5\beta/6$ at $N=\lfloor7n/3\rfloor$. Proved below. Pigeonhole does not select their head. |
| Exact head availability | If $F\bmod3$ is nonrational, L10455 gives heads at unbounded normal orders for $N=2n-2$, also in the full polynomial module at some finite cap. Fixed primitive content has a paid scalar extension. |
| **[GAP EN] Selected price** | At unbounded same supplied orders, find an escaping form with $\log_2\|q\|_1\leq(2-\alpha-\epsilon)n$, for fixed $\epsilon>0$. A fully paid formal head suffices. Unknown even on the unit class. |
| Original-source coverage | L10462 supplies qualitative escape at unbounded exact normal orders for every nonrational series and fixed source. H1 gives nonrationality over Q. This supplies no primitive ternary head or price theorem. |
| Conditional closure | A nonzero integer $I_C$ has $v_2(I_C)\geq N$ but $|I_C|\leq3^{n-1}\operatorname{poly}_C(n)\|q\|_1$. The selected estimate contradicts these bounds at unbounded orders. |
| **[GAP SC] Direct signed alternative** | L10464 gives the exact affine identity $I_C/3^{n-1}=tB+P_C-H_C$. At the same cofinal normal orders, $H_C<tB$ and $\log_2(tB+P_C)\leq(2-\alpha-\epsilon)n+o(n)$ would close directly. The integral supplier remains open. |

The exact identity and its source convention are proved in
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|the literal-source construction]].
The [[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|distinct-input bound]]
uses the original integer to control both the partial sums and the fixed
constants. Neither compatible two-adic words nor a family of larger finite
realizers supplies that condition. No claim that EN is strictly weaker
than L527 is made: its formulation solely on hypothetical actual H1 orbits
is vacuous if L527 holds. No keystone standing is asserted.

## Price and contact, with every row paid

For $1\leq j\leq4$, let
$Q_j=\sum_{a=0}^{n-2}q_{j,a}z^a$, and impose

$$
 [z^l]\sum_{j=1}^4Q_jF^j=0\quad(n\leq l<N),\qquad
 Q_0=-\left[\sum_{j=1}^4Q_jF^j\right]_{<n}.
$$

The norm is $\|q\|_1=\sum_{j,a}|q_{j,a}|$. The cost of $Q_0$ is
included in the separate evaluation bound, not silently omitted.
Positivity and L10454 give, for fixed $j\leq4$,

$$
 \sum_{l<m}[F^j]_l z_0^l\leq B_C^j(m+1)^{j/6}.
$$

Thus every entry in equation row $l$ is bounded by
$\operatorname{poly}_C(n)(3/2)^l$, for $N=O(n)$.
There are $U=4(n-1)$ unknowns and $R=N-n$ rows. The image of an
integer box $\{0,\ldots,B\}^U$ has at most

$$
 \prod_{l=n}^{N-1}\bigl(B\operatorname{poly}_C(n)2^{\beta l}+1\bigr)
$$

possible row-value vectors. For $N=tn+O(1)$, fixed $1<t<5$,
pigeonhole therefore gives a nonzero homogeneous kernel vector with

$$
 \log_2\|q\|_1\leq
 \frac{\beta(t^2-1)}{2(5-t)}n+O_C(\log n).              \tag{1}
$$

Indeed $(U-R)\log_2(B+1)$ need only exceed
$\beta\sum_{l=n}^{N-1}l+O_C(n\log n)$. Differences of two box
points give an exact integral vector; neither full row rank nor a
modular lift is assumed.

Put $A_j=3^{n-1}Q_j(2/3)$ and

$$
 I_C=\sum_{j=0}^4A_j(-C)^j\in\mathbb Z.
$$

The degree bounds ensure integrality. The series
$Q_0+\sum Q_jF^j$ has integral coefficients and order at least $N$,
so evaluation in $\mathbb Q_2$ gives $v_2(I_C)\geq N$.
The positive truncated-power bound above gives

$$
 |I_C|\leq3^{n-1}\operatorname{poly}_C(n)\|q\|_1.       \tag{2}
$$

For $Q_0$, use the triangle inequality inside the finite convolution
and then the positive truncated-power bound; for $j\geq1$, use
$|Q_j(2/3)|\leq\|Q_j\|_1$. The polynomial and the powers of $C$
are fixed while $n$ grows. This estimate itself requires no infinite
real convergence. The stronger
[[theory/g1_tower/L10463_finite_real_source_mass/_index|finite real-mass theorem]]
makes the envelope a fixed source constant and supports the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|direct weighted affine consumer]].
That alternative still needs a same-order arithmetic selection bound;
it does not provide an unweighted selected coefficient norm.

| Contact | Homogeneous exponent | Escaping allowance | Difference |
| --- | --- | --- | --- |
| $N=2n-2$ | $(\alpha-1)/2$ | $2-\alpha$ | $(5-3\alpha)/2>0$ |
| $N=\lfloor7n/3\rfloor$ | $5(\alpha-1)/6$ | $7/3-\alpha$ | $(19-11\alpha)/6>0$ |

Every entry is multiplied by $n$, with $O_C(\log n)$ paid separately.
The last column is approximately $0.122556$ and $0.260902$ respectively.
A fixed positive improvement below the escaping allowance closes (2)
against divisibility; a finite observed price alone does not.
The longer contact remains an alternative E4, with a larger margin but
without the normal-order existence theorem at that contact.

## Exact heads, caps and specialization

The [[theory/g1_tower/L10455_normal_contact_graded_heads/_index|normal-contact theorem]]
uses $H_M=(c_{1+r+t})$, $M=n-1$, nonsingular modulo three.
Reversing its columns makes its first row the head and its remaining
$n-2$ rows exactly the cancellation window $n\leq l<2n-2$.
An integral cofactor vector supplies a head already in $Q_1$.
For a degree-four form the same degree defect gives

$$
 I_C\equiv-2^{n-1}\left[\sum_{j=1}^4Q_jF^j\right]_{n-1}\pmod3.
$$

This escapes every integer $C$. If $F$ has fixed content $3^\sigma$,
use $h=\sigma+1$, degree at most $n-h-1$ and contact $2n-h-1$;
the entire head has valuation $\sigma$ and every competing term has
larger valuation. This scalar adjustment is not a free polynomial
division in a new variable.

Retain that variable as
$F(z,u)=\sum_{\text{every even letter}}u^Ez^O$.
If $E_l$ is the count before the entire even block at odd coordinate $l$,
then $B(z,u)=\sum_{l\geq0}u^{E_l}z^l$ has exactly one monomial per
coefficient, and

$$
 z(u-1)F=(1-z)B-1.
$$

This is the literal constraint. Zero-one bivariate entries alone do not
impose it. Polynomial cofactors prove a head at a finite formal cap,
but their crude determinant expansion is too expensive. The minimum cap
and entire specialization image can nevertheless be determined exactly
in the rank-one linear module, by
[[theory/g1_tower/L10456_linear_formal_specialization_index/_index|L10456]].
Divide the cofactor vector by its entire polynomial gcd, writing $v$.
Then the full formal kernel is $\mathbb Z[u]v$, its minimum cap is
$\max\deg v_a$, its full image is $\mathbb Z v(2)$, and its index
inside the full scalar kernel is $\gcd_a v_a(2)$.

On the unit word $d_i=4+i+t_i$, where $t_i$ is binary digit parity:

| $n$ | Minimum linear cap | Entire linear image index | Exact scalar head norm | Exact specialized formal head norm |
| --- | --- | --- | --- | --- |
| 32 | 6 | 1 | 9646 | 9646 |
| 48 | 18 | 2 | 710892763 | 1421785526 |
| 64 | 24 | 5 | 679041313396836 | 3395206566984180 |
| 80 | 40 | 13 | 1573827604551457410595 | 20459758859168946337735 |

Every entry is exact in the linear module. The paid formal norms of the
displayed generators are $21468$, $8705245742$, $9861625225043738$ and
$43610742643578747637913$. Those are upper bounds on the best paid
formal norm, since multiplication by a polynomial can produce signed
cancellation. The indices five and thirteen refute a binary-only loss
rule. They say nothing about the entire degree-four image, or the
possibility of a cheaper cofinal sequence of linear orders.

## A failed fixed cap and its signed repair

The [[theory/g1_tower/L10460_literal_cap_obstruction_and_repairs/_index|fixed-cap obstruction and its paid repairs]]
use the finite unit support

$$
 0,6,10,20,23,28,35,38,50,53,63,72,82,93,100,105
$$

through degree $111$. At $n=48,N=112$, formal cap $L=2$ gives a
$758$ by $564$ matrix with rank $564$ modulo three. Its integral
kernel is zero. This is a counterexample to a uniform pointwise
cap-two supplier, including literal coefficients.

Under $z\mapsto z^D$, $n\mapsto48D$ and $N\mapsto112D$, the head
lies in coefficient residue class $D-1$. Write $a=Dr+D-1$ and
$l=Ds+D-1$. That class has exactly the original columns $0\leq r\leq46$
and the original cancellation rows. Thus every cap-two head still
vanishes. Other residue classes can have nonzero kernels. This produces
a family with arbitrarily large minimum gaps and vanishing event-count
ratio, not a cofinal failure along one unchanged infinite word.
Each finite prefix extends to a formal tending-gap unit word.

Two repairs survive exact first tests on this same prefix:

| $n$ | Contact $N$ | Cap $L$ | Fully paid formal norm | Specialized norm |
| --- | --- | --- | --- | --- |
| 48 | 112 | 4 | 1477031 | 890383 |
| 48 | 94 | 2 | 267502 | 156342 |

The second case is a normal order. Its norm has about $18.0292$ bits,
below the leading normal allowance $(2-\alpha)48$; the source constants
in (2) remain payable. A separate unit witness at $n=32,N=74,L=2$
has paid norm $1366$, and also satisfies the smaller normal window.
These are verified vectors, not global degree-four minima.

The construction expands all bivariate equations over $\mathbb Z$.
A unit pivot solves $v_j=\sum_{t\ne j}e_tv_t$ integrally. Substitute
that equation, retaining each complete homogeneous row gcd. The head
transports by $h_t\leftarrow h_t+h_je_t$. The coordinate costs
$w_{j,a,b}=2^b$ admit the sufficient positive transport
$w_t\leftarrow w_t+w_j|e_t|$.
After the unit pivots, compute the complete residual integer kernel,
using a unimodular transform whose nonzero image rows are independent,
and back-substitute with signs. These operations are integral
bijections; a rational-spanning basis alone would not suffice.

Positive transport can overcount cancellation. On the displayed long
window one constructed head basis had a positive bound of more than
$66$ bits, whereas exact signed reconstruction produced the stated
$20.495$-bit upper bound. This is a failure of that basis bound, not a
minimum over all residual combinations. The optional retained
`evidence/util/normal_lift.py` reconstructs the complete signed lift and
records every homogeneous divisor; the default evidence verifies the
final witnesses directly. The quantitative bound for this signed
construction at cofinal normal orders is still **[GAP EN]**.

Both irregular witnesses are replayed on the single positive exit

$$
 x_0=582508896072274126537727430285749369726,\qquad C=x_0+1,
$$

whose preceding odd state is $388339264048182751025151620190499579817$.
It has depth one and maps to $x_0$. The long window has $112$ odd and
$16$ even letters; its nonzero $I_C$ has valuation $124$ and bit length
$596$. The normal window uses the same source through $94$ odd and
$14$ even letters, with valuation $104$ and bit length $591$.
Every formal equation, paid norm, parity letter, source identity and
positive product bound is checked. The large fixed source explains
why these finite examples are not integer-size contradictions.

## Exact obstructions and remaining alternatives

The [[theory/g1_tower/L10459_positive_nonrational_source_control/_index|positive nonrational control]]
has digits in $\{1,2\}$, nonrational reduction modulo three and fixed
dyadic value $-3$. It has cofinal normal heads, yet every escaping
degree-four form costs at least
$2^N/((6^4+3^4)3^{n-1})$. Its forced exponent is exactly the escaping
allowance, without the fixed improvement EN needs. It lacks the literal
staircase already at its third coefficient. Thus neither positivity,
bounded coefficients, qualitative nonrationality nor homogeneous
shortness can replace a proof of the literal selected price.

The [[theory/g1_tower/L10458_no_cofinal_affine_h1_profile/_index|dyadically curved formal H1 word]]
rules out even a cofinal choice of slopes fitting whole original
prefixes to sublinear error. Its error is at least $X/72-o(X)$ at
every sufficiently large cutoff $X$, uniformly over slopes through the
origin. The source bound in L10454 bypasses that acquisition step for
this route; it does not prove a matched profile or settle the old
normalized-loss charge.

The [[theory/g1_tower/L10457_selected_character_transference/_index|selected-character transference theorem]]
also repairs an excessive full-dual requirement. For a lattice with
nonzero head $h$ modulo three, write $\mu_h$ for the least head norm
and $\delta_h$ for the distance to the coset representing $h/3$.
Then $1/3\leq\mu_h\delta_h\leq2^{r/2}$ in Euclidean norm, where
$r$ is rank. The smallest vector of the entire dual may be perpendicular
to every useful head. Both an abstract primitive kernel and a literal
four-event prefix exhibit that failure.
[[theory/g1_tower/L10461_polynomial_selected_character_transference/_index|The Gaussian bound]]
sharpens the upper factor to $(r\ln2+2\ln(5/2))/\pi$, so transference
for the specified character costs only a polynomial in the order.

For a hypothetical original source, $I_C/2^N$ is an integral functional
on the whole kernel. Its reduction modulo three is a unit multiple of
$h$, so an appropriate sign of $I_C/(3\cdot2^N)$ represents the
selected coset. The norm of this representative is at most
$\sqrt U\,3^{n-1}\operatorname{poly}_C(n)/(3\cdot2^N)$, by the
coordinate estimate behind (2). Thus a lower bound for this selected
distance, on the same supplied orders, is an alternative quantitative
target. The full-dual lower bound is sufficient but unnecessarily strong.

When a whole formal head is unavailable, use the original polynomial
$J(X)=\sum_{j=0}^4(-1)^jA_jX^j$. It suffices that $J(C)\ne0$.
A nonzero coefficient vector with all coefficients of one weak sign
excludes every $C>0$; a family with no common positive integer root
also suffices. Five linearly independent coefficient vectors guarantee
escape from a fixed root; two do not in degree four. Final image rank,
coefficient-kernel equality, and the price of a formal preimage are
different obligations. No free saturation of the image is allowed.

Polynomial primitive reduction is a failure of the ternary normal-order
premise, not a universal no-head theorem. L10462 supplies qualitative
original-source escape on these words without that premise. For L10453,
$f=F/3$ starts $1+4z^{25}$ with next support $61$. At $n=32,N=55$,
$Q_1=z^6$ and $Q_0=-z^6-4z^{31}$ give an exact head. More simply,
$F=z$ gives $Q=z^{n-2}$ at all $n$.

The coefficient price for this original-source escape remains open.

## Other surviving certificates

The matched-profile branch has a fixed-degree extension. Suppose
$v_2(c_l)\geq\beta l-o(l)$ and $\log_2|c_l|\leq\beta l+o(l)$,
with zeros allowed, $\beta\geq0$, and fix integers $k,h\geq1$.
Use $Q_j=\sum_{a=0}^{n-1-h}2^{\lfloor\beta a\rfloor}r_{j,a}z^a$
for $1\leq j\leq k$, the same truncation rule for $Q_0$, and contact
$N=(k+1)n-s_n$ with $s_n\geq\epsilon n$ and $N\geq n$.
Each fixed power $F^j$ has the same valuation and size slopes, up to
sublinear error, by its convolution expansion. Divide each equation
by its entire binary row divisor. Its remaining entries have size
$2^{o(n)}$, and the variable surplus is $s_n-kh$.
Integer-box counting gives a nonzero homogeneous vector with
$\log_2\|r\|_1=o(n)$.

With $H_0=\max(\log_2 3,1+\beta)$, the exact evaluated form obeys

$$
 v_2(I_C)\geq(1+\beta)N-o(n),\qquad
 |I_C|\leq2^{H_0n+o(n)}\|r\|_1\sum_{j=0}^k|C|^j.
$$

The first inequality uses the lower valuation of every coefficient
after contact, including the column weight, then the extra factor
$(2/3)^l$; the second uses the upper slope in the complete truncated
convolution. The fixed degree defect still makes the top $Q_0$
coefficient a sufficient ternary escape certificate. No cofinal
balanced higher-degree normal-order or selected-height theorem follows.
At multiplier five, increasing $k$ can make this conditional allowance
positive, so closing alone does not separate the multipliers on this
branch. Its selected bound must carry the arithmetic input.

A different sufficient certificate is real positivity, when the infinite
real series converges absolutely. For a linear form with the same contact,
put $\tau_t=\sum_{l\geq t}c_lz_0^l$. If $C\geq1$, $c_l\geq0$, and

$$
 |Q_1(z_0)|(1+F_{\mathbb R}(z_0))
 >\sum_a|q_a|z_0^a\tau_{N-a},
$$

then $I_C\ne0$. Indeed the real remainder $T$ satisfies
$Q_0(z_0)+Q_1(z_0)F_{\mathbb R}(z_0)=T$ and has absolute value
at most the right side. If $I_C=0$, then
$T=Q_1(z_0)(C+F_{\mathbb R}(z_0))$, a contradiction.
This supplies a certificate, not its coefficient price or a lower bound
on $|Q_1(z_0)|$. Small integer coefficients alone allow extremely small
evaluations at $2/3$.

Any numerical application must pay the infinite tails. For the unit
word $d_i=4+i+t_i$, if $S_I$ is the first omitted support, the omitted
tail is bounded by
$2^Iz_0^{S_I}/(1-2z_0^{d_{I+1}})$ when the denominator is positive:
later depths are nondecreasing. For the same-support nonliteral control
of L10447, whose additional odd factors satisfy
$u_i<2^{d_{i+1}+2}$, the bound
$2^{I+d_{I+1}+2}z_0^{S_I}/(1-8z_0^{d_{I+1}})$ is valid at contracting
cutoffs, since consecutive depths differ by at most two. Truncated
positive sums can be lower bounds on the left side, never unqualified
upper bounds on the infinite tails. Under $W_0$, the full convolution
retains the sharper tail scale $\|q\|_1z_0^N2^{o(n)}$.
No universal selected price is inferred from either certificate.

## Controls and next construction

The native control remains $\Delta(s)=9(s-7)/4096$, with root seven
and canonical exit source $C=27$. Native $F=1/(1-2z),C=3$ and
negative-three $F=1/(1-2z^2),C=-9$ are rational. Clearing their
denominators in a fixed-degree auxiliary shows that sufficiently long
contact forces the original evaluated value to vanish. They supply no
cofinal escaping heads. The repeated native states do not satisfy
L10454; negative-three also loses positive tolls and the positive-source
argument.

For multiplier five, the analogous evaluation costs $5^{n-1}$.
The normal allowance $2-\log_2 5$ is negative. At contact $7n/3$,
the row-price subtraction likewise loses the margin. Higher-degree
matched-profile constructions can regain a positive five margin, so
their selector must supply any additional distinction. None of these
comparisons claims a divergent five-map integer realizer.

The next construction is a quantitative signed lift in the literal
degree-four module at unbounded same normal orders, retaining its actual
image and all coefficient weights. The adaptive-cap and normal-contact
repairs passed their first tests. No small-row, sublinear-event or
qualitative-rank assertion pays the missing selected norm. For the
nonunit class, L10462 supplies an original-source direction at the same
normal contact. Its normalized image character still needs its own
price; no estimate for a primitive ternary head transfers automatically.

The earlier charge CC, growing-block debt D, prefix restriction P and
matched-profile route W remain at their
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|recorded exact gaps]].
No implication between their unpaid suppliers and EN is asserted.
No implication in either direction to a recognized external open problem,
other than the named Collatz target, is established here.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|replayable evidence]]
retains the necessary polynomial witnesses and the unchanged finite source.
Finite checks support their stated examples; the universal conclusions
rest on the written proofs. L527 remains open.
