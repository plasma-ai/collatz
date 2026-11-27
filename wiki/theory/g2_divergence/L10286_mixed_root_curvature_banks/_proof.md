---
name: theory/g2_divergence/L10286_mixed_root_curvature_banks/_proof
title: "Proof of the dyadic and mixed-root curvature banks"
desc: "All-level packet transport, finite product cancellation, arithmetic resolution fronts and the exact scope of the local controls."
tags: []
sources: []
created: 2026-10-28T06:54:34Z
updated: 2026-10-28T06:54:34Z
---

# Proof of the dyadic and mixed-root curvature banks

***

All measures are normalized Haar measures. C_m is root rotation average,
not inverse-root pushforward. In particular C_2 is idempotent; successive
dyadic levels mean C_(2^q), not repeated application of C_2.
Standing is author-recorded, with no independent examination.

## The dyadic packet ladder

The actual forcing gives Q_N=s L F_N=F_N+m_N-u^n. Group its successor
terms s^(t+1)u^(x_(t+1)) by residue r modulo2^q and predecessor parity.
Let A_r,B_r be the even and odd predecessor rows, respectively, and put

    Z=sum_r(|A_r|^2+|B_r|^2),
    R=2Re sum_r A_r conjugate(B_r),
    C_(2^q)|Q_N|^2=Z+R.

Define the separate joining and the source reinsertion by

    Delta=integral Phi(Z)-V_(q+1,N),
    Gamma=integral alpha(Z)R,
    K=integral B_Phi(Z,Z+R),
    J=integral[Phi(C_(2^q)|Q_N+u^n|^2)-Phi(C_(2^q)|Q_N|^2)].

The scalar identity Phi(z)-Phi(y)=alpha(y)(z-y)-B_Phi(y,z) gives

    Cflux_(q,N)=Delta+Gamma-K+J
                =V_(q,N+1)-V_(q+1,N).             (1)

Delta remains separate: the two predecessor classes have different
spatial dilations. All weights use the actual row densities. For q=B-1-N,
the right side telescopes from V_(B,0)=0 to V_(0,B), proving

    P_B=sum_(N<B)Cflux_(B-1-N,N).                   (2)

For the positive ternary map and odd initial n, split each successor row
into A1_r,A0_r,B_r by its actual halving chain. B comes from an odd
predecessor and is2 mod3. An odd number of subsequent halvings gives
A1, of residue1; a positive even number gives A0, of residue2.
Set

    S=sum_r(|A1_r|^2+|A0_r|^2+|B_r|^2),
    R10=2Re sum_r A1_r conjugate(A0_r),
    R0B=2Re sum_r A0_r conjugate(B_r),
    Z=S+R10,
    U=C_3 C_(2^q)|Q_N|^2=S+R0B.

Cube-root symmetry leaves S,R0B,U invariant and averages R10 to zero.
Thus, writing Gamma0B=integral alpha(S)R0B and the two actual
curvatures K0B=integral B_Phi(S,S+R0B), K10=integral B_Phi(S,S+R10),

    Psi=integral[Phi(U)-Phi(Z)]=Gamma0B-K0B+K10,
    D3=integral[Phi(U)-Phi(C_(2^q)|Q_N|^2)]>=0,
    Cflux=Delta+Gamma0B-K0B+K10-D3+J.              (3)

Here K10 is a cost, and Gamma0B has no imposed sign. For even initial
sources, (1)-(2) already retain the head. Alternatively remove their
one fixed finite initial even head and recompute all rows and weights.
The norm of the gradient of Phi(|z|^2) is less than1, so a head of L
monomials costs at most L once at the final outer potential. An interior
terminal polynomial or a new older background at each return is not
such a head.

## The resolved initial diagonal

For the positive orbit of T_(a,c), a>=3 odd, c=+1 or -1,

    max_(t<=k)x_t < (a/2)^k(n+1).

This follows by iterating x_(t+1)<=ax_t/2+1/2; its geometric error is
at most (a/2)^k-1. Let K_B be as in the statement. If N<K_B and
q=B-1-N, then the states through N+1 are less than2^q and distinct.
All their residue rows are singletons. The relevant densities are
constants N or N+1. Therefore Delta=Gamma=K=0 and
J=Phi(N+1)-Phi(N), proving

    P_B=Phi(K_B)+sum_(K_B<=N<B)Cflux_(B-1-N,N).     (4)

