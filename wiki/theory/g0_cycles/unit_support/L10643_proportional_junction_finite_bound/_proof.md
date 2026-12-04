---
name: theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_proof
desc: |
  All primitive nonbase proportional Pell factor equalities have an explicit uniform finite parameter ceiling.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_proof

***

**Verification record.** Author-recorded, tier 0. The argument below
uses the published additive real Corollary 2.3 of
[[../library/matveev_2000_linear_forms/_index|Matveev (2000), with its source-reading qualifications]].
For positive algebraic alpha_i in a real number field of degree D and
nonzero Lambda=sum b_i log alpha_i, it gives

    log|Lambda| > -C_1(n) D^2 A_1...A_n log(eD) log(eB),
    A_i >= max(D h(alpha_i), |log alpha_i|, 0.16),
    B >= max_i |b_i|,
    C_1(n)=min((e/2)30^(n+3)n^(9/2), 2^(6n+20)).

The B-star option permits the displayed coefficient bound. Zero coefficients
can be omitted; the larger constants used below remain valid. The consumed
statement and its parameters are recorded on the source card. Sections 2
and 21 were consulted; the internal proof in Sections 3–20 is not reconstructed
or independently verified here. All specializations and elementary steps
used in this result are supplied below. The conclusion is finite effective
boundedness, with no claim that the remaining set is empty.

## Statement

Let g>1 be an odd integer prime to 3; let r,s be positive coprime odd
integers; let a>=1 and c=2^a, with 3 dividing cg^r-1. Put

    x=6g^s+1, y=2cg^r-1,
    W_(2h+1)(z)=U_h(z)+U_(h-1)(z),
    V_(2h+1)(z)=U_h(z)-U_(h-1)(z),
    U_-1=0, U_0=1, U_(h+1)=2z U_h-U_(h-1).

Suppose j,J are positive odd indices, prime to 3, satisfying the actual
factor equality

    g^s W_j(x)^2 = g^r V_J(y)^2.                    (F)

Apart from r=s=1, j=J=1, every such solution has

    log g < 2000,
    a < 10^90, r+s < 10^90, max(j,J) < 10^291.      (B)

In particular the primitive, nonbase parameter tuples form an effectively
bounded finite set. Actual full fundamental indices, positive odd conic
coordinates and cyclic matching are additional guards, so (B) applies to
that admissible subdomain. No guard is dropped when using it there.

For a nonprimitive representation put d=gcd(r,s), replace g by g^d and
r,s by r/d,s/d. Equation (F) is unchanged. Thus this normalization loses no
actual junction. Bounds on this primitive representation suffice; the displayed
bound on r+s is not asserted for an arbitrarily redundant representation.

## Retained primes and the index lower bounds

For every prime p dividing g, p>=5. The odd-power binomial expansion gives

    v_p(W_j(6g^s+1))=v_p(j),
    v_p(V_J(2cg^r-1))=v_p(J).                       (R)

For an odd index k=2h+1 the two relevant positive expansions are

    W_k(6u+1)=sum_(l=0)^h binom(k,2l+1)(3u)^l(3u+1)^(h-l),
    V_k(2cv-1)=sum_(l=0)^h binom(k,2l+1)(cv)^l(cv-1)^(h-l).

The constant terms have valuation v_p(k). For l>=1, the identity
binom(k,2l+1)=k binom(k-1,2l)/(2l+1) shows that the l-th term has
valuation at least v_p(k)+l v_p(endpoint)-v_p(2l+1), strictly greater
than v_p(k), since p>=5 and 5^l>2l+1. Thus there is a unique term of
least valuation. This proves (R), including indices divisible by p.

Taking valuations in (F) yields

    (r-s)v_p(g)=2(v_p(j)-v_p(J)).                   (R1)

If just one index equals 1, the other factor would be supported on g.
By (R) that factor would divide its index, whereas the positive binomial
formula gives W_j>j and V_J>J for indices >1 and the present x,y. This is
impossible. If both indices are 1, (F) gives r=s, hence r=s=1.
Thus every remaining solution has j,J>=5.

