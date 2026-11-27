---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/normal_blocks
desc: Exact normal-block determinants, content-sensitive areas, rational-character floors and signed fixed-bank energy changes constrain cheap transfer proposals.
tags: []
sources: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/normal_blocks

***

These author-recorded identities retain the balanced full-source
contact family, its complete odd image Lambda_n and unique weighted
metric Q_n. Put E_n=2n+J_(n-1) and B_n=a^n2^J_(n-1).
They support the [variable-degree sketch](_index.md), but supply
no cofinal upper estimate by themselves.

## Normal blocks and their common line

Normalize the diagonal pair at a normal n by P_n(0)=1 and write

$$
P_nf-C_n=\epsilon_n q^{2n+1+s}+\text{higher terms},
\qquad \epsilon_n\ne0,\quad r=s+1.
$$

Then n'=n+r is the next normal order and

$$
h_{n'}=(-1)^{r(r-1)/2}h_n\epsilon_n^r.
$$

Here is an elementary proof. Set L(t^j)=f_(j+1) and
p(t)=t^n P_n(1/t). The polynomial p is monic, with
L(t^i p)=0 for i<n+s and L(t^(n+s)p)=epsilon_n. For 1<=j<=s,
p is a nonzero vector of degree below n+j orthogonal to all
monomials of degree below n+j. Hence h_(n+j)=0. At n'=n+s+1,
replace the final r monomials by p,tp,...,t^(r-1)p, in both rows
and columns. The change is unit triangular. The old H_n block has
zero cross terms. The new block has entry L(t^(i+j)p^2), zero for
i+j<s and epsilon_n for i+j=s. Its anti-triangular determinant
proves the formula.

The literal shifted planes have exactly the common line
q^r K_n intersect K_(n')=Q q^r P_n over Q: the new equations
include the diagonal equation at 2n, and the residual excess gives
the converse. That common polynomial's image and norm scale by
2^r. This restricts literal coefficient shifts, not every possible
transfer of image coordinates.

If n_- is the previous normal order, t=n-n_-, then the block
recurrence is

$$
P_{n'}=A P_n-
\frac{\epsilon_n}{\epsilon_{n_-}}q^{r+t}P_{n_-},
\qquad A(0)=1,\quad \deg A\le r.
$$

The two leading residuals, of degree n+n', cancel. The remaining
r coefficients of A cancel the next r terms in triangular order;
normality gives uniqueness. A finite nonzero next residual is
required. An exact rational pair has no such next block.

## Arithmetic remains in the metric

For any rational balanced basis with contact determinant kappa q^(2n),
and kappa_Z for an integral basis,

$$
\operatorname{area}(\Lambda_n,Q_n)
=\frac{2^{v_2(\kappa_Z)}\|P_1\wedge P_2\|_n}{|\kappa|}.
$$

Indeed the raw image determinant is 4^n|kappa_Z|, odd saturation
leaves 4^n2^v2(kappa_Z), and the basis-to-image determinant is
4^n|kappa|. There is no remaining odd-primary quotient in Lambda_n,
but the real metric can still depend on the full ordinary kappa.

A legal finite prefix O^n E^e followed by enough O's has the sole
deposit f_n=B=2^e-1 through the contact window. For n>=2,
K_n=span_Z(1,q^n). With t=a^n/(2^nB), its complete metric is

$$
Q_n=\begin{pmatrix}1&-t\\-t&2t^2\end{pmatrix},\qquad
\det\Lambda_n=4^n,\qquad
\operatorname{area}(\Lambda_n,Q_n)=(2a)^n/B.
$$

For e>=n the complete Hermite data are identical:
(alpha,beta,gamma)=(1,2^n B a^(-n) mod 4^n,4^n).
At a=3,n=2, B=3 and B=7 give the same data (1,12,16), but areas
12 and 36/7. Thus identical saturated images do not make content
irrelevant to the consumer's metric. This is a finite-prefix
counterexample to that inference, not an H1 counterexample.

## Rational-character floor

For either sign put theta=-f(2/a) in Z_2 and
S_n^abs=sum_(k<=n)|f_k|(2/a)^k. For integers A and b>=1,
every z in Lambda_n satisfies

$$
v_2(Az_1+bz_2)\ge\min(E_n,v_2(A-b\theta)).
$$

The full evaluated contact tail has valuation at least E_n, because
its source indices are at least n. Subtract b times that congruence
from the character to prove the assertion. Its real coefficient
functional has entries A+bS_(n-l), bounded in norm by
sqrt(n+1)(|A|+bS_n^abs). At most one independent vector lies in
its kernel, so

$$
\lambda_2(\Lambda_n,Q_n)\ge
\frac{2^{\min(E_n,v_2(A-b\theta))}}
{\sqrt{n+1}(|A|+bS_n^{\rm abs})}.
$$

At the actual bank A=Y,b=1, the same argument applies to the
nonroot minimum itself. For a different bank its nonroot vector
could lie in the character's kernel; that version would not follow.
A cofinal necessary approximation condition is not a converse
supplier theorem. Cross-multiplying consecutive approximants also
does not automatically work on arbitrarily sparse normal orders:
their height product must lie below the earlier modulus.

In particular, if a prefix condition supplies lambda_2<=B_n2^(tn),
every realizing positive-three bank obeys
Y+S_n>=2^((2-log2(3)-t)n)/sqrt(n+1). Future-dependent selection
does not invalidate this necessary inequality. It also does not
make a cofinal H1 supplier impossible; there is no exclusion of
all source-conditioned arguments here.

For the actual value generator g and projected functional norm pi,
put h=g/pi and let rho be the root length. The exact shear formula
in [[theory/g1_tower/L3890_contact_content_split/_index|L3890]] implies
h<=nu<=sqrt(h^2+rho^2/4). If the root is shortest, rho<=nu, so
h<=nu<=(2/sqrt(3))h. Equality nu=h need not hold: at actual
seed 27,n=7,Y=28 the exact ratio is

$$
\nu^2/h^2=
2413171804614935683/2413114283769057180>1.
$$

## Fixed-bank energy is signed

Write D_n=Q_n^(-1). For successive normal orders let z be the
image of P_n and let L=||P_n||_n^2. The common-line embedding
q^r/2^r is isometric over R and preserves the image. Orthogonal
decomposition about that line gives

$$
D_n=zz^t/L+R,\qquad D_{n'}=zz^t/L+R',
$$

where R,R' are positive semidefinite rank one. Therefore
det(D_(n')-D_n)<=0 and the fixed-bank projection change is
(Y,1)(R'-R)(Y,1)^t, a gained square minus a lost square.
It need not be monotone. At actual seed 27,
pi_5(28)^2/pi_2(28)^2=1792774144/2861018425<1, while
pi_8(28)^2/pi_7(28)^2=
27052996826821956876288000/15581436120880483705319887>1.

Every finite-index image lattice meets the rational line (1,-Y),
including formal sources at arbitrary integer Y. That line alone
does not encode realization. The actual conditions theta=Y and
g>=2^E, together with the complete root multiplicity, are essential.
[[theory/g1_tower/L3898_actual_bank_minor_chain/_index|The bank-dependent minor chain]]
expresses that arithmetic; a favorable signed block sum remains open.

## Separate polynomial consumers

For P in Z[X] of degree at most d and coefficient one-norm H,
suppose P(theta)=0 modulo 2^V and v2(A-b theta)>=T for a reduced
2-adic-integral rational A/b with odd b. Differences of powers give
b^dP(A/b)=0 modulo 2^min(V,T). When this integer is nonzero,

$$
H\max(|A|,b)^d\ge2^{\min(V,T)}.
$$

This is the same integer evaluation principle, not an identification
of direct quadratic, mixed and reciprocal norms. L3895's positive
quadratic and the bounded mixed repair retain their own content,
precision and lift costs. The inequality supplies no cheap embedding
or unbounded gain for either family.
