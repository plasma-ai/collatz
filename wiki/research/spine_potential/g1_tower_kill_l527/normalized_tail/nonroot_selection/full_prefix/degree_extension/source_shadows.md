---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows
desc: Maximal degree closes the geometric comparison and exposes a complete rational-shadow height gap; two anchor completions recover the same residue lattice after odd saturation.
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-29T00:31:43Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows

***

The target is L527. The constructions below retain one original bank,
the full prefix, and every odd divisor. Their standing is author-recorded.
They do not prove a source-height supplier on arbitrary H1.

## Endpoint replacement of the geometric gap

[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|The maximal-degree theorem identifies the exact image and bounds its second minimum]].
Set N=2n, H=N-1, E=N+J_0 and M=2^E. With its source norm S_H,
shape constant K_H, and complete shadow minimum h_N, the result is

$$
\frac{2^E}{\sqrt{2n}\,h_N}\le\lambda_2
\le\sqrt{20/3}\,K_H\frac{2^E}{h_N},\qquad S_H\le2^E.       \tag{1}
$$

Here h_N minimizes |A|+bS_H over every integer pair with b>=1 and
A=b theta modulo 2^E. In particular b may be even; this optimization
does not reduce fractions before assigning precision. Scaling a shadow
from a lower precision to E proves that lower precisions give no
larger floor. The geometric excess, defined as the logarithm of the
ratio of lambda_2 to the lower bound in (1), is at most
log2(K_H)+log2(40n/3)/2.

For a fixed source with a nonzero deposit after index zero, K_H is
eventually bounded. With the paid base a^n*2^J_0, equation (1) gives

$$
\frac{\log_2(\lambda_2/(a^n2^{J_0}))}{n}
=2-\log_2 a-\frac{\log_2 h_N}{n}
  +O\!\left(\frac{\log(n+2)}n\right).                     \tag{2}
$$

This closes an all-order geometric estimate at maximal degree. It
pays the lost clock precision J_(n-1)-J_0, rather than assuming a
free degree buffer. Normality is not required by the endpoint theorem;
the cofinal normal cuts of the existing sketch are permitted cuts.

There is an exact cofinal dichotomy when S_H is bounded by a polynomial
in H. For rational theta the paid rate tends to 2-log2(a); for
irrational theta its limit inferior is 1-log2(a). The latter follows
from the bounded gap between consecutive even orders: if all later
shadow heights were below 2^(tau N) for some tau<1/2, cross-multiplication
would make their reduced ratios constant and equal to theta. A
pigeonhole bound gives the matching upper height rate. The proof
retains possible powers of two removed when reducing a shadow.

Thus at a=3 the cofinal 2/5 test is equivalent to irrationality of
theta on this polynomial-growth source class. No extra approximation
exponent is needed for this endpoint criterion. The unresolved
source-specific input is rational-origin exclusion for the H1 words
in that class. This does not assert irrationality or a uniform finite
threshold. The computation uses partial sums and planar reduction;
no growing contact matrix remains to estimate.

[[theory/g1_tower/L3339_primitive_affine_value_class/_index|The earlier affine first-value construction also has a qualitative irrationality equivalence]].
Its product/jet module and norm are different. The endpoint result
supplies an explicit paid second-minimum rate for the present full-source
metric; it does not identify the two families.

## The same integer remains the decisive exception

For two nonproportional E-precision shadows one has the sharper
cross-product bound

$$
(|A|+bS_H)(|A'|+b'S_H)\ge S_H 2^E.                       \tag{3}
$$

Indeed the nonzero integer Ab'-A'b is divisible by 2^E, while the
product on the left contains S_H(|A|b'+|A'|b). This argument works
for every S_H>0, without assuming S_H>=1.