Write N=max(j,J), G=log g. If r!=s, (R1) gives

    N >= g^(|r-s|/2), hence |r-s|G <= 2 log N,       (R2)

and in particular N>=g because |r-s|>=2.

If r=s=1, equality of the positive factors and evaluation of their integer
polynomials at 1 and -1 give

    j = (-1)^((J-1)/2) J modulo 2g.

Here j!=J for j,J>1. For a=1, x>y and W_j(x)>V_j(y). For a>=2,
with h=(j-1)/2,

    V_j(y) >= (2y-1)^h >= (16g-3)^h
             > (12g+3)^h >= W_j(x).

The outer bounds follow by induction from the U recurrence (or from the
positive expansions). Thus the nonzero integer j-(-1)^((J-1)/2)J is a
multiple of 2g, which again gives N>=g. Set |r-s|=0 in (R2) in this case.

## The first, coarse bound on the indices

Define positive quadratic units

    alpha=x+sqrt(x^2-1), beta=y+sqrt(y^2-1),
    H=a+(r+s)G+6, h=log H.

One has g>=5, H>10, G>1, and

    12g^s < alpha < 13g^s,
    3cg^r < beta < 4cg^r.

Equation (F) is the equality

    (alpha^j+alpha^(-j)-2)/12
      = (beta^J+beta^(-J)+2)/(4c).

Taking square roots in the original conics, or rearranging this expression,
gives the nonzero positive form

    0 < L=j log alpha-J log beta+log(c/3)
          < K beta^(-J),  K=2(c/3+1)<2c.           (L)

Explicitly put u=alpha^j, v=beta^J, rho=c/3 and q=1/v.
The displayed equality gives rho(u+u^(-1)-2)=v+v^(-1)+2.
Thus lambda=rho*u/v has
sqrt(lambda)=(1+v^(-1))/(1-u^(-1))>1 and
lambda+rho^2 q^2/lambda=1+q^2+2(1+rho)q. It follows that
1<lambda<1+2(1+rho)q+q^2<exp(2(1+rho)q), proving (L).

Here L<1, since beta>3cg^r and J>=1. Both logarithms of units are less
than H and greater than 1. Their absolute logarithmic heights are half
their positive logarithms. In the real field Q(alpha,beta), degree <=4,
Matveev Corollary 2.3 may therefore use height parameters

    2H, 2H, 4(a+2).

The coefficient parameter is B*=N. The corollary's C_1(3)<=2^38 and
log(4e)<3 give

    log L > -10^15 H^2(a+2)(1+log N),              (M1)

since 768*2^38<10^15. This remains valid when the field has degree below 4,
by taking the larger admissible height parameters and constants.

Combining (L),(M1), log K<a+1<H, and a+2<H gives

    J log beta < 2*10^15 H^3(1+log N).

Also j log alpha=J log beta-log(c/3)+L, with
abs(log(c/3))<a+2<H. Consequently

    N < 3*10^15 H^3(1+log N).                     (I1)

The elementary implication z<K(1+log z), K>=1, implies
log z<2 log(2K): at z=(2K)^2 the ratio z/(1+log z) exceeds K,
and that ratio increases for z>1. Thus (I1) gives

    log N < 80+6h,
    N < 10^18 H^3(1+h).                           (I2)

## A rational three-logarithm form controls both core exponents

Write

    log alpha=sG+log12+e_alpha,
    log beta=rG+(a+2)log2-e_beta.

The elementary unit bounds sharpen to

    0<e_alpha<1/(6g^s),
    0<e_beta<1/(cg^r).

For the second inequality use beta>4cg^r-3 and
-log(1-z)<z/(1-z), with z=3/(4cg^r). Since J>=2, (L) also gives
L<1/(cg^r). Therefore

    L0=(sj-rJ)log g+(2j-(a+2)J+a)log2+(j-1)log3
       =L-j e_alpha-J e_beta

