---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/center_retuning
title: "Joint center retuning and its affordable allocation gap"
desc: "Positive native admission bounds two retunings and makes each fixed-count allocation unique; selection across total even work remains open."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# Joint center retuning and its affordable allocation gap

***

Use the two ordinary originals, R, N and the native entry
B=(2^(N+7)-209)/81 defined in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the source and original-price account]].
They satisfy 2R<B<2^(N+1), R>91. Inverse words are read in written
order with E(H)=2H-1 and O(H)=2H/3, requiring the full divisor.
This is an author-recorded analysis of one candidate merger language;
its full larger-c selection problem remains open.

## The amplified constant and positive admission bound

Let C_A=EOO, h_A=-4, (ell_A,p_A)=(3,2), and
C_B=EEEOOOEOOOO, h_B=-16, (ell_B,p_B)=(11,7). Take either center at
each of two stages, including the two equal-center choices. At the same
B=O^4 E(H0), set

    A0=2^b(B-1)+1,
    X=h1+a(A0-h1),                 a=rho1^k,
    Y=2^c(X-1)+1,
    Z=h2+d(Y-h2),                  d=rho2^l,
    Q=t Z,                        t=(2/3)^r,
    S=b+c, Kc=k+l, sigma=2^S*a*d*t,
    b,r>=0, c>=1, k,l>=1.

The full inverse word at H0 is O^4 E^(b+1) C1^k E^c C2^l O^r.
Its exact endpoint is

    Q=sigma(B-1)+t[h2+d(1-h2)]
        -t*d*(1-h1)*(1-a)*2^c.                    (11)

The last term is amplified by the inner E run. The convex-constant
argument for c=0 does not apply to it.

Native first-cycle admission instead gives

    A0-h1=3^(p1*k)*m1,       m1 a positive ordinary integer,
    X-h1=2^(ell1*k)*m1,
    (X-1)/(X-h1)>=1-(1-h1)/2^(ell1*k)>=3/8.

Consequently

    Q > (3/8)*sigma*(B-1)+h2.

If sigma>=2, then Q>(3/4)(B-1)-16>R, since B>2R and R>91.
Thus every payer has sigma<2. Because rho_i>1/2,
sigma>2^(S-Kc-r), and therefore

    S<=Kc+r.                                       (12)

This argument uses a nonzero positive admission integer, not a generic
3-adic lift. It does not consume the earlier single-center exclusion.

There is also a global finite bound on both retunings together. Native
admission and X<A0 imply

    3^(p1*k) <= A0-h1 < 2^(N+b+2),
    3^(p2*l) <= Y-h2 < 2^(N+S+2).                  (13)

Writing Z=h2+2^(ell2*l)*m2 shows that its binary valuation is exactly
v=v2(h2), which is 2 or 4. Payment forces r<=N-v-1. The elementary
inequalities rho_i^5>1/2 and (2/3)^5>1/8 give

    sigma^5>2^(5S-Kc-3r).

For different centers, (13) and 3^2>2^3 give
Kc<(3/7)(N+S+2). Combining these inequalities with sigma<2 yields

    32S < 24N-21v+20, hence S<3N/4.                (14)

For equal centers, the weaker Kc<=N+S+1 gives
4S<4N+3-3v. In particular S<=N-1 at h2=-4 and S<=N-3 at h2=-16.
All four cases therefore satisfy the looser S<2N used in the executable
cutoffs. The stronger bounds are not needed to certify those calculations.

Optionally using the direct single-center result, X>R on
the two specified originals, improves the lower bound to

    Q>h2+sigma(B-1)(R-1)/(R-h1).

For sigma>=1 this is above R, since
(2R-1)(R-1)-(R+16)^2=R^2-35R-255>0. Thus sigma<1 and S<Kc+r.
The finite certificates use only the self-contained weaker (12).

## Joint native selection and the open outer parameter

Put u_i=2^(ell_i*k_i), d_i=3^(p_i*k_i), beta_i=(u_i-d_i)h_i,
where k_1=k and k_2=l. Let

    A1=(1-h1)(d1-u1), M=p1*k+p2*l+r,
    G=u1*u2*(B-1)*2^S-u2*A1*2^c+d1*(u2-beta2).

Here A1 is a positive ternary unit, and

    Q=2^r G/3^M,
    native iff 3^M divides G,
    canonical iff v3(G)=M.                         (15)

The complete divisor implies all earlier O divisors. Positivity follows
from the native path, and its final cycle ensures evenness. The full
original price, including the amplified constant, is

    81*3^M*D*(R-Q)=2^N L+J,
    L=81*3^M*2^36-D*2^(S+r+7)*u1*u2,
    J=81*3^M*(D-C0)+D*2^r[
        290*u1*u2*2^S+81*u2*A1*2^c-81*d1*(u2-beta2)]. (16)

The literal clocks at H0 are 34 and
5+S+ell1*k+ell2*l+r. They are not replaced by a comparison at X or Y.

