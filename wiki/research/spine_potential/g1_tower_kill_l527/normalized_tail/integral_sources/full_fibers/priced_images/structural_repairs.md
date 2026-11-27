---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/structural_repairs
desc: |
  Exact contact quotients and aligned intersections survive finite Thue tests;
  scalar-shift and phase-price obstructions delimit the next coupled construction.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T10:15:41Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/structural_repairs

***

## Contact quotient

Let M be the actual odd-saturated Abel image of
[[theory/g1_tower/L3320_priced_source_images/_index|L3320]],
and let N be the image of unrestricted degree-D coefficients subject
only to the same scalar precision congruence. Then M is contained in N.
If both have full rank, N/M is a finite two-group. If its exponent is
2^e, then 2^e N is contained in M. A weighted basis of N of cost S
therefore gives an actual positive-box supplier of cost at most 2^e S.
The charge is the exponent e, not the logarithm of the quotient order.

For the literal Thue source the exact finite Smith exponents are:

| D,L | V before k=6 | Nonzero Smith exponents | e | log2(S_N) |
| --- | --- | --- | --- | --- |
| 32,56 | 60 | none | 0 | 42.504 |
| 64,112 | 121 | 1,2,3 | 3 | 77.132 |
| 187,264 | 276 | 1,2,3,4,5 | 5 | 199.174 |

The checker reconstructs the actual integer quotient matrix and Smith
form, and independently checks its exponent in the inverse change of
basis. No all-cut formula is inferred from these three examples.

## Bounded support displacement and its repair

Write t_j for binary digit parity. Pairing t_(2m)+t_(2m+1)=1 gives

$$
p_{2m}=2m^2+14m+t_m,\qquad p_{2m+1}=2m^2+16m+8.
$$

Removing t_m only from the first formula produces a literal period-two
source with the same coefficients 2^j and displacement at most one.
Its support is p_l=ceil(l(l+14)/2). For Abel coordinates n=D-p,
the displacements delta are -1 or0. Multiply the smaller-n coordinate
by 3^(-delta), then odd-saturate, to align its clearing power.

At D64,L112 the least uniform dyadic scale sending the paired image
into the aligned Thue image is 2^51; at D187,L264 it is 2^81.
Without alignment the exponents are 101 and 256. The unaligned
transferred weighted bases have cost logs 179.377 and 456.851 against
precisions 127 and 282. Thus small support displacement did not justify
a cheap whole-basis transfer. At D32,L56 the paired image even has
rank 3 in four coordinates, where the Thue image has full rank.

The successful finite repair takes the exact lattice intersection.
The integer kernel of the stacked bases (A,-B) constructs it. Its
weighted basis is pulled back through the alignment, charging a common
factor 3 to clear the odd division. The resulting cost logs are 91.723
and 207.766; exact integer comparisons certify savings greater than 35
and 74 bits. The checker verifies inclusion in both lattices and the
full pullback price. No cofinal bound on the last priced directions
is proved. A determinant estimate alone would leave that gap intact.

## Binary identity and the scalar-shift obstruction

Set epsilon_m=(-1)^t_m and introduce independent formal variables q,z:

$$
F(q,z)=\sum_{m\ge0}\epsilon_m q^{m^2}z^m,\qquad
\Theta_b(Z)=\sum_{m\ge0}4^m Z^{2m^2+bm}.
$$

Then the support pairing gives

$$
\Phi_{\rm Thue}(Z)=\frac{1+Z}{2}\Theta_{14}(Z)
-\frac{Z-1}{2}F(Z^2,4Z^{14})+2Z^8\Theta_{16}(Z).
$$

These divisions by 2 are a formal decomposition, not free integral
source lifts. Separating even and odd m gives the exact binary identity

$$
F(q,z)=F(q^4,z^2)-qzF(q^4,q^4z^2).
$$

After R iterations, h=2^R and

$$
F(q,z)=\sum_{0\le b<h}\epsilon_bq^{b^2}z^b
F(q^{h^2},q^{2hb}z^h).
$$

The displayed h arguments are distinct. This is not a claim of
algebraic independence, nor a prohibition on another coupled system.

There is no nonzero finite scalar relation
sum_j P_j(q,z)F(q,q^j z)=P(q,z) over Q(q,z), with finitely many
integer shifts j. Here q,z are independent; at least one P_j must
be nonzero. Clear denominators and write
P_j=sum_k a_(j,k)(q)z^k, allowing Laurent exponents after clearing
monomials. For sufficiently large n, the coefficient of z^n divided
by q^(n^2) gives

$$
\sum_{j,k}\epsilon_{n-k}a_{j,k}(q)
q^{(j-2k)n+k^2-jk}=0.
$$

Group by s=j-2k. Distinct s have disjoint q-degree supports for all
sufficiently large n, since the remaining widths are fixed. A nonzero
group, and then one q coefficient in it, gives a nontrivial eventual
constant-coefficient recurrence for epsilon_(n-k). For fixed s,k there
is only one j, so a nonzero group cannot lose all coefficient vectors
by combining different j with the same k.

