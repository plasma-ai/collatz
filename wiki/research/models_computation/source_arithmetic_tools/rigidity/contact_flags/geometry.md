---
name: research/models_computation/source_arithmetic_tools/rigidity/contact_flags/geometry
title: "Band-normalized contact geometry"
desc: "Exact finite residual projection, the vacuous affordable-scale angle threshold, qualified covering recursion and the remaining useful-image obstruction."
tags: []
sources: []
created: 2026-10-30T07:06:38Z
updated: 2026-10-30T07:06:38Z
---

# Band-normalized contact geometry

***

Let p>q, c=p-q, rho=p/q and beta=q/p. A positive ordinary path
satisfies q*y_(i+1)=p*y_i+c*e_i with e_i in {0,1}. At a fixed shift m
put N=R+1, H=(e_(m+r+i)) for r<=R and i<k, L=ker_Z H^t, and

    Phi(lambda)=sum_(r=0)^R lambda_r*y_(m+r),
    w_r=p^r*q^(R-r),  alpha(lambda)=lambda.w.

All covolumes and covering radii use the Euclidean norm in the relevant
real span. The original physical chart and its native guards remain part
of any application. These identities alone require no source change.

## Finite residual projection

Extend a finite binary word arbitrarily beyond its full contact horizon,
and define

    t_j=(c/p) sum_(i>=0) beta^i*e_(j+i),  0<=t_j<=1,
    theta=y_m+t_m,
    y_(m+r)=theta*rho^r-t_(m+r).

The last equality telescopes the actual finite recurrence. An all-zero
extension makes the definitions finite; an infinite ordinary path gives
the same identity with its actual tail. Write epsilon_r=-t_(m+r) and
kappa=theta/q^R. Then y=kappa*w+epsilon and

    c sum_(i<k) beta^i*e_(m+r+i)
        =p[beta^k*epsilon_(r+k)-epsilon_r].

Projection onto V=span_R L kills the left side. Therefore

    P_V epsilon=beta^k P_V(epsilon_(r+k))_(r=0)^R,
    ||P_V epsilon||_2<=beta^k sqrt(N),
    area(P_V y,P_V w)<=beta^k sqrt(N)||P_V w||_2.        (1)

This finite identity is the residual structure already used in
[[theory/models_computation/fixed_source_rigidity/L11308_source_zero_quotient_geometry/_index|the source-zero quotient geometry]]. It does not distinguish one ordinary infinite source from all finite positive lifts. The [[theory/models_computation/fixed_source_rigidity/L11285_strict_corridor_dictionary/_index|strict-band dictionary]] additionally uses the same ordinary source and excludes constant tails by integrality and positivity.

## The affordable-scale angle threshold

Assume Phi(L) is nonzero and let I=gcd Phi(L)>0. The separation of
consecutive Phi layers is

    d_Phi=I/||P_V y||_2.

Contact propagation and the integral endpoint give I>=q^k. Positivity
gives y_(m+r)<=theta*rho^r, hence

    ||y||_2<=theta*rho^R/sqrt(1-beta^2),
    d_Phi>=sqrt(1-beta^2)*q^k/(theta*rho^R).             (2)

For fixed C,theta and the intended rate U_N=C*2^(5N/4), take
k=floor(N/2), R=N-1. Then

    log2(d_Phi/U_N)>=eta*N-O_(theta,C,p,q)(1),
    eta=(3/2)log2(q)-log2(p)-5/4
       =(1/4)log2(q^6/(32*p^4)).                       (3)

The exponent is positive at each native ratio 9/8,243/128,2187/2048.
Thus d_Phi eventually exceeds U_N under a hypothetical infinite path.
This is the existing native integer-price implication, not an upper
estimate on a useful row.

A useful-minimum lower bound can yield an angle alternative with threshold

    [sqrt(2)*I/U_N+2*sqrt(N)*beta^k]/(kappa*||w||_2).

But kappa*||w||_2<=theta*rho^R/sqrt(1-beta^2), so this threshold is at
least a positive fixed constant times 2^(eta*N). It eventually exceeds
one. An upper bound on the sine by this quantity is automatic. It does
not force exceptional approximation of the geometric vector by the digit
columns at the required scale. Requiring the opposite bound would
already contradict the integer floor; no more tractable angle supplier
has been obtained.

The inequality is valid; its use as a nontrivial approximation constraint
at this scale fails. This observation neither refutes the conditional
useful-height supplier nor assumes that an infinite native path exists.

