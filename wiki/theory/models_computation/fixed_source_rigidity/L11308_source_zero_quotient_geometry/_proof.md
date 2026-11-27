---
name: theory/models_computation/fixed_source_rigidity/L11308_source_zero_quotient_geometry/_proof
title: "L11308: source-zero quotient geometry \u2014 proof"
desc: "Saturated rational-root kernel, image area and the precise modulo-2 rank hypothesis."
tags: []
sources: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:00:00Z
---

# L11308: source-zero quotient geometry — proof

***

Use the notation of the statement and identify an integer row with its
coefficient polynomial Lambda(X). In this proof only, y=(y_m,...,y_(m+R))
and its head is y_m. Write rho=p/q, u_r=p^r q^(R-r), and N=R+1.

## Exact quotient and the missing rank condition

The equality is

    B=(qX-p)Lprime=A intersect ker alpha.

If alpha(Lambda)=0, Gauss's lemma for the primitive polynomial qX-p
gives an integer quotient M, Lambda=(qX-p)M. Write
g_i=sum M_r e_(m+r+i). Its k digit contacts give q g_(i+1)=p g_i.
The actual state value of Lambda is c g_0, by the recurrence. In A it
vanishes, so g_0=...=g_k=0. This is precisely M in Lprime. The same
identities give the converse. B is saturated in A, as the kernel of
the integer-valued homomorphism alpha.

Under the nonmembership conclusion of
[[theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_index|L11305]],
rank A=N-k-1. If additionally rank_Q H_(m,R-1,k+1)=k+1, then
rank B=N-k-2 and A/B has rank one. Odd normality alone does not
imply this additional rank.

For a counterexample take p/q=9/8,N=8,k=4 and the fifteen digits whose
only 1 has index 7. The ordinary source y0=23127994138624, physical
original n=46255988277243, realizes the whole word integrally. M is
the anti-identity and D=1. Its first four columns occupy the last four
rows; the first eight states are geometric. Thus A=B consists of
multiples of 8X-9 supported in degrees 0 through 3, has rank 3, and
alpha(A)=0. The shortened matrix has rank 4, not 5. Early coordinate
rows are already useful, but their full positive prices remain due.

## Image index and covolume

Assume the joint image has rank two. Put V=span_R L,
a0=proj_V y and b0=proj_V u. All gcds and covolumes below are positive.
An element of first image I exists by Bezout. Elements of first image
zero have second image exactly g_A Z. The joint image therefore has
a triangular integer basis of determinant I g_A, giving

    J=I g_A.

The Euclidean area expansion of the real map (Phi,alpha) on the
orthogonal complement of its kernel is

    E=sqrt(||a0||^2||b0||^2-<a0,b0>^2).

Its image lattice has area J and its saturated kernel is B. Splitting
off that kernel in a lattice basis gives

    det(B)/det(L)=E/J,
    ||proj_span(A) u||^2=E^2/||a0||^2.

Here det denotes Euclidean lattice covolume, not its square. The
normal separation between consecutive affine layers of A/B is

    delta=g_A/||proj_span(A) u||,
    det(A)=delta det(B)=det(L)||a0||/I.

These are exact identities, without an assumption that a displayed
spanning set is a primitive basis.

## Same-word source shear and the full carry

Two integer realizations of the same word through the full contact
horizon differ in their window states by y'=y+t u, t an integer.
Indeed the head difference is divisible by q^R since the difference
at the last window state is integral and p,q are coprime. The further
k integral endpoints force q^k dividing t. Native guards can restrict
t further. This induces the integral shear

    (Phi,alpha) -> (Phi+t alpha,alpha).

Consequently J and E^2 are unchanged. This is a calibration identity;
it does not change the source of the proposed exclusion argument.

Write C_r=q^r y_(m+r)-p^r y_m and v_r=C_r q^(R-r)/c. These v_r
are integers obtained from the entire local carry sum. Then

    q^R y=y_m u+c v,
    J=(c/q^R) gcd_{lambda,mu in L}
        |det((lambda.v,lambda.u),(mu.v,mu.u))|.

At Phi=0 the same identity gives c dividing y_m alpha, so g_A is
a multiple of c/gcd(c,y_m). This odd quantum supplies no binary bonus.
Returning to the physical original at a nonzero shift still requires
every earlier carry and the full affine gcd in
[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|the original pullback]].

For a positive head, extend the finite word arbitrarily in the real
chart and define t_r=(c/p) sum_(i>=0) beta^i e_(m+r+i), beta=q/p.
Then 0<=t_r<=1 and y_(m+r)=theta rho^r-t_r, theta=y_m+t_0>0.
Since A kills y and the first k digit columns,

    proj_span(A) u=(q^R beta^k/theta) proj_span(A)(t_(r+k))_(r=0)^R,
    ||proj_span(A) u||<=q^R beta^k sqrt(N)/theta,
    delta>=g_A theta/(q^R beta^k sqrt(N)).

Combining both covolume identities cancels back to E/J. It does not
leave a second independent head-source gain: E and J are invariant
under the exact shear above. A separate bound on a useful lift or a
covering radius might improve the real price; none is asserted here.

## Parity theorem

Assume rank_F2 H_(m,R-1,k+1)=k+1 and retain the endpoint
m+R+k+1. For lambda in L, contact propagation gives

    Phi(lambda)/q^k=p^(-k) sum lambda_r y_(m+r+k).

The left side is an ordinary integer. The right side is a 2-adic
identity with odd denominator. Reducing the state recurrence modulo
2 gives y_j=e_j modulo 2, including the last required digit. Hence

    Phi(lambda)/q^k = sum lambda_r e_(m+r+k) (mod 2),
    alpha(lambda)=lambda_R (mod 2).

H has full column rank modulo 2. Reduction of L onto ker_F2 H^t is
surjective: choose an odd pivot minor, solve the pivot coordinates
over Z_(2), then clear its odd determinant, preserving all residues.
On this kernel the two displayed functionals are independent. Indeed,
adjoining the last unit vector to [H|e_k] increases its rank to k+2
exactly when deleting the last row of [H|e_k] leaves rank k+1.
This is the stated shortened-rank hypothesis.

The image of (Phi/q^k,alpha) therefore has odd index in Z^2. In
particular the joint image has rank two, and

    v2(I)=k v2(q), v2(J)=k v2(q), v2(g_A)=0.

This proves the absence of an automatic extra binary conductor on
this branch at every source and every size. It does not bound a
useful representative's height.

Rational shortened rank cannot replace rank modulo 2. At p/q=9/8,
N=6,k=3, the word (0,1,1,1,0,1,0,0,0,0,0) has odd D_6. Its
ordinary native head y0=3741392440 has physical original n=7482784875.
The shortened matrix has rank 4 over Q, rank 3 over F2, and g_A=2.
The exact evidence verifies this and the rank-zero example above.
The raw image (Phi,alpha) here differs from the guarded physical
GE image; neither its odd index nor its normalization is transferred
to that consumer without the full guard and refund.
