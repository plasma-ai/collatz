---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives
desc: Exact partial values support mixed derivative modules; complete cofinal norms and centered packet selection remain open.
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T12:29:05Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives

***

## The target and the held value interface

The target remains exclusion of a positive integer realizing the entire
fixed tape $d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. It supplies
one calibration of the $X_{1/10}$ leg only. Arbitrary depth increments,
shallow or intermediate stretches and other selected H1 windows remain
separate obligations. A proper restricted domain does not establish a
logical strict weakening of the target or of L527.

Use the same original bank $M$ throughout, with
$y_i=A_iM+B_i$ and compatible dyadic bank $\rho$ as in L3650.
For a nonnegative increasing column set $J$, write $P_J$ for
the completely primitive polynomial of $\det(y_{i+10j}(M))$.
[[theory/g1_tower/L3660_proportional_gap_partial_taylor/_index|L3660 proves exact partial Taylor values]]:

$$
v_2\left(P_J^{(n-l)}(\rho)/(n-l)!\right)=T_l(J_{<l})+l/2
\qquad(20\mid l).
$$

For fixed $20\mid l$, take $P_{l+r,s}^{(r)}/r!$ over windows
$s,\ldots,s+l+r-1$, divide by its **complete** coefficient
gcd $C_{l,r,s}$, and call the resulting degree-$l$ polynomial
$F_{l,r,s}$. Its exact value is
$V_{l,r,s}=T_l(s,\ldots,s+l-1)+l/2-v_2(C_{l,r,s})$.
For any finite generator set, align at $K=\max V_{l,r,s}$
by multiplying by $2^{K-V_{l,r,s}}$. Evaluation divided by
$2^K$ modulo two defines an odd character on their integer lattice.

**[GAP D]** Construct cofinally an odd member $Q_l$ for which
$(K-\log_2\|Q_l\|_1)/l$ is unbounded. This would contradict
$2^K\le |Q_l(M)|\le M^l\|Q_l\|_1$ for the **same positive
integer** $M=\rho$. A rational or dyadic bank, a real source
value, or changing finite realizers does not meet that premise.
No converse or strict-weakness theorem is asserted.

Alternatively $l+1$ independent degree-at-most-$l$ forms with
uniformly unbounded certified surplus suffice: the evaluation
kernel at a fixed $M$ has dimension $l$. Their valuations and
complete contents must still be charged individually. L3660
gives only rank at least $b+1$ at $n=20b$, not a short full basis.

## Finite modules with different directions

These tests use actual bank valuations, including tail sizes outside
the theorem's twenty-divisibility hypothesis. Let $D_l$ use
$r=0,1$ and $0\le s\le l$. Let $O_l$ use the $l^2+1$
sets consisting of all windows in $\{0,\ldots,2l-1\}$ and

$$
[0,u)\cup[v,v+l-u),\qquad 1\le u<l,\quad u\le v\le l+u.
$$

Both are aligned at their common actual value $K$. Exact integer
HNF, followed by a checked unimodular LLL transformation, gives:

| $l$ | $K$ | $v_2(\det O_l)$ | $v_2(\det D_l)$ | $v_2(\det(O_l+D_l))$ | $v_2([O_l+D_l:O_l])$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 12067 | 25444 | 28258 | 25316 | 128 |
| 6 | 39387 | 113577 | 131173 | 113055 | 522 |

The index is that of the one-gap sublattice inside the sum.
Neither original module contains the other. The gain includes
dyadic directions, rather than merely removing an odd index factor.

Define a certified basis margin by
$K-v_2(\operatorname{content}(Q))-H(Q/\operatorname{content}(Q))$,
where $H(P)$ is the bit length of the full coefficient 1-norm.
The best odd margin restricts to vectors of raw value order $K$.

| Degree | Derivative minimum basis margin | Derivative best odd margin | Sum minimum basis margin | Sum best odd margin |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 5259 | 5260 | 6328 | 6329 |
| 6 | 17086 | 17086 | 21105 | 21106 |

These finite lower certificates justify retaining both generator
types in GAP D. They are not asymptotic norm estimates. A lattice
determinant or the apparent balance of reduced vectors does not
bound the last successive minimum cofinally.

## Center augmentation and its normalization obstruction

Extend the original affine recurrence rationally to negative indices.
Use $\det(y_{c+i+10(s+j)}(M))$ at centers
$c=0,-l,-2l,-3l$, derivatives $r=0,1$, and $0\le s\le l$.
Every denominator, primitive leading coefficient and derivative
content is included before alignment. The finite results are:

| Degree | Generators | $K$ | Minimum basis margin | Best odd margin |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 40 | 12067 | 6530 | 6531 |
| 6 | 56 | 39387 | 20884 | 20886 |

All 48 monic smaller-prefix comparisons at these degrees agree.
The degree-four sign control has minimum margin 6530 and the
$a=5$ control has minimum 6403. The multiplier-five chart still
imposes $2^dM\equiv\eta\pmod3$; no multiplier-three root
bound is used there.