## Covering recursion with its full cost

Let A=L intersect ker Phi. Choose lambda_0 with Phi(lambda_0)=I.
Its component normal to span A has length d_Phi. Translating its
tangential component by A gives

    useful_min_2(L)^2<=d_Phi^2+mu(A)^2.                 (4)

This bounds the useful minimum by using the particular image I. It is
not an equality or a statement that the useful minimum occurs there.

At a joint rank-two stage, let B=A intersect ker alpha and
g_A=gcd alpha(A)>0. The saturated split gives
B=(qX-p)Lprime, where Lprime is the next shortened contact lattice.
Rounding the projected alpha coordinate to its nearest lattice layer gives

    d_alpha=g_A/||P_span(A) w||_2,
    mu(A)^2<=d_alpha^2/4+mu(B)^2,
    mu(L)^2<=(d_Phi^2+d_alpha^2)/4+mu(B)^2,
    mu(B)<=(p+q)mu(Lprime).                            (5)

The last bound uses the operator norm of multiplication by qX-p. A
rank drop stops this two-functional recursion and leaves the complete
terminal covering radius. Odd normality alone does not force joint rank
two at every shortened stage; L11308 gives an explicit rank exception.

The bare factor 17^(N/4) at 9/8 lies below 2^(5N/4). This comparison
does not pay any layer spacing or the terminal radius. The exact
[finite covering calculations](finite_controls.md) retain those terms
and show how loose this route can be compared with free useful selection.
At the two larger native ratios even the corresponding worst-case
operator exponent exceeds 5N/4. None of these failures of an upper bound
is a lower bound on the optimal source-dependent useful row.

## Why the determinant product still stalls

For every real coefficient vector M, Parseval and
|q*exp(i*t)-p|>=c imply

    ||(qX-p)M||_2>=c||M||_2.

Thus a rank-d sublattice's volume is multiplied by at least c^d. Together
with the joint image index J=I*g_A and (1), the exact covolume relation
at level t gives the available lower factor

    det L_t/det L_(t+1)
      >=p^(k+t)*tau_(t+1)/(sqrt(N-t)||P_t w_t||_2),

where tau is the actual multiplication-volume factor and
w_t has top coefficient p^(R-t). Using only the unconditional upper
bound ||P_t w_t||_2<=C_(p,q)*p^(R-t) and the floor c^rank, the product
at generic deficiency N-k=2T has exponential part

    c^(T*(T-1))*p^(-T^2).

The omitted polynomial factors are unfavorable. Since c<p, this
available lower bound cannot force the determinant past Hadamard. This
does not upper-bound the true determinant. Replacing c^rank by p^rank
universally is invalid: the [native spectral controls](finite_controls.md)
give explicit smaller factors with positive sources and odd-normal parent
windows. A source-dependent cumulative gain would require another input.

## Reversing the flag and periodic controls

If an integral contact has alpha=0, primitive polynomial division gives
lambda=(qX-p)M with integral M. Put g_i=sum M_r*e_(m+r+i).
The contact equations imply q*g_(i+1)=p*g_i for i<k, and the actual
state recurrence gives Phi(lambda)=c*g_0. If Phi is nonzero, then

    q^k divides g_0,
    ||M||_1>=|g_0|>=q^k,
    ||lambda||_1>=c||M||_1>=c*q^k.                     (6)

The last inequality is the reverse triangle inequality for qXM-pM.
At the native half-order rate this rules out using such a row to meet
the desired raw integral coefficient bound. It does not apply to every
rational row after full affine content refund, nor to alpha-nonzero rows.

If two length-k digit factors at starts r and r+d agree within a window,
X^(r+d)-X^r is a contact. Positive states strictly increase, so its
Phi=y_(m+r+d)-y_(m+r)>0 and its coefficient norm is 2. The same-source
growth bound and q^k divisibility already rule out these repeated factors
at sufficiently large affordable half-order windows. This explains why
the periodic Paley barrier leaves the useful selector untouched. Two
nested periodic windows do not by themselves acquire a useful row outside
this already covered class; widely separated periods can leave the
smaller overlap too short to impose any additional comparison.

The surviving question is selection in the full augmented image body,
not a claim about all covering directions, a forced first value layer,
or every alpha-zero row. The [owning sketch](_index.md) retains that gap
and all original-source consumer obligations.