If theta=Y is a fixed positive integer, (Y,1) is an exact shadow.
Once S_H*2^E>(Y+S_H)^2, equation (3) makes it the unique minimizing
pair: proportional pairs with b>1 have larger height. On a hypothetical
actual H1 source,
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|positive injectivity supplies S_H=O_Y(H+1)]],
so this condition is eventually satisfied and h_N=Y+S_H. The stronger
condition 2^E*(S_H-|f_0|)>N*(Y+S_H)^2 also eventually holds.
L3899 then makes (1,-Y) the first-minimum direction and makes lambda_2
equal to the shortest nonroot norm. Equation (2) has limit 2-log2(3).
The proposed upper rate 2/5 would contradict it. Neither (1) nor the
shadow split proves that theta is irrational.

The lower floor is not a prohibition on proving a joint arithmetic
theorem. In particular the complete endpoint image determines theta
modulo M: its Hermite basis is (1,-theta modulo M),(0,M). Thus
specialized image arithmetic retains the source residue itself. A
definition of the nonnegative excess does not imply that determinant,
content or word structure can never constrain h_N. Such a constraint
requires a new proof, not an inference from the split.

## First test of anchor completion and its pair repair

At the beginning of an odd run let t be the elapsed shortcut time,
m the odd count, d the run length, and F the sum of all previous
even-step deposits. Completing the word by odd steps forever gives
the bank rho=-F=A/b in lowest terms, with odd b. The first subsequent
even step has valuation t+d and every later deposit has larger
valuation. Thus

$$
v_2(A-b\theta)=t+d.                                      \tag{4}
$$

Its precision minus logarithmic height is
t+d-log2(|A|+bS). Without numerator-denominator cancellation,
b=a^m and this equals d-(m log2(a)-t)-log2(|F|+S).
The cancelled formula retains the corresponding exact gcd gain.

For the paired formal H1 word with deep run lengths
d_j=8+floor(log2 j), the adjoining odd/even pattern is
O^(d_j) E O E^2. At deep anchors, m log2(3)-t grows on the order
of j log j while d_j grows only logarithmically. At each such anchor
the last two deposits, over the common denominator 3^m, have numerator
15*2^(m-1+J) for the even count J before that pair. Earlier deposits
are divisible by 3^2 in this numerator because the deep run has length
at least two. The reduced completion denominator is therefore 3^(m-1).
The single-completion excess therefore tends to negative infinity,
even though these depths tend to infinity and the real source is
bounded. A depth-only single-anchor estimate cannot cover this word.

The natural pair repair has an exact saturation identity. Take two
reduced completions (A_i,b_i),(A_j,b_j), with exact precisions
e_i<e_j=E as in (4). Scale the first by 2^(E-e_i). Their determinant
has exact two-valuation E, because

$$
A_i b_j-A_j b_i
=b_j(A_i-b_i\theta)-b_i(A_j-b_j\theta)
$$

has valuation e_i and both denominators are odd. The second row
has odd denominator coordinate. Consequently the complete odd
saturation of these two rows is exactly

$$
\{(A,b)\in\mathbb Z^2:A=b\theta\pmod {2^E}\}.              \tag{5}
$$

Every earlier anchor gives the same saturated lattice at precision E.
Adding earlier rows or their two-by-two determinants cannot change
(5). This repairs coverage of the entire residue lattice, but it
retains the small positive-integer bank when one exists. Unsaturated
subfamilies, prescribed signs, and different height constraints are
not identified with this saturation.

A single noninteger or nonpositive shadow with sufficiently large
precision minus logarithmic height can exclude a small positive
integer bank by (3). It does not prove that *every* shadow is large:
the constructed shadow itself is the proportional exception in (3).
That distinction keeps the one-approximant and all-shadow suppliers
separate.

The [whole-period completion continuation](periodic_completions.md)
repairs the single-anchor failure for this paired word and for a
second Thue--Morse gap word. Its complete specialized gcd includes
residual prime powers. A controlled adjacent swap and three tested
clean-period repairs delimit the transfer: those particular completions
fail. The nonperiodic construction below resolves the modified word.
The fixed-word calibrations do not establish the arbitrary-H1
irrationality input.