satisfies

    |L0| < 3N exp(-min(sG,a log2+rG)).             (E0)

Crucially L0!=0. If it vanished, the rational number
g^(sj-rJ) 2^(2j-(a+2)J+a) 3^(j-1) would equal 1. Its 3-adic
valuation is j-1>0 because g is an integer prime to 3. This is the
nondegeneracy input absent at the base point.

Apply Matveev over Q to g,2,3 with height parameters G,1,2.
The absolute coefficients are at most 2HN, so by (I2)

    log(e B*) < 82+7h < 100(1+h).

As 2*2^38<10^12, this gives

    log|L0| > -10^14(G+1)(1+h).

Combining with (E0),(I2) and log3<2 gives

    min(sG,a log2+rG) < 10^15(G+1)(1+h).

The left side is at least min(r,s)G. Add (R2) and use (I2):

    (r+s)G < 3*10^15(G+1)(1+h).                   (P)

This is the step that controls large r,s; neither exponent has been
treated as a fixed parameter.

## A quadratic four-logarithm form controls the dyadic exponent

Retain alpha exactly and expand only beta:

    L1=j log alpha-rJ log g+(a-(a+2)J)log2-log3
       =L-J e_beta.

Then

    |L1| < 2N exp(-a log2-rG).                    (E1)

The form cannot vanish: alpha^j would be a positive rational number.
Taking its quadratic norm would force that rational number to be 1,
contrary to alpha>1 and j>0.

Apply Matveev in Q(alpha), of degree 2, with n=4 and height parameters

    sG+3, 2G, 2, 3.

The coefficients are again bounded by 2HN. Since C_1(4)<=2^44,
log(2e)<2 and 96*2^44<10^16, one obtains

    log|L1| > -10^18(sG+3)(G+1)(1+h).

Combining with (E1),(I2), and log2>1/2 gives the safe bound

    a < 2*10^19(sG+3)(G+1)(1+h).

By (P), sG+3<4*10^15(G+1)(1+h). Consequently

    H < 10^37(G+1)^2(1+log H)^2.                  (H)

For log H>=20, (1+log H)^2 < sqrt(H): it holds at 20 because
21^2<2^10<e^10, and the logarithm of the ratio decreases thereafter.
For log H<20 the following bound holds trivially. Thus (H) implies

    H < 10^74(G+1)^4.

Finally N>=g and (I2) yield

    G < 80+6 log H < 1412+24 log(G+1).

This is impossible for G>=2000. At G=2000 its right side is less than
1412+24*8=1604 (e^8>(8/3)^8>2001), and the difference between the
left and right sides is increasing thereafter. Hence G<2000. Then
H<10^74*2001^4<10^88<10^90, so a,r+s<10^90. Inserting H<10^90
in (I2) gives N<10^291. This proves (B).

## Checks, controls and exact remaining work

The executable evidence at
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the junction-constraint checks]]
recomputes the integer constant inequalities, the dyadic identities, a
genuine half-proper full-index junction and literal control rows. The proof
above is analytic and does not infer its unbounded conclusion from these
finite checks.

The theorem uses the integer g, its prime-to-3 condition, dyadic c, positive
units, and proper indices at the stated places. It does not by itself use
periodicity or distinguish positive unit 3 from every other affine map.
In particular every row in the requested 3x-1 and 5x+1 control cycles has
full index 1, so the form L0 degenerates in the base regime. The unit-3
rational cycles lack the positive ordinary-integer junction hypothesis;
their offset clearings change the norm-one equations. No control cycle is
excluded by this bound.

This does not classify the finite set, which is far beyond enumeration here.
It supplies a genuinely uniform finite parameter ceiling for the admissible
proportional equality, closing the unbounded-a and unbounded-r,s
cases of effective finiteness. A sharper integral separation theorem is
still needed to empty it. Source forcing remains a separate open implication.