For a fixed n, K_B/B tends to log2/log a. This is a resolution front,
not a curvature sign. If the defining set is empty K_B=0 and the initial
sum is empty. Repeated-state cycles are not assigned the singleton
density N after their repetitions begin.

The original source9 at N=5,q=0 has V_(0,6)-V_(1,5)>1/30 by the
certificate below. Its cut6 is full pd, depth1 and strict-count.
Consequently even the complete local diagonal flux need not be
nonpositive. Neither (2) nor (4) asserts summability.

## The two-root likelihood bank

For an arbitrary integer sequence, root averaging gives

    C_m|F_N|^2=sum_(r mod m)|sum_(t<N,x_t=r mod m)s^t u^(x_t)|^2.

Use g,rho from the statement, and write
L_(q,r,N)=integral log g_(q,r,N). Then

    I_(q,r,N)=L_(q+1,r+1,N)-L_(q+1,r,N)
                          -L_(q,r+1,N)+L_(q,r,N)
              =integral log rho_(q,r,N).            (5)

At a cell, the adjacent operations are two- and three-root averages in
the compressed variable u^(2^q3^r). The four actual densities and all
their phases remain. There is no denominator commutation.

For z>0, differentiation and direct integration give

    h(z)=z-1-log z
         =(z-1)^2 integral_0^1 t/[1+t(z-1)]dt>=0,
    h(z)>=(z-1)^2/[2max(1,z)].                     (6)

Therefore T_(q,r,N):=-I_(q,r,N)=integral[h(rho)-(rho-1)]. The
second term has no fixed sign; the first keeps the actual rational
denominator 1+t(rho-1).

Let 2^Q and3^R exceed the spatial diameter of the prefix. Equal residues
then mean equal integer states, so all three resolved corners have
density Z_N(s). Summing (5) over q<Q,r<R gives

    sum I=M_N-L_infinity,N,
    M_N=L_infinity,N-Tcal_N.                       (7)

For q>=Q or r>=R, a cell is identically zero. Hence Tcal is a finite
sum at each cut, over one permanent index set. Padding an old resolved
edge costs exactly zero. With a rectangle resolving the entire prefix
through B, the exact time-window identity is

    Tcal_B-Tcal_A=L_infinity,B-L_infinity,A-(M_B-M_A). (8)

Every new cell beyond an old resolved edge has old value zero and its
new value remains in (8). Original forcing is retained by
F_B=F_A+sum_(A<=t<B)s^t u^(x_t), with each actual integer successor.
If all states are distinct, Z_N=N and L_infinity,N=log(N+1).
The identity is also valid for formal tapes, but does not make them
orbits or give a sign to their cells.

At B=2m the height bound gives

    max_(t<=B)x_t/a^m < (n+1)(a/4)^m.              (9)

For a=3 the right side eventually is less than1; both Q=B and R=m
resolve the prefix since3^m<2^B. The analogous construction with
roots2 and5 has factor5/4 in this sufficient estimate. Its nondecay
does not assert that any particular quinary grid fails to resolve.
Indeed finite source7 at B=62 resolves both axes in the evidence.
The ternary sufficient ratios at (n,B)=(27,62),(9,32) are respectively
4323713773987629/1152921504606846976 and215233605/2147483648.

## Two exact failures of simpler joint comparisons

For the non-orbit product tape1,3,4,6,
F=u(1+s u^2)(1+s^2 u^3). Set z=s u^2,w=s^2 u^3; the determinant-1
torus transformation preserves Haar measure. With A=|1+z|^2 and
B=|1+w|^2 the four densities are AB,2A,2B,4. Hence

    rho=5(1+AB)/[(1+2A)(1+2B)],
    integral(rho-1)=1/9.                           (10)

Indeed 1+2A=|2+z|^2 gives integrals of 1/(1+2A) and A/(1+2A)
both1/3 by a geometric series. The certificate proves I_log>1/50
and the analogous Phi rectangle>1/100. Generic concavity therefore
does not imply nonpositive mixed rectangles.

The fixed formal tape x_0,x_1,x_2=33,41,45 and x_t=4t+41 for t>=3
has depth1 at every time, so every time is full pd. Its states are
distinct, all parity counts are strictly odd, and x_t<34(3/2)^t.
Check this through t=3, then use x_(t+1)/x_t<3/2. Its first rectangle
at q=2,r=0 is (10) and has the same positive signs, by the covering
u to u^4. But T(33)=50, not41. Thus all shallow restrictions and
the height front do not supply the sign without exact forcing.

