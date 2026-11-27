---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/carry_weight_lift
desc: |
  Shorter odd-index windows admit a proved one-vector height construction, exact specialization defects, and an open second-image or admissible-root step.
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T23:25:02Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/carry_weight_lift

***

The odd-index carry source is f(q)=sum_j 2^j q^(s_j), where s_j
counts the odd steps before the jth even step. Repeated s_j retain
multiple even steps at one odd ordinal. For multiplier a and offset
eta, insert the sign eta and use q0=2/a. The original seed has
Y=(a-2)s+eta=2^d_0 M and Y+f(q0)=0 in Z_2.

This source is distinct from both the original nonlinear three-phase
moments and the reset-index affine determinant family. Its
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/pade_pair_lift|minimal Pade pair and shift lattice]]
already give nonzero-image selection at admitted levels. The quantitative
question is whether an affordable pair survives specialization, or an
affordable single form has an inadmissible root.

## Complete windows return a single truncated direction

The [deflation and window reductions](height_interfaces.md) retain the
same-bank identities, exact kernel classification and finite controls.

Let deg P,deg B<=n<N and Pf-B=0 mod q^N. Suppose
c_(k-n+1)=...=c_k=0 for some n<=k<N. Put R=f mod q^(k+1),
u=deg R when nonzero, v=ord(f-R), and m=max(0,N-v).
Since u<=k-n, deg(PR)<=k. The equations through degree k force
B=PR, and the remaining equations force q^m|P. The whole kernel is

    P=q^m H, B=PR, deg H<=n-u-m.

If R=0 use deg H<=n-m. Every nonzero point image is proportional
to (1,R(q0)); combining them cannot improve the primitive direction.
Unbounded run lengths alone do not ensure that this kernel is nonzero.

## One short nonzero image is available

Keep f_x(q)=eta sum_(j=0..J) x^j q^(s_j) formal. The
[[theory/g1_tower/L3344_short_carry_weight_image/_index|quantified bivariate construction]]
supplies a short polynomial A whose product with f_x has no terms
between q-degrees n+1 and N-1. Removing common factors x-2 before
specialization and 2-aq after it costs no coefficient norm. The result
is a nonzero affine image, with the exact alternative

    F(M)=0 or M>=2^N/(2^d_0 a^n v B 2^(D+J+1)),
    v=(n+1)(D+1).

For N=floor(7n/4), D=8(J+1), B=(J+2)^6 and fixed d_0, this
lower bound tends to infinity at a=3 when J=o(n). The 3-specific
input is 3^4<2^7. J counts every individual even step, including
those in shallow intermediate runs; H1 does not automatically give
J=o(n).

This completes the first-vector construction and height estimate in
the bivariate repair. Its value at the bank remains unresolved. On a
sparse actual integer orbit, the sufficiently short nonzero output
would have to vanish at that integer; its primitive direction would be
X-M up to sign. The positive cycle controls in L3344 show why a
nonzero coefficient vector cannot replace a nonzero value.

Adding a small value term does not repair this generically. At M=1,
X-1+2^E is primitive, has exact value valuation E, and has norm
exactly 2^E. This spends the entire gain. It is a control on that
repair, not an actual-H1 counterexample.

## Specialization defects and their repairs

[[theory/g1_tower/L3343_carry_weight_specialization_defect/_index|The carry-weight specialization theorem]]
starts with H_x=q^3+xq^4+x^2q^6+x^3q^9. Its degree-four
constraint determinant is -x^6(x-2); the new kernel at x=2 cannot
be lifted through its first jet. Seed 71 realizes this entire finite
pattern, with primitive form 7M+1 and bank M=9.

At n=5L+1,N=10L+1 the fixed-chart source q+xq H_x(q^L)
has exact x-2 multiplicity L-2 in its maximal-minor gcd. Its generic
kernel dimension is 3 and its specialized dimension is L+1, while
its point-image rank falls from two to one. A second direction first
appears at degree 6L. Stable specialization and a uniformly sublinear
degree payment therefore do not hold at every legal finite prefix.

These are polynomial-specialization multiplicities, not the complete
integer coefficient content of bank forms. The surviving primitive
direction still has a universal lift and, for positive offset, a negative
root. Increasing the degree restores two independent images; an earlier
order also has an explicit repair. The theorem does not refute the
whole bivariate construction or its possible selected-order versions.

After an arbitrary retained prefix, write
f=R+2^K q^u H_2(q^L)+a tail of order at least u+10L, with
deg R<u. The correct pair is
(P_0(q^L),R P_0(q^L)+2^K q^u B_0(q^L)), where P_0,B_0
are the theorem's specialized pair. Its degree is at most u+4L.
A sufficient positive-offset raw gain bound is

    (10-4 log2 a)L-(log2 a-1)u
       -log2(13(2^d_0+||R||_1)+7*2^K).

Thus the prefix costs 3^u, ||R||_1 and 2^K remain. A concentrated
pattern can pay them; diffuse H1 has no such estimate here. Varying
finite prefixes are not one integer realizing a cofinal sequence.

## First tests and the remaining quantitative input

On the formal Thue tape d_j=1+ceil(j/3)+t_j, with t_j its binary
digit-sum parity and unit gaps, c_(S_j)=2^(j-1). The
[[theory/g1_tower/L3343_carry_weight_specialization_defect/evidence/_index|exact lifting evidence]]
builds the integral coefficient kernel, reduces it, specializes at
x=2,q=2/3, and removes each complete coefficient gcd. D bounds
the x-degree. The last column is the smaller valuation-minus-norm-bit
margin of a selected independent pair.

| n | N | D | Integral kernel rank | Image rank | Pair margin lower bound |
| --- | --- | --- | --- | --- | --- |
| 8 | 15 | 12 | 32 | 2 | 6 |
| 12 | 22 | 20 | 72 | 2 | 11 |
| 16 | 29 | 24 | 105 | 2 | 14 |

Returned bivariate coefficients have at most two bits in these tests.
No shortest-vector optimality or infinite height law is inferred.
Total unimodularity cannot explain them: columns (4,1),(7,2),(9,3)
and rows (11,3),(13,4),(16,5), in (q-degree,x-degree) coordinates,
give the minor with rows (1,1,0), (1,0,1), (0,1,1), of determinant -2.

The live repair is to construct bounded-x-degree integral relations
whose short specialized images have rank two at cofinal selected
orders, or to exclude the first image's admissible root. A possible
basis estimate would give x-degree O(J) and coefficient norm C^J n^C,
together with the required specialized point-image rank. Its first
tests above are positive. The specialization defect and determinant
-2 explain why generic rank and total unimodularity are insufficient;
they do not refute this stronger estimate. It remains unproved here.

Arbitrary positive-integer H1 also needs a budget beyond J=o(n),
potentially using the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|actual-orbit value floor]].
Its independent short-image obligation remains open. The main
projected value-coset route already handles nonvanishing and lacks its
all-order height bound; L3344 cannot be inserted into that coset because
its output may be its exact integer root.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/sheared_carry|sheared-band replacement]]
uses carry-path oscillation instead of the total even count, with
controlled rational-point multiplicity. Fully priced tail windows
also cover an oscillating-density formal H1 calibration. Both
improvements retain the exact-root alternative and the arbitrary-H1
selection gap.

The negative-offset control reverses the single-form root sign. The
a=5 chart still requires 2^d_0 M=eta modulo three. Keep
Delta(s)=9(s-7)/4096 with s=7 and M=1. No result here refutes
L1467 or excludes a positive integer H1 orbit.