Negative-centered primitive polynomials need not have odd leading
coefficient. At $l=4,c=-4,s=0$, its leading coefficient has
valuation 46. The primitive base minor and raw derivative of
the order-five primitive minor both have order 1642, but the
derivative's complete content has valuation two, leaving primitive
order 1640. Both **monic** values have order 1596. This refutes
ignoring leading normalization or transferring raw values through
derivative content unchanged.

The period-compatible test at $l=20,s=0$ gives:

| Center | Monic base and derivative order | Primitive leading order | Primitive base and derivative order | Derivative norm bits |
| ---: | ---: | ---: | ---: | ---: |
| -20 | 176066 | 150 | 176216 | 225881 |
| -40 | 128972 | 295 | 129267 | 169038 |
| -60 | 91039 | 434 | 91473 | 124808 |

The derivative contents are odd here, as checked directly. All
six values use 500000-bit bank precision.

**[GAP C]** Extend the monic smaller-prefix law cofinally with
the correct centered normalization and winning packet. For
$c\in10\mathbb Z$, the first middle packet is a column scaling
of the uncentered one, but the next packet's extra cost over its
tropical floor becomes $n/2+10+c+10s$. At $c=-\kappa n$ this
may be smaller than the first packet's cancellation. Reusing
L3652's winning packet is therefore unjustified. The finite
equalities leave a concrete continuation: identify the changed
packet and prove the mixed-prefix comparison. GAP D remains
even if this value problem is solved.

## Exact cofactor cancellation and tested repairs

For monic uncentered windows $f_{n,s}$, put $X=2^{13}/a^{10}$.
[[theory/g1_tower/L3661_proportional_gap_cofactor_cancellation/_index|L3661 proves the adjacent-order degree reduction]]

$$
Q_{n,s}=f'_{n+1,s}-(n+1)f_{n,s},\qquad
\deg Q_{n,s}=n-1,\qquad
\operatorname{content}_2(Q_{n,s})=2^{65s^2+141s}.
$$

For $20\mid n$ and $v_2(n)<13$, complete primitive division
gives exact order $V_n(s)+v_2(n)-65s^2-141s$.
At $n=20$, the $s=0,1$ primitive values are 233246 and 265530;
their norm bit lengths are 295432 and 334972. The degree loss
has not paid for the ordinary height.

The prefix cofactor is
$C_{n,r}=\prod_{i=1}^n\prod_{j=1}^r(1-X^{i+j-1})^{-1}$.
Normalize $F_r=f_{n+r,s}^{(r)}/(r!C_{n,r})$. The first
difference $F_1-F_0$ cancels the common prefix term. A higher
finite test applies the coefficients of
$\prod_{h=0}^{R-1}(z-X^h)$ to $F_0,\ldots,F_R$.
No all-packet theorem for higher differences is asserted.
After full denominators and contents, the $s=0$ tests are:

| $n$ | $R$ | Exact value order | Norm bits | Margin |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 291 | 961 | -670 |
| 2 | 4 | 492 | 5404 | -4912 |
| 4 | 1 | 2162 | 4422 | -2260 |
| 4 | 4 | 2460 | 15514 | -13054 |
| 6 | 1 | 6976 | 11828 | -4852 |
| 6 | 4 | 7359 | 31759 | -24400 |

Every intermediate $R=0,\ldots,4$ and both $s=0,1$ are tested,
including degree-four sign and multiplier controls. These negative
finite margins diagnose denominator cost, not a cofinal barrier.

Three explicit reductions over $\mathbb Z_{(2)}[a]$ use degree
two, derivatives $r=0,1$, and windows $s=0,1,2$. Each removes
a polynomial coefficient gcd, aligns actual values at $a=3$,
and tracks the odd character through integral-at-two operations.
The monomial reduction stops after five steps, with best odd
primitive margin $-13$. A critical-pair repair creates 120 rows
in 3059 pairs and 79931 reductions; only seven new rows are odd.
A repair prioritizing odd pairs and reducing odd targets by
character-preserving operations creates 80 rows with 100 reductions.
Neither improves $-13$. Both pair procedures stop at prescribed
finite counts with pairs remaining. They are not completed bases
or obstruction theorems. Symbolic degree cancellation has not
controlled the specialized ordinary denominator in these tests.

## The affine norm is held, its actual gcd is open

[[theory/g1_tower/L3659_proportional_gap_affine_norm/_index|L3659 bounds both coefficients of the period-twenty affine-tail determinant]]
using its forty signed sources. The ordered-cluster shortcut is
false at $a=3$, since $64(2^{13}/3^{10})^2>1$; the dominant
source estimate handles the overlap. For the actual odd coefficient
gcd $G_n$, the complete primitive norm is

$$
\|P_n\|_1=2^{6n^2-14n+8}
3^{(200n^3+1740n^2-3110n+1170)/3}F_{n-1}\theta_n/G_n,
$$