The stronger proposed linearization integral(rho-1)<=0 fails even
with forcing: original source9 at cut6, q=r=0, satisfies

    integral(rho-1)>1/200,
    I_log<-1/20,     I_Phi<-1/20.                  (11)

Its states are9,14,7,11,17,26 and terminal13. The nonlinear term
integral h(rho) exceeds the positive excess by more than1/20, so the
full expression (6) pays this cell. This finite sign is not a proof
of a cumulative bank bound.

## Persistent cell on the allowed fixed cycle

For source1 and N=2K,

    F_(2K)=u(1+s u)D_K(s^2),       a=|D_K(s^2)|^2,
    Z_(2K)=2a,
    rho_(0,0,2K)=1+[2a/(1+2a)]Re(su).

Every cell except (0,0) is zero. The excess integral is exactly zero.
For fixed s put t=2a/(1+2a)<1. The even terms of the logarithm series
give integral_u[-log(1+t Re(su))]>=t^2/4. On the set
|sin(K theta)|>=1/2, of normalized measure2/3, the identity
|D_K(e^(2i theta))|=|sin(K theta)/sin theta| gives a>=1/4 and t>=1/3.
Consequently

    T_(0,0,2K)>=1/54  for every K>=1.              (12)

Thus these unweighted cell values are not summable as a bounded
correction across successive returns. The bank differences in (8)
do telescope. This does not refute every possible time-weighted
amortization or a claim restricted to distinct-state sources.

The actual resolved boundary is integral log(1+2a), not log(2K+1).
Using 1+2a<=(|1-s^2|^2+8)/|1-s^2|^2 and the zero mean of
log|1-s^2|^2 gives L_infinity,2K<=log10. Similarly M_(2K)<=log18;
the norm of the gradient of log(1+|z|^2) is at most1, so one monomial
handles odd cuts. Positive cycles are therefore allowed by (7).

## Certificates and scope

The driver uses the rational phases, finite logarithm evaluation and
declared arithmetic model described in L4849's proof. No sampled sign
is a premise. Residue labels remain the original integer x_t even when
phase evaluation uses a Haar shear.

For six unit terms, in one-variable strips of width1/(8d), each
g has Re g>1/2 and |g|<43. Hence |rho-1|<10000, and the four-log
combination has modulus below24. For Phi use vector-valued row
polynomials: center the exponent interval, giving perturbation norms
at most2/5. The retained argument for |Phi|<50 applies with
Cauchy-Schwarz to the vector, so the four-Phi sum has modulus below200.
For E=1/(exp(L_s/(8d_s))-1)+1/(exp(L_u/(8d_u))-1), the respective
analytic errors are20000E,48E,400E.

The product uses grids512,1024 and degrees3,5. Source9 uses grids
1024,2048, degrees5,10 and sheared exponents8,10,0,1,4,10.
An additional10^-7 arithmetic allowance gives:

| Control | Mean excess | Mean log rectangle | Mean Phi rectangle |
| --- | ---: | ---: | ---: |
| Product | 1/9 | 0.034271537726 | 0.018926936360 |
| Source9 | 0.012294013060 | -0.078535882514 | -0.058138926553 |

The product errors are less than0.000011119,0.000000127,0.000000321;
the source9 errors are less than0.000000405,0.000000101,0.000000107.
For the arithmetic allowance, g lies in[1,37] on the real grid, each
density error is below1024*2^-52, product/division bounds give rho
error below3*10^-8, and at most21 explicit pairwise additions add less
than10^-10. The retained log and Phi evaluation errors are smaller.
Rational lower bounds on the exponentials give the certified intervals.

The local dyadic flux uses the same source9 shear with a512 by1024
rule. Two Phi integrands and two angular directions give error
400/(exp(64/5)-1)+10^-7<0.001105. Its measured mean0.0352025189172
therefore exceeds1/30. The complete source verifies the full-pd and
strict-count assertions.

Exact rational-field checks cover the specified original sources,
signed cycles, odd completions, powers of two and finite quinary data.
They check the actual residue densities and endpoints, the root-ratio
product telescope, and the dyadic scalar algebra with the rational
potential w(y)=y/(1+y). They do not numerically evaluate Phi in the
exact field; the Phi identity follows from its displayed scalar formula,
and its finite Haar signs have the separate certificates above.
The checks support the algebra but do not replace its all-parameter proof.
No identity, finite sign or resolution estimate here proves a permanent
source-dependent logarithmic mass bound.