A finite-valued sequence with such a recurrence is eventually periodic:
choose its first and last nonzero coefficients, solve for the next term,
and use the finite set of possible recurrence windows. But epsilon is
not eventually periodic. If p were a positive eventual period, for
all sufficiently large m,
epsilon_(2^m-p)=epsilon_(2^m)=-1, whereas

$$
\epsilon_{2^m-p}=(-1)^{m-\operatorname{digit\_sum}(p-1)}
$$

alternates with m. This proves the obstruction. It does not rule out
growing-order Padé approximants, the coupled binary identity, or
specialized identities at q=Z^2,z=4Z^14.

An exact finite operator test uses140 columns with 0<=j<=4,
deg_z<=3,deg_q<=6 and coefficient equations at 30<=n<=45. Its
rank is 140 for epsilon and 95 for constant coefficients. The constant
case keeps F_1(q,z)=1+qzF_1(q,q^2 z). The finite rank test illustrates
the written obstruction and is not its proof.

## Phase-preserving Gaussian repair: contact without a paid price

For the paired source, let 1<=r and 2r<j, and put

$$
B(Z)=\sum_{h=0}^r(-4)^hZ^{h(2j+13-h)}{r\brack h}_{Z^2}.
$$

Group the product B Phi by l=i+2h. For l>=2r its complete group is

$$
2^lZ^{p_l}\prod_{v=0}^{r-1}\bigl(1-Z^{2(j-l+v)}\bigr).
$$

This is the finite Gaussian product identity. The groups j<=l<j+r
vanish. Put

$$
D=p_{j-1}+r(r+1),\qquad N=p_{j+r}-r(r+1).
$$

The groups l<j have degree at most D. For the incomplete groups l<2r,
each term's degree increases with h up to h=floor(l/2); its endpoint
is bounded by the complete group at l=2r, and then by that at j-1.
Also deg B=r(2j+13-r)<=D. The first tail coefficient is
(-1)^r2^(j+r) at exponent N. For l>=j+r, factoring the negative
powers gives the lowest exponent
e_l=p_l-2r(l-j)+r(r-1). The orders e_l+l increase strictly, so the
evaluated residual has exact order N+j+r before the fixed shift k.

At xi=2/3, the Gaussian coefficients obey the usual finite-product
bound: their values are bounded above by
product_(i>=1)(1-xi^(2i))^(-1), uniformly in r,h. This product is
finite since sum_i xi^(2i) converges. Every nonconstant term of B
has weighted size at most C 4^h xi^(h(2j+13-h)); for r<j/2 their
sum tends uniformly to zero. Thus B tends to1 in weighted coefficient
norm. The paired source has radius one and positive value at xi.
Its truncated product A tends in value to that positive sum, and its
weighted norm stays bounded above. Consequently the full graph price
has logarithm log2(3)D+O(1), including a fixed original prefix.

If r/j tends to theta in [0,1/2], the saving divided by j^2 tends to

$$
\frac12+\theta-\frac{\theta^2}{2}
-\log_2(3)\left(\frac12+\theta^2\right).
$$

Its maximum is (1-log2(3))/2+1/(2+4log2(3)), which is less than
-1/8 because log2(3)>3/2. Therefore this construction fails
asymptotically at its charged graph price. This says nothing about
all possible phase constructions or a cheaper evaluated-image lift.
Exact tests (j,r)=(16,4),(32,9),(64,18) have savings approximately
-40.862,-173.591,-714.817 bits.

## Binary descent followed only by truncation

After R binary steps, truncating at h=2^R original support terms
is still ordinary source truncation. Its precision is p_h+h+k and
its clearing degree is p_(h-1)+k. Since p_h is asymptotic to h^2/2,
the leading saving is (1-log2(3))h^2/2, negative. At R=3,4,5,6
the exact tests give approximately -23.928,-92.163,-340.945,-1287.760
bits. The identity alone supplies no priced auxiliary forms.

## Remaining construction

The aligned intersection is a successful first comparison for a route
using joint images across binary Thue blocks. The
[equal-value projection](joint_sources/_index.md) identifies those
images exactly, including signed component values. L3322 supplies
cofinal full congruence images at relaxed contacts. The remaining
obligation is the positive price of the total evaluated value, and
then a separate transfer from this formal family to actual H1 sources.
L3323 excludes finite specialized shift closure with theta corrections,
but does not exclude the correctly rescaled binary family. Its
quadratic scale and coefficient amplitude both change under descent.
The failed truncation and full-gcd Gaussian tests leave that arithmetic
value input open; neither state count nor volume supplies it.

**Verification.** Author arguments and [exact finite evidence](evidence/_index.md).
No cofinal Thue or actual-H1 price theorem is asserted.
