---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/selection
desc: "The whole L527 contact sketch, complete adaptive price, exact reset tests and the open cofinal source-conditioned quotient bound."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T16:27:58Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/selection

The target is whole L527. Assume one divergent positive shortcut orbit has
checkpoint depths tending to infinity at every sufficiently late
present-dominated time, ties included; call this H1. Fix one exit on that
orbit, its ordinary integer $C=x_0+1$, and **every** subsequent even letter.
The proposed contradiction needs a short original polynomial outside the
actual-value kernel at cofinal cuts. The qualitative and quantitative
requirements are separate. The quantitative requirement remains open.

The hardest supplier below is equivalent to L527 **on the actual-H1 domain**:
it implies L527 by the integer consumer, and L527 implies it vacuously.
There is no claim of a strictly weaker keystone. Requiring a full short basis
or an additional nonprefix guard is a stronger sufficient formulation, not
a pointwise equivalent one.

## Source, bands and complete price

At odd count $l$, an even block of length $r_l$ after $E_l$ previous even
steps contributes $c_l=2^{E_l}(2^{r_l}-1)$; an absent block contributes zero.
Let $F(z)=\sum c_lz^l$ and $\rho=2/3$.
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|L11053 supplies the literal source identity and the finite real-prefix bound]],
at its author-recorded standing:

$$
F(\rho)=-C\quad\hbox{in }\mathbb Q_2,\qquad
S_k:=\sum_{l\le k}c_l\rho^l=O_C((k+1)^{1/6}).
$$

The real assertion concerns finite prefixes. It does not give a finite real
limit of $F(\rho)$. The bound consumes positivity and distinct odd states of
the one divergent orbit.

Choose $n,N$ and independent integral polynomials $Q_1,\ldots,Q_4$ with
possibly unequal degree allowances $b_1,\ldots,b_4$. Cancel every high row
$n\le l<N$, and set

$$
Q_0=-\left[\sum_{j=1}^4Q_jF^j\right]_{<n},\qquad
D=\max(n-1,b_1,\ldots,b_4),\qquad
J(X)=3^D\sum_{j=0}^4Q_j(\rho)(-X)^j.
$$

Then $J$ is integral and $2^N\mid J(C)$. This follows directly by evaluating
the full contact $S(z,F(z))=O(z^N)$ in $\mathbb Z_2$; all series coefficients
are integral and $v_2(\rho)=1$.
With
$P(Q)=\sum_{j=1}^4\sum_a|q_{j,a}|\rho^a$,
the **original** source norm obeys

$$
\|J\|_C\le
3^D\left(C^4+\max(1,S_{n-1})^4\right)P(Q).                 \tag{1}
$$

For $j\ge1$ this is direct specialization. For $Q_0$, take absolute
values before collecting coefficients, and bound each truncated convolution
by $\max(1,S_{n-1})^4$. Thus every coefficient of $Q_0$ is paid.
No bound solely on the surviving Schur coordinates can replace (1).

Let $g$ be the gcd of **all five** coefficients of $J$, $H=J/g$, and
$V=N-v_2(g)$. The exact sufficient primitive margin is

$$
G=N+\log_2\operatorname{odd}(g)-\log_2\|J\|_C.
$$

If $J(C)\ne0$ and $G>0$, then
$0<|H(C)|\le\|H\|_C<2^V$ while $2^V\mid H(C)$, impossible for an
ordinary integer. The binary content is a conductor debit; odd clearing
cancels only through the full coefficient gcd.

[[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222 identifies the exact optimum]]
for the complete integral coefficient kernel $K$. Writing
$\Lambda=J(K)$ and
$\Lambda^{\mathrm{odd}}=\{P:mP\in\Lambda\text{ for some positive odd }m\}$,
put

$$
\mu_C=\min\{\|P\|_C:P\in\Lambda^{\mathrm{odd}},\ P(C)\ne0\}.
$$

When the set is nonempty, the optimal margin is $N-\log_2\mu_C$.
This formulation permits an arbitrarily large coefficient lift if its
**complete original polynomial** is bounded directly. It provides no
height theorem for a lift or its correction.
The [[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|complete quotient in L3899]]
is likewise a structural comparison, not a supplied height bound.

