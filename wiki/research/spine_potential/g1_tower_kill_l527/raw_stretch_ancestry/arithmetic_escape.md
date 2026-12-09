---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape
title: Evaluation rank, nonzero image and the remaining escape price
desc: Cofinal rank and paid factor removal leave one precise arithmetic gap, the price of a direction transverse to a fixed integer root.
created: 2026-10-28T20:41:00Z
updated: 2026-12-09T06:46:49Z
---

# Evaluation rank, nonzero image and the remaining escape price

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|Complete ancestry sketch]]

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|literal source series]]
is $F(z)=\sum_{\text{even letters}}2^Ez^O$. The counts $O,E$ are
those preceding that individual letter, with no shallow letters omitted.
For an infinite word of one ordinary positive integer starting at
$y=3^{d_0}M$, exact unrolling gives
$F(2/3)=-3^{d_0}M$ in $\mathbb Q_2$. The full tending-pd H1
hypothesis supplies infinitely many nonzero coefficients and zero intervals
of unbounded length. A rational formal series satisfies a fixed recurrence
beyond a fixed index. A zero interval longer than its recurrence forces all
subsequent coefficients to vanish. Thus this $F$ is nonrational over
$\mathbb Q$, regardless of any reduction modulo three.

## What rank and factor removal establish

Fix $\rho\in(\log_2 3-1,1)$, put $m=\lfloor\rho n\rfloor$, and
let $K_n$ impose $[z^k]\,(QF)=0$ for $n<k\leq n+m$, with $\deg Q\leq n$.
Write $P=[QF]_{\leq n}$. The
[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|cofinal rank theorem]]
proves that $Q\mapsto(P(2/3),Q(2/3))$ has rank two infinitely often.
Multiplying coordinates by $3^n$ and $3^{n+d_0}$, or changing coefficient
coordinates by rational dyadic column weights, preserves this rank.
Consequently some integral pair $(a,b)$ escapes $a+bM=0$ at those
orders, with no bound on its height. No finite ternary-liminf hypothesis
or exception for eventually increasing ternary coefficient content is needed.

Under the linear profile $W_\beta$ of
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|L10446]],
there are nonzero kernels $q_j=2^{\lfloor\beta j\rfloor}r_j$ with
$\log_2\|r\|_\infty=o(n)$. The
[[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|factor-removal theorem]]
strips all common factors $3z-2$, retaining the whole gap and a
subexponential weighted norm. It gives $Q(2/3)\ne0$ at every
sufficiently large order. Re-embedding at the original cap $n$ changes
neither the kernel nor the price estimates. Every evaluated pair is divided
by its entire gcd, including all powers of three.

These are different assertions: cheap nonzero image at all large orders,
and rank two for the unrestricted image at cofinally many orders. Neither
assertion prices the direction transverse to a cheap integer-root pair.
All sufficiently short vectors under a hypothetical ordinary source can
still have the same nonzero primitive pair $(-M,1)$, up to sign.

There is also a stronger residue conclusion when the ternary orders on
nonzero coefficients have finite liminf $j_*$. Choose a fixed late exit
after all coefficients of smaller ternary order, with $d_0>j_*$.
The corresponding series divided by $3^{j_*}$ has integral coefficients;
its reduction modulo three has infinite support and unbounded zero gaps.
Hence that reduction is nonrational. If the augmented convolution rows
$k=n,\ldots,n+m$, columns $0,\ldots,n$, are dependent, reversing the
row relation gives $WF=R+O(z^{n+m+1})$ with $\deg W\leq m$ and
$\deg R<m$, over the residue field. After removing an initial $z^e$,
the degree caps are $D=m-e$ and $<D$, with matching order $n+D+1$.
The same consecutive-order cross-product argument forces eventual
deficiency to imply rationality. Thus the augmented rank is full
cofinally. At these orders the ordinary rows have rank $m$ modulo three,
so their Smith factors are ternary units and their integral kernel maps
onto the modular kernel. Some integral vector has nonzero head modulo
three. Dyadic column weights are units there and do not affect the argument.
For its original evaluated coordinates, $v_3(a)=j_*<d_0\leq v_3(b)$,
so it has no integer root. This is again an unpriced lift. The general
rank theorem does not need this finite-liminf assumption and avoids
any separate high-ternary-content exception for fixed-source escape.

Exact residue tests at every $n=16,\ldots,229$ give augmented
deficiency only at $16,17,18$ for the unit automatic family, at
$18,\ldots,23$ for the even-half family, and never for the shallow
automatic family. The native cycle $1/(1-2z)$ is deficient throughout.
Finite weighted kernels at $n=48,64,96,128$ contain leading-unit
vectors for all three formal tending families and none for that cycle.
These observations do not promote the residue lift to a short-lift theorem.

