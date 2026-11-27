---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/abel_tests
desc: |
  Exact Abel-image witnesses, the failed whole-coefficient cover,
  literal odd index, pseudo-bank nonuniqueness, and the original-prefix drift gap.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/abel_tests

***

## The sufficient image criterion

Use the notation and legal odd lifts of
[[theory/g1_tower/L3320_priced_source_images/_index|L3320]].
For T={D} union {D-p:c_p>0,p<=D}, finite convolution gives
A(xi)=sum c_p xi^p W_B(D-p). Thus W_B(D)>0 and the other selected
W_B(n)>=0 suffice for positive original-bank evaluation. This uses
no real infinite tail or polynomial-head error estimate.

The odd-saturated image in coordinates y_n=3^n W_B(n) has weights
a_n=1_(n=D)3^k+2^k c_(D-n)2^(D-n). Any full-rank basis gives a
positive point at price at most S=sum_(i,n)a_n|h_(i,n)|. A deficient
image may also have positive points, but needs a positive center in
its span and a charged rounding radius. Full Abel rank is sufficient,
not necessary. The two-dimensional value image avoids this extra
sign restriction altogether.

## Exact finite witnesses

All sources retain k=6 here. The quadratic source has p_0=0,
p_(j+1)-p_j=j+7 and c_j=2^j. The Thue source adds the binary digit
parity of j+1 to that support gap. The single and periodic defects add
one at j+1=12 and at every multiple of 12, respectively. The critical
source has the unperturbed quadratic support and
G_j=floor(log2(3/2)p_j)-2j, with its literal Mersenne coefficients.

| Source | D,L | V before k | Abel dimension | Saving after odd evaluated content |
| --- | --- | --- | --- | --- |
| Critical | 71,98 | 116 | 8 | 16.18 |
| Critical, precision imposed | 71,98 | 138 | 8 | 35.01 |
| Critical, precision imposed | 133,168 | 239 | 12 | 44.01 |
| Single defect | 93,174 | 187 | 9 | 84.76 |
| Periodic defects | 96,180 | 193 | 9 | 89.22 |
| Thue | 187,264 | 276 | 14 | 89.35 |
| Thue, precision imposed | 187,264 | 300 | 14 | 106.31 |

For Thue D187,L264,V276 the raw positive price saves 82.608 bits;
its odd evaluated content is 107. Its weighted basis-cost logarithm
is 200.301 against original precision 282, certifying more than 81
bits without the odd-content improvement. These are finite forms,
not a cofinal Thue theorem. Exact image points, rather than enormous
coefficient lifts, are retained. The checker reconstructs their full
odd rational source lifts and verifies every contact coefficient,
evaluation and precision congruence. Decimal logarithms display exact
integer prices; they are not used to decide obligations.

Imposing V above the whole lattice's common precision v_0 adds exactly
2^(V-v_0) to its index: it is the kernel of one residual homomorphism.
At critical D71,L98 the increase to V138 costs 22 index bits; at
D133,L168 the increase to V239 costs 45. This repairs a precision
loss, but index alone bounds no positive price.

## Why whole-coefficient covering was too strong

On the full legal coefficient space the correct strict margin is
eta=min_(n in T)W_B(n)/max_(0<=n<=D)|W_B(n)|. Normalizing W_B(D)=1
alone does not bound the denominator. A linear program without all
the norm constraints cannot certify this eta.

For rank r, the covering radius in this norm is at most r lambda_r/2.
A resulting strict-cone supplier must use a precision common to the
whole lattice, not the extra precision of one successful row. At the
critical cut D71,L98,k6, rank r=46 and common original precision 122,
let W be an integral basis of all partial sums cleared by 3^D, let
G=WW^t after reduction, and let G_- be its leading (r-1)-row Gram
matrix. Projection orthogonal to those rows gives

$$
\lambda_r\ge\frac1{3^D}
\sqrt{\frac{\det G}{(D+1)\det G_-}}.
$$

Indeed any r independent lattice vectors include a vector outside their
span; its integer last basis coefficient has magnitude at least one.
The exact reconstructed Gram determinants satisfy