## End-to-end sketch and the open link

1. **Held at inherited standing.** Fix the H1 orbit and the one integer
   source. Retain the full literal series, its binary evaluation and finite
   real-prefix envelope. H1 supplies arbitrarily long odd runs.
2. **Held.** Construct the full integral contact kernel at each chosen
   adaptive band and cut. The specialization and complete primitive price
   above give the integer consumer.
3. **Held, homogeneous only.** The
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_selection_limits|weighted row count]]
   gives polynomial weighted size for nonzero contacts at equal degree
   allowances and $N=tn+O(1)$, $t<\sqrt5$. The apparent three-margin window
   is $\log_2 3<t<\sqrt5$. It says nothing about $J(C)\ne0$; the integer
   consumer forces all contacts below its allowance into that kernel.
4. **Held, qualitative only.**
   [[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462 supplies nonzero evaluation cofinally at the same normal cuts]]
   $N=2n-2$. Its linear contacts embed in the degree-four system. The
   required nonrationality of $F$ follows from its literal gaps. There is
   no paid height for these escaping contacts.
5. **[GAP 1].** On every actual H1 source, choose cofinally a cut and bands
   with a nonroot class satisfying $\mu_C<2^N$, or prove a separately paid
   extra conductor and the corresponding strict inequality. Preserve every
   shallow block and the conversion back to the same original $C$.
6. **Held conditionally.** Step 5 contradicts step 2 and proves L527.

A last successive-minimum bound would suffice together with step 4, but a
single short escaping vector need not control a whole basis. Rank, a
formal-source image, or a changing sequence of finite realizing integers
does not prove step 5.

The literal-gap argument can be sharpened without helping the price.
A rational series has an eventual fixed-width recurrence; a sufficiently
late zero block forces all subsequent coefficients to vanish. H1 instead
has arbitrarily long zero blocks and infinitely many later nonzero entries.
The same argument excludes D-finiteness: a polynomial-coefficient
differential equation gives a fixed-width coefficient recurrence whose
leading polynomial is nonzero at every sufficiently large index.
In characteristic zero an algebraic series is D-finite, since its
derivatives lie in a finite extension of $\mathbb Q(z)$. Thus $F$ is
transcendental as a **formal function**. This says nothing about irrationality
of its value at $\rho$. No implication from eventual capture at
$N=\lfloor2.2n\rfloor$ to algebraicity is established; a naive resultant
does not meet the required degree/order inequality. The normal-cut
qualitative result already avoids needing that implication.

## Paid elimination and its first tests

Partition a contact matrix into a nonsingular pivot block and the remaining
rows and columns:

$$
M=\begin{pmatrix}A&B\\E&G\end{pmatrix},\qquad
d=\det A,\quad T=dG-E\,\operatorname{adj}(A)B.
$$

The exact integral kernel is parametrized by the kept coordinates $u$ with

$$
Tu=0,\qquad
\operatorname{adj}(A)Bu\in d\mathbb Z^{\dim A},\qquad
v=\left(-\frac{\operatorname{adj}(A)Bu}{d},u\right).       \tag{2}
$$