At fixed S,k,l,r, (15) is the single unit-log equation

    2^c=[u1*(B-1)*2^S+d1*(u2-beta2)/u2]/A1
              modulo 3^M.                         (17)

It has one exponent class modulo P=2*3^(M-1). Moving Delta E letters
from before C1 to after it, while keeping S fixed, changes the endpoint by

    -t*d*(1-h1)*(1-a)*2^c*(2^Delta-1).

The move preserves full native integrality if and only if P divides Delta.
Every other numerator factor is a ternary unit. Since a payer has
S<=Kc+r<P, there is at most one affordable allocation of the E letters at
these fixed counts. A price-improving integral exchange between two such
allocations therefore cannot supply the desired repair. This is an exact
obstruction to that exchange, not a failure of a finite search.

Uniqueness is not existence. At fixed S,k, the direct second-cycle target

    [u1*(B-1)*2^S+d1*(1-h2)]/A1

is independent of l modulo 3^(p1*k+p2*l). At fixed S,k,l, (17) is
independent of r as its modulus grows. These give nested monotone least-c
cutoffs. Ordinary positivity prevents a fixed affordable c persisting
forever: it would force the positive Y to equal h2<0, or the endpoint to
equal zero. Similarly, the first-cycle least-b lift bounds k at fixed S.
Thus there is a finite exact decision procedure after bounding S by (14),
but its outer range is still of astronomical size.

A shortcut of carrying a least-c cutoff monotonically across S
is false. At the unchanged j*, k=l=1, C_A then C_B, r=0, the least
representative is c=4624 at S=1 and c=2453 at S=2. These are exact roots
modulo 3^9. They are both unpaid; the point is the failure of the proposed
monotonicity, not a new payer. A source-conditioned rule selecting small roots across S, or changing
k,l while preserving the original price, remains unproved. This is the precise remaining joint-selection gap.

## Complete minimal-retuning test

The two first inner choices have a concrete reason for testing them.
Both centered words start with an odd number of E letters before O.
If X=0 modulo 3, the least positive E run putting its input in the next
cycle's required class is c=1; if X=2 modulo 3, it is c=2. At X=1 no
E run can supply that next class. Higher choices remain possible and are
not identified with the minimal choices.

The low-carry overlap c=2 in the mixed order C_A,C_B is especially sharp:

    Y-h2=2^c*u1*m1+17-5*2^c=4*u1*m1-3.

Admission through C_B^l forces v3(m1)=1, followed by
4*u1*(m1/3)=1 modulo 3^(7l-1). This retains the original cofactor;
the carry -3 is not free reserve.

For each c=1,2 the exact finite test covers ALL b,r>=0,k,l>=1,
for both different-center orders and both equal-center orders, separately
on j* and j25. The bound S<2N reduces the unbounded entrance exponent.
The first least-b target is (h1-1)/(B-1). At fixed k,c the next target is

    [h1-1+((h2-1)2^(-c)-(h1-1))*d1/u1]/(B-1),

independent of l modulo 3^(p1*k+p2*l). At fixed k,l,c the final target
is (beta/u-1)/(B-1), where (u,beta,d) describe C1^k E^c C2^l; it is
independent of r modulo 3^(p1*k+p2*l+r). Each least representative is
monotone along that lift. Once it reaches 2N, all subsequent parameters
in that lift fail. Before the cut, every representative satisfying
b+c<=k+l+r is explicitly considered.

There are 14,586 innermost cutoff certificates and **zero representatives
in this necessary price range**. Thus the tested minimal positive
retunings cannot pay either original, even with unbounded cycle repeats,
entrance E exponent and final O normalization. This conclusion includes
all higher representatives of b, not only the least one. It does not
exclude c>=3 or an arbitrary inverse word.

The exact finite driver is `evidence/native_templates/util/inner_retuning.py`.
It reconstructs the modular source and cutoffs without reading cached
success. Direct ternary-digit lifting uses
4^(3^i)=1+3^(i+1) modulo3^(i+2); values beyond an early cutoff are
certified lower bounds rather than falsely reported exact representatives.

## Scope and controls

The complete exclusion for c=1,2 is part of
[[theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_index|L12340, whose larger-c complement stays open]].
The bounds and identities above retain an amplified negative constant;
dropping it would invalidate the conclusion. The proof uses the positive
ordinary integer m1. In the 3x-1 control the two words fix positive shifted
centers 6 and 18, and the corresponding admission integer can be zero.
The nonzero size bound then fails, consistently with the control cycles.
The 5x+1 inverse divisor and its positive cycle centers are different too.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|shared evidence checks the identities on positive native fixtures, the nonmonotone root example and full control cycles]].
Synthetic positive B fixtures check formulas only; they are never
substituted for either original in the exclusion certificates. All these
results have author standing. The full merger supplier remains open in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the complete target sketch]].