where $\log_2(F_{n-1}\theta_n)=O(n)$ with explicit bounds.
Its primitive value is $780n^2-1256n+476$, an instance of
L3162's convex-tail calculation. At $n=2,\ldots,7$ the norm
bit lengths are 1859, 6827, 15514, 28574, 46602, 70262;
the actual $G_n$ bit lengths are 1, 9, 52, 108, 216, 347.

**[GAP A]** A useful subsequence for this degree-one family
must attain $\limsup\log_2G_n/n^3=(200/3)\log_2 3$.
At that boundary a sufficient sharper condition is

$$
\limsup_n\frac{\log_2G_n-(200/3)\log_2(3)n^3}{n^2}
>580\log_2(3)-774.
$$

The upper divisor $G_n\mid\gcd(N_{n-1},N_n)^2$ is proved
and first-tested, where $N_m$ is the odd numerator of the delta
Hankel determinant. Its required joint-gcd rate remains open.
A negative result for this affine family would not refute GAP D.

## Exact failures of other shortcuts

For the full degree-four minor lattice, minimum Taylor orders are
$(12067,7552,4081,1604,0)$, summing to 25304, while the
dyadic determinant order is 25326. The Taylor envelope misses
22 bits of coupled congruences. A repair must retain the joint
triangular constraints or bound their cost, then still prove an
ordinary norm estimate. Also, for
$\Lambda=\langle2^{10},2^{10}M,M^2\rangle$ at $\rho=0$,
the translation threshold
$t_0=\max(0,\max_{j\ge1}\lceil(K-o_j)/j\rceil)$ is five,
while $K-o_1=0$. Only $t_0\le K$ follows from nonnegative orders.
A limsup supplier provides its own cofinal subsequence, not every
sufficiently large precision without a spacing argument.

An explicit two-point field descent works in $\mathbb Q(t)$,
$t^{20}=2$, with $r=t^{26}/a$, $c=t^{295}/a^{11}$ and
$\Theta_r(z)=\sum_{k\ge0}r^{k(k-1)/2}z^k$.
The candidate expression is
$a^{-10}[\Theta_r(c)-(a/2)^{10}\Theta_r(ca/2)+(a/2)^{10}]$.
The rational projection sends $1,t^3$ to one,
$t^8,t^{11},t^{15},t^{16}$ to two, and the other basis powers
to zero. Two complete clock periods check its source coefficient
identity. For $m=5h$, the simultaneous denominator comes from

$$
H(v)=\prod_{z=c,ca/2}\prod_{k=m+1}^{m+h}(v-r^{-k}/z),
\qquad A_i=H_i r^{-i(i+1)/2}.
$$

Invert $A(1)$ in the degree-twenty field, project and remove
complete rational content. The **actual original-bank** forms
$Q\rho-P$ have these values:

| $h$ | Value order | Complete norm bits | Margin |
| ---: | ---: | ---: | ---: |
| 1 | 114 | 1024 | -910 |
| 2 | 268 | 2617 | -2349 |
| 3 | 464 | 4788 | -4324 |
| 4 | 702 | 7536 | -6834 |
| 8 | 2110 | 24415 | -22305 |

The exact descent denominator removes the apparent two-source
advantage in these tests. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|rational-normalization construction avoids that inverse and has positive finite image margins]],
with its cofinal escaping norm still open. This does not exclude other field
constructions or prove a cofinal bound for this one.

For literal bilateral completion, the rational classes are
$CX^r,8CX^r$ for $0\le r<10$, with $X=2^{13}/a^{10}$,
$C=2^{206}/a^{155}$ and $q=X^{10}$. On exponents $(u,v)$
of $2^ua^v$, the $q^{\mathbb Z}$ invariant $100u+130v$
has values 450 and 750. Reflection $z\mapsto q/z$ changes
them to $-450,-750$. No reflected class equals an original
one; this literal completion has forty classes and supplies
no source reduction. Other bilateral value estimates remain open.

## Continuation and controls

The live height construction combines one-gap and derivative
generators, with the tested centers as an additional option.
The next step is to use the exact homogeneous cofactors and
two-source row displacement to obtain integer reductions with
a complete cofinal ordinary norm bound. For centered generators,
GAP C must supply the actual packet value and normalization when using
an exact dyadic character. The alternative
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|residue-escape construction uses proved lower values and an odd-prime certificate instead]],
so does not require GAP C's exact packet on that route.
Positive finite reductions motivate this construction, not its proof.

All retained results are author work. For the actual constant-depth
cycles $(a,\eta,d,g,M)=(3,-1,2,1,1)$ and $(5,1,2,3,1)$,
the value grid has rank one. The relevant high derivatives still
vanish at the cyclic bank; the homogeneous grid also has rank one,
precluding monic cofactor division. The growing-depth hypotheses
are essential. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|evidence entry point]]
rebuilds the stated tests without scratch inputs. GAPs A, C and D,
the original L3654 norm assertion and the fixed-tape target remain open.