The metric of $v$ includes the first component and the induced $Q_0$.
Changing the Schur basis or diagonal weights, with this metric pulled back,
does not change any attainable original primitive margin. Discarding the
integrality condition or pricing only $u$ changes the problem.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/_index|exact first tests]]
apply (2) to
[[theory/g1_tower/L10761_weighted_border_transport/_index|L10761's weighted counterexample]],
its wider bands, the retained paired and four-block weighted fixtures, and
a literal source with pivot determinant $7^5$. They recover every original
coefficient, its weighted norm and original image. These formal fixtures
remain formal; none is an acquired H1 source.

At $n=12,N=27$, the weighted rational fixture
$G=(1+6z)/(1-8z^{10})$ has odd-saturated image index $2^{33}$ both for
$(b_0,\ldots,b_4)=(11,11,11,11,11)$ and $(11,15,11,9,7)$.
For the paired and four-block fixtures at $(11,16,11,8,5)$ the respective
indices are $2^{33}$ and $2^{35}$. These are complete images, not rank-only
results or height estimates.

Unequal bands can genuinely change the binary image. For the one actual
source $C=3^{12}5$, with $b_0=15$, the equal $(15,15,15,15)$ and unequal
$(20,15,10,5)$ bands have indices $2^{46},2^{46}$ at $N=30$ but
$2^{70},2^{72}$ at $N=42$. In these finite cases the images are exactly
the scalar congruence lattices $P(C)=0\bmod2^e$; the constant $2^e$
attains $\mu_C=2^e$. Unequal bands are therefore neither universally
a basis change nor a demonstrated source of strict gain.

Nor is every full image a scalar congruence lattice.
[[theory/g1_tower/L12224_coupled_reset_images/_index|L12224's coupled reset]]
at $x_0=288,C=289,D=1,N=5$ has nonzero Smith exponents $9,25$.
Its index exponent is $34$ while its uniform value conductor is $16$.
Conflating those two quantities loses a complete binary constraint.

## What the local repairs establish

[[theory/g1_tower/L12223_isolated_gap_image/_index|The isolated-gap image]]
has exact minimum $2^{N+r}m$ at $D=h-1,N=2h-2$.
It has a positive nonroot linear generator, yet after using its full uniform
conductor its best margin is $-\log_2m$. Increasing the depth alone does
not supply the strict gain.

The coupled literal block $E^rO^hEO^{3h}E$ has a genuinely different
image. L12224 computes it integrally at $D=h$ and after widening to $2h$.
For the stated explicit large-$r$ thresholds its exact original minima
at the full uniform conductors are

$$
\mu_C=2^{2r+5h+1}ml\quad(D=h),\qquad
\mu_C=2^{r+4h+2}l\quad(h+1\le D\le2h).
$$

One more degree, even with only a linear $Y$ term, removes the factor $m$.
The remaining shortest class is the exact prefix relation
$2B(X+A)+2ka$. Its positive odd endpoint factor $l$ remains paid.
This calculation neither forbids extra precision of a particular larger
vector nor extends its minimum theorem beyond the specified caps.

For the actual source $x_0=66152562688$, extending through the next shallow
block to $N=15$ changes the nonzero Smith exponents to $70,111$ at cap $3$
and $3,60$ at cap $6$. The exact uniform value conductors are $64,40$.
These are full finite image calculations; there is no symbolic minimum
theorem for this extended geometry here.

A proposed bridge grouped the reset graph into $j=o(N)$ blocks of total
length $O(N)$ and hoped for polynomial price in each block length. The
entropy estimate
$\sum_i\log L_i\le j\log(\sum_iL_i/j)=o(N)$ is valid, but its required
local price input is false without a further source hypothesis:
[[theory/g1_tower/L12225_local_length_price_obstruction/_index|L12225 gives actual odd-run exits]]
of block length $r+6$ with optimal uniform margin $-r/2+O(1)$.
Global pd status, cofinal coverage and bank correlations are precisely
the missing hypotheses; the finite family does not refute an H1-conditioned
bound.

## Further repairs and exact failure points

For row $l$ of an active coefficient matrix, let
$d_l=\gcd_i M_{li}$ and
$R_l=\sum_i B_i|M_{li}|$ for a box $0\le q_i\le B_i$.
A zero row contributes one output; otherwise there are at most
$1+\lfloor R_l/d_l\rfloor$. Thus

$$
\prod_i(B_i+1)>
\prod_l\left(1+\left\lfloor R_l/d_l\right\rfloor\right)
$$

is a valid homogeneous collision criterion. It still supplies no
nonzero evaluation. Scaling rows does not change the kernel. Removing
columns can change row content, but at fixed full cap and contact order
a narrower subspace cannot improve the **true** full-space optimum.

A dual-lattice reformulation also retains the unpaid source direction.
The original evaluation $I_C(v)=J_v(C)$, divided by the gcd of all its
values on the coefficient kernel, is an integral dual character. Its
weighted dual norm can be extremely small because that gcd is divisible
by $2^N$. This value gcd is distinct from the coefficient gcd in the
primitive price. The
[[theory/g1_tower/L10461_polynomial_selected_character_transference/_index|selected-character transference bound]]
only adds polynomial losses; it does not supply the necessary literal
separation estimate. A generic last-minimum or transference assertion
therefore restates the missing height input.

The bounded nonliteral control $C=3$ makes the failure explicit. Define
$y_0=-3$, $c_l=1$ for odd $y_l$ and $c_l=2$ otherwise, and
$y_{l+1}=3(y_l-c_l)/2$. Then $F(2/3)=-3$ in $\mathbb Q_2$ and every
real prefix is at most six. The complete images at $N=30,42$ in the
declared equal and unequal bands are $P(3)=0\bmod2^N$, with
$\mu_3=2^N$. The stronger qualitative statement also holds: this series is
nonrational. Its coefficients are bounded; rationality would make them
eventually periodic. The positive real value of that rational periodic
series would then equal its negative rational binary value, impossible.
The control is not literal and has no H1 assertion. It defeats deriving
strict price from the envelope and nonrationality alone.

Other tempting inputs remain unavailable. No theorem here says a literal
positive prefix avoids capture until its orbit converges. Although $F(1)=-1$
in $\mathbb Q_2$ when the even count tends to infinity, the additional rate
$E_k\ge(\log_2 3-1)k-B_0$ used to price that point is not supplied by H1.
No proof here makes derivative jets there ordinary integers for further
consumers.

## Controls and the next link

For multiplier five the original affine source is $C=3x_0+1$; the checker
uses $5^D$ and evaluates at $2/5$. The degree-four equal-band positive
window disappears because $\log_2 5>\sqrt5$. The local reset algebra
continues to hold at five and still gives a nonpositive margin; it does
not distinguish a divergent ternary orbit by itself. Raising the $Y$
degree changes that formal window but supplies no actual-root escape.

For signed cycles the actual source convention is
$C=\eta((p-2)x_0+\eta)$ for map $(px+\eta)/2$ on odd integers.
The cycles from $(p,\eta,x_0)=(3,1,2),(3,-1,10),(5,1,8)$ keep their
roots in the whole original image. They fail the distinct-divergent-state
and H1 hypotheses. Seed seven keeps its actual root $C=8$ in both
band systems at $N=42$, independently of the later exit chart $C=27$.
The native residual $\Delta(s)=9(s-7)/4096$ is unchanged.

The next proposed object is a filtration of the **complete original image**
by successive literal prefix factors. The first coupled test gives, over
$R=\mathbb Z_{(2)}$,

$$
I=(U^2-\lambda^2,2(U-\lambda),K_0),\qquad
I\big|_{U=\lambda}=K_0R,\quad K_0=2^{2r+4h}.
$$

A class outside that prefix factor has original norm at least
$K_0/B^4$ when $C\ge A+\lambda$. Its actual value must still be checked
separately. The first quotient and the next shallow-block tests above
retain both guards and every original coefficient. They supply no short
new class.

[[theory/g1_tower/L12226_full_prefix_price/_index|The complete-prefix operator]]
makes source conversion and its full primitive price explicit through
every intervening shallow block. Its possible gains telescope, and
[[theory/g1_tower/L12227_jet_and_cut_images/_index|homogeneous odd jets and scalar-tail sums]]
have exact limits. Genuine non-scalar band changes remain distinct:
[[theory/g1_tower/L12228_third_reset_price/_index|the same integer through its third reset]]
has a squared endpoint factor in one band, a zero-conductor constant in a
wider band, and an exact nonconstant positive-conductor affine layer.

[[theory/g1_tower/L12229_complete_residual_image/_index|The exact arbitrary-reset quotient update]]
retains the binary-content layers and all mixed conditions. What remains is
a condition H1 actually supplies that bounds a specified primitive coset
outside the actual-value kernel. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|complete residual-price argument and tested repairs]]
retain the source, lift, gcd and original norm, including a complete-image
norm jump with no change in its value conductor.
A positive prefix product alone cannot remove its remaining endpoint
factor. A new global bound must work cofinally on one $C$, not just on a
formal tape or finite realizers. Requiring a nonprefix or full-basis bound
is a proposed stronger supplier, with no necessity or keystone claim.
Without the source-conditioned selected-class bound, GAP 1 remains open.