[[theory/g1_tower/L10755_stage_pade_cofactor_bound/_index|Whole-stage Pade controls the modified word's cofactor size at every order]].
[[theory/g1_tower/L10756_modified_source_irrationality/_index|A Pascal rank bound and narrow Padé band close the modified-word irrationality gap]].
Its two independent forms retain the original bank. Adjacent normality
remains open and is not required. A balanced binary spectral control
prevents inferring the same raw-minor bound from formal H1 alone. The
original nonlinear and normalized affine families keep their separate
content questions.

[[theory/g1_tower/L10757_walsh_cofactor_content/_index|Exact Walsh Smith divisors recover small primitive cofactors in the finite-field spectral control]].
This is an all-order coefficient-content mechanism. A single symbol flip
removes most of its guaranteed dyadic divisor, with the exact loss proved
there. Odd content, other primitive approximants and a useful nonzero
value on the original bank remain separate questions. Large raw minors
alone do not settle those questions.

The [primitive cross-root continuation](primitive_cross_roots/_index.md)
retains exact small pairs from the full integer kernel in four perturbed
examples. Their primitive cross-polynomial has constant two-valuation3,
strictly below that of every nonconstant term at the actual clock.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|bounded-defect short-space construction]]
supplies a positive full-prefix size allowance, with a residual
factor of degree at most20. Cofinal actual-clock root exclusion
or paid local saturation is still missing, followed separately
by a source-selected extension beyond constant-depth stages.

## Controls and the remaining question

[[theory/g1_tower/L10754_finite_pd_proxy_counterexample/_index|The finite middle-quarter present-domination proxy does not supply the paid endpoint bound]].
Its two actual seed 63728127 cuts have squared second minima 3^18 and 3^17
at n=5 and 6, despite the stated depth, density and source-mass conditions.
Both orders are nonnormal. The finite score comparison uses actual run
depths and is not infinite H1. Adding normality removes these witnesses
but needs a separate theorem; no cofinal conclusion follows from them.
Their shortest original-bank nonroot squared norms are 4/9 and 64/9,
so the witnesses refute only the stated second-minimum criterion.

The source and pair identities hold for a=3,eta=-1 and a=5,eta=1.
For the signed source, use S_H=sum |f_j|(2/a)^j and the same
shape constant. At five, 2-log2(5)<2/5, so this proposed rate has
no multiplier-five contradiction. The admissible-root check remains
Delta(s)=9(s-7)/4096 at s=7,M=1,Y=8. No sign or root is discarded.

The nonlinear three-phase moments, their root-specific confluent
defects, L3050's lower divisor, L3051's zero-order support, the
C_7=2059 reduced-neighbor defect, and L1467's open supplier retain
their separate scopes. Endpoint saturation supplies no all-order
content estimate for those families.

The recognized Periodicity Conjecture says that every rational 2-adic
starting point has an eventually periodic parity sequence. Its
published context is
[[../library/monks_yazinski_2004_autoconjugacy/theorem_2_1|the rational-periodicity interface in Theorem 2.1]].
It implies that every aperiodic word has an irrational compatible
origin. For a=3,eta=1, theta=x+1, so it implies irrationality of theta
for every formal H1 word with infinitely many odd and even steps.
With the polynomial source bound added, L3899 converts that qualitative
implication into the cofinal paid rate above. This is a genuine
implication to the formal-source supplier, not only an actual-source
vacuity argument. No converse to Periodicity is proved, and no
nontrivial cycle exclusion is asserted.

Periodicity is not assumed true. The residual formal-source assertion
is a restricted irrational-origin problem; the actual-source restriction
is equivalent to L527 by the integer ceiling and vacuity. No strictly
weaker keystone has been established. The cofinal proof uses all even
orders and proves no pointwise finite threshold or bound on an arbitrary
sparse set of selected normal cuts.