There is a source-independent version with a fixed denominator degree
defect. [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451]]
proves that if $F/3^\sigma$ is integral and nonrational modulo three,
then at cofinally many orders a kernel of degree at most $n-\sigma-1$
has numerator head of valuation exactly $\sigma$. The two coordinates
$3^nP(2/3),3^nQ(2/3)$ then exclude every ordinary integer source,
without a comparison to a selected initial depth. Its proof supplies the
exact integral lift, but not its height. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|graded literal lift]]
targets that remaining cost. Increasing ternary content can invalidate the
nonrational-reduction premise even on a formal $W_0$ H1 word, as
[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|L10453]]
shows; the unrestricted rank-two route remains available in that case.

## The exact integral-dual obstruction

Set $H_0=\max(\log_2 3,1+\beta)n$. The price proof bounds the
evaluation coefficients for every vector, not only its chosen short one:

$$
|a(r)|+|b(r)|\leq2^{H_0+o(n)}\|r\|_\infty.
$$

There is a uniform integer tail exponent
$V_n=(1+\beta)(n+m+1)-o(n)$ such that, for the same ordinary $M$,

$$
\phi_n(r)=\frac{a(r)+Mb(r)}{2^{V_n}}\in\mathbb Z
\quad(r\in K_n\cap\mathbb Z^{n+1}).                 \tag{1}
$$

View $K_n$ in weighted coefficient coordinates $r$. After orthogonal
projection onto its real span, the norm of this integral functional is
at most $(M+1)2^{H_0-V_n+o(n)}$. At each cofinal full-rank order it is
nonzero. If $d=\operatorname{rank}K_n$, any $d$ independent lattice
vectors include one with a nonzero integer pairing in (1). Applying
Cauchy--Schwarz to vectors of lengths at most $\lambda_d+\varepsilon$
and then letting $\varepsilon\downarrow0$ proves

$$
\lambda_d(K_n)\geq\frac{2^{\eta_\beta n-o(n)}}{M+1},
\qquad
\eta_\beta=(1+\beta)(1+\rho)-\max(\log_2 3,1+\beta)>0. \tag{2}
$$

The same lower bound applies to each escaping vector at every order where
it exists, up to norm conversion factors absorbed into $o(n)$. This uses
the elementary integer pairing, not an upper transference bound. The
last-minimum conclusion is cofinal, not an all-order assertion.

Thus a hypothetical integer source forces exponentially unbalanced kernels:
the first minimum is subexponential, while the last is exponentially large
at cofinal full-rank orders. This is a necessary condition, not a
contradiction. The missing **[GAP E1]** is to exploit literal ordered
weights to obtain an escaping $r$ with
$\log_2\|r\|\leq(\eta_\beta-\varepsilon)n$ at cofinally many
orders, for some fixed $\varepsilon>0$, or an evaluated pair with an
equivalent positive valuation-height surplus. Bounding all successive
minima would be stronger than needed. Its relation to the full win is
unknown; no independently confirmed keystone classification is claimed.

## Tested routes that do not supply that price

**Rank, determinant and an available residue class.** For the literal unit
tape $d_i=4+i+t_i$, where $t_i$ is the Thue--Morse bit, exact complete
integer kernels at $n=32,48,64,96,128$ have evaluated-image determinant
$3^4 2^V$ with $V=64,95,126,186,247$, respectively. Their coordinate
content is one, with no further odd determinant factor. Completeness is
checked by the full unimodular transformation and the full rational
nullity before taking the image's Hermite normal form. No image
saturation or finite-index omission is used.

These properties do not imply cheap escape. For fixed positive integers
$M,r$, the lattice

$$
\Lambda_{V,r,M}=\{(a,b)\in\mathbb Z^2:3^r\mid b,
                    \ a+bM\equiv0\pmod{2^V}\}
$$

has determinant $3^r2^V$, rank two, and the fixed root vector
$3^r(-M,1)$. It also contains a vector with ternary-unit first
coordinate, $(2^V-3^rM,3^r)$. Yet each transverse vector has
$\max(|a|,|b|)\geq2^V/(M+1)$. This exactly refutes a supplier using
only those three lattice properties. It is an abstract control, not a
literal H1 counterorbit. Working in the complete evaluated image may
avoid a poor coefficient norm, but still requires arithmetic information
excluding the persistent root direction.

**Zero intervals and several heads.** On the same literal unit tape, at
all eleven support-aligned cuts
$n=38,48,60,73,86,100,116,132,150,169,188$, the $m=\lfloor4n/5\rfloor$
convolution rows already have rank $m$ modulo three. Deep zero intervals
remove entries, not those equations. Also, if one $Q$ cancels every
coefficient between cuts $a<b$, then
$[QF]_{\leq a}=[QF]_{\leq b}$. The two evaluated root tests are
identical after scaling. Disjoint windows could supply independent tests,
but all their equation counts and earlier-source costs would need payment.
No affordable multicut supplier is proved.