$$
2^{244}(D+1)\det G_-\le r^2 3^{2k}\det G.
$$

Even eta=1 cannot pay this covering bound, before any prefix-mass cost.
The optimistic deficit is about 2.4807 bits. L3314 nevertheless has
a paid row there. This refutes that proposed all-direction criterion
at this cut; it does not refute cofinal selection of other cuts or QF's
different quotient metric. The Abel and value images remove irrelevant
directions from this particular sufficient criterion.

## Odd index and pseudo-bank obstructions

The literal finite prefix (p,c_p)=(0,1),(10,6),(15,56),(19,448),(22,1536)
has cumulative powers 2,8,64,512,2048. At D16,L25 its three Abel
coordinates are y_1,y_6,y_16 and its full image determinant has odd
part 3. Contact at n17 forces B_2=0 modulo 3; contact at n21 then
forces B_6=0 modulo 3, hence y_6=0 modulo 3. An integral literal
image need not already be odd-saturated. No integer orbit realization
of this finite prefix is asserted.

Farkas' alternative between a strict positive distinguished Abel
functional and a nonnegative dual relation supplies no unique dual
pseudo-bank. A concrete counterexample is seed seven:

$$
\Phi(Z)=\frac{1+4Z+44Z^2-48Z^3}{1-2Z},\qquad
\Phi_2(2/3)=-27.
$$

At D8,L16 its legal coefficient space has dimension six and every
form is an original-bank root. The certificate
nu(m)=1+(1/27)sum_(p<=m)c_p xi^p, nu(-1)=1, has nine positive
jumps. Scaling all nu(m) for m>=0 by any factor at least one preserves
the alternative, since every argument D-i is nonnegative. Even fixing
the first jump leaves eight variables subject to at most six affine
equations. The strictly positive certificate has a relative open
solution set of dimension at least two. Uniqueness fails after this
normalization as well; it cannot supply a height estimate.

## Controls and H1 transfer

The nonliteral two-anchor source of
[[theory/g1_tower/L3319_odd_unit_head_obstruction/_index|L3319]]
keeps bank 8. At D32,L56 and D64,L112, the weighted basis-cost logs
are 63.988 and 123.993 against original precisions 64 and 124, although
the corresponding weighted volume means are only 46.740 and 82.686.
The constructed positive points save less than 0.012 bits. The exact
consumer always forces S>=2^(V+k)/8. The finite Mersenne rule, which
this source violates, is a necessary distinction for any stronger route.

At seed 27,D16,L24 the positive Abel witness saves 3.476 bits, below
log2(28). The retained cyclic identities are

$$
\begin{aligned}
8(1-2\xi)+\xi^3+4\xi^4+44\xi^5-48\xi^6&=0 &&(\xi=2/3),\\
4(1-2\xi^2)-\xi^2&=0 &&(\xi=2/3),\\
4(1-8\xi^2)+7\xi^2&=0 &&(\xi=2/5).
\end{aligned}
$$

No root or multiplicity is removed. The sign control needs a different
positive-sum identity; the multiplier control needs different clearing
weights. Neither is excluded by merely reusing the plus-three cone.

For an actual positive orbit, x_(t+1)+1<=(3/2)(x_t+1) and
3log2(3/2)<2. Therefore future maxima of 3d_t-2t are attained.
H1 implies that for every fixed M, all sufficiently late times with
d_t<=M are strictly dominated by some later t' with
d_(t')>d_t+2(t'-t)/3. The qualification d_t<=M is essential.
It does not make every late odd-run start dominated.

For a full-prefix truncation B=1 after cumulative odd time P, the
candidate saving contains
d_next+G_next-log2(3/2)P, as well as fixed and prefix-mass terms.
Domination controls a local interval, not the accumulated drift
log2(3/2)P-G_next. Distinct integer banks bound the logarithmic
correction by O(log j), without bounding that drift. Dropping it is
an unpriced restart. This is the precise missing input in that H1
transfer attempt, not a counterexample to H1 itself.

**Verification.** Author arguments and the [exact finite replay](evidence/_index.md).
The cofinal literal price and actual-H1 selector remain open.