**A real lower bound from coefficient height.** For every $\ell\geq1$
there is an integer polynomial $U_\ell$ of degree at most $\ell$,
coefficient norm at most two, and $3^\ell U_\ell(2/3)=1$. To construct
it, start with target one. For $j=\ell,\ldots,1$, choose
$u_j\in\{-1,0,1\}$ so that the current target minus $u_j2^j$ is
divisible by three, and replace the target by that quotient. The
inductive bound $|\text{target}|\leq2^{j+1}$ leaves a constant
coefficient of magnitude at most two. Orders one through 200 are checked.
Thus coefficient height alone cannot lower-bound the real evaluation.
These polynomials are not asserted to be kernel vectors and do not
refute a more structured kernel selector. Paying for a prescribed nonzero
head followed by a long gap is still an inhomogeneous lift problem; the
[[theory/g1_tower/L10447_sparse_source_head_obstruction/_index|same-support rational control]]
blocks an argument using only support and coefficient orders.

**The automatic theta split.** Define
$\Theta(y;Q)=\sum_{n\geq0}(-1)^{t_n}y^nQ^{n^2}$, formally or
where it converges. Splitting $n=2^rk+s$ gives

$$
\Theta(y;Q)=\sum_{s=0}^{2^r-1}(-1)^{t_s}y^sQ^{s^2}
 \Theta\bigl(y^{2^r}Q^{2^{r+1}s};Q^{4^r}\bigr).        \tag{3}
$$

The $2^r$ phases $2^{r+1}s$ are distinct modulo $2^{2r+1}$, so
integer shifts of the inner summation index do not identify them. Levels
one through eight check both the quadratic and sign identities. This
particular split has a growing displayed family; it supplies no finite
Mahler closure. It does not preclude other finite systems. A finite-depth
elimination would need a bound on its growing collection of values and
its full height cost, which (3) does not supply. Even that automatic
instance would not provide the arbitrary actual-word supplier.

## Remaining sketch and controls

The live unit instance keeps the literal coefficients $c_{S_i}=2^i$,
not merely their orders and support. The next question is a price for a
direction transverse to the nonzero root pair after complete factor
removal. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/ordered_prefixes|complete-prefix updates]]
give an exact formulation and a failed local turn test. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/equal_clock_kernels|dyadic equal-clock interface]]
extends the price calculation but has the same unpaid selection step.
For arbitrary H1 words, **[GAP W]** still asks for affordable orders
without $W_\beta$; the
[[theory/g1_tower/L10448_dyadic_matrix_curvature/_index|curvature obstruction]]
only rules out one uniform diagonal-pricing repair. The original fully
charged (CC) and the unbounded-block debt sum also remain open.

The native cycle $F=1/(1-2z)$ survives factor removal with primitive
pair $(1,-1)$. The seed-seven fixture remains
$\Delta(s)=9(s-7)/4096$ with root seven. Negative three changes the
source sign and retains its cycles. Five changes the unweighted closing
margin to $1+\rho-\log_2 5<0$; a finitely iterated orbit of seven is
only a finite control, not a proof of five-map divergence or an asymptotic
coefficient profile. Formal-series rank and factor division are largely
multiplier independent and cannot by themselves distinguish the target.

The finite five-map calibration uses the literal $x$-coordinate series
$F_x(z)=\sum_{\text{odd letters}}2^Ez^O$ of the actually iterated
source seven, with integer column weights $2^j$. For each retained
kernel put $a=5^nP(2/5)$, $b=5^{n+1}Q(2/5)$,
$V=v_2(a+7b)$ and $H=\operatorname{bitlength}(|a|+|b|)$.
There is exactly one transverse vector in each displayed finite sample:

| $n$ | Exact-root vectors | Root coefficient bits | Transverse coefficient bits | $(V,H)$ |
| --- | --- | --- | --- | --- |
| 64 | 13 | 30–31 | 65 | $(219,217)$ |
| 96 | 20 | 56–57 | 116 | $(333,331)$ |
| 128 | 26 | 76–77 | 166 | $(456,454)$ |

These coordinates are unprimitive; no factor is discarded in this
comparison. The forms are evaluated at the same unchanged seven and
have $V-H=2$, consistent with its ordinary size. The source-thirteen
cycle samples have respectively 62, 94 and 126 retained vectors, all
exact roots. These are exact finite imbalance controls. They prove
neither that the seven orbit diverges nor that it has $W_1$ or unbounded
odd runs, and cannot be used as an infinite counterexample to an
H1-dependent escape theorem.

All positive results here are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/escape/_index|exact replay]]
supports the finite identities and stated counterexamples. It proves no
cofinal height bound. Recognized external open-problem implications:
none known. L527 remains open.
