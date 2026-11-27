---
name: theory/models_computation/fixed_source_rigidity/L11293_integral_contact_transitions/_proof
title: Integral contact transitions and their full original price
desc: "An explicit first frame, exact transition saturation, and a full-price counterexample to orderwise contraction."
tags: []
sources: []
created: 2026-10-29T09:53:20Z
updated: 2026-10-31T21:28:12Z
---

# Integral contact transitions and their full original price

Put beta=q/p and c=p-q. Fix a shift s of one integral path

    q*y_(j+1)=p*y_j+c*e_j, e_j in {0,1}.

Here q is a power of two, p>q is odd, and y_s>0. In this proof the word
is reindexed locally: e_j means the original e_(s+j). The original source
and every endpoint stay fixed. Let

    L_d={(A,P) in Z[X]^2: deg A,deg P<=d,
          A*E_(2d)-P=0 mod X^(2d)},
    E_m=sum_(j<m) e_j X^j.

The saturated rank-two and evaluation assertions at odd digit Hankel orders
are those of
[[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|L11287]].
We write S_d for a matrix whose rows form an integral basis of L_d; its
determinant is kappa_d X^(2d), with kappa_d odd.

## An integral first frame

Let t>=1 be the least index with e_t=1, and assume the word extends through
2t-1. Define

    F(X)=sum_(j=0)^(t-1) e_(t+j) X^j,
    B(X)=F(X)^(-1) mod X^t, deg B<t.

F(0)=1, so B is integral. The two rows

    R0=(B,e0*B+X^t),
    R1=(X^t,e0*X^t)

have contact 2t and determinant -X^(2t). For any (A,P) in L_D, D>=t, set

    v=(P-e0*A)/X^t,
    w=(A-B*v)/X^t.                                      (1)

The first division is exact because E_(2D)-e0 is divisible by X^t.
Contact implies v=F*A modulo X^t; multiplying by B proves the second
division exact. Both quotients are integral and have degree at most D-t.
Consequently (A,P)=v R0+w R1. At D=t this also proves that R0,R1 form
the entire integral lattice basis, rather than a sublattice.

The first nonzero leading digit Hankel determinant is at order t: earlier
matrices have a zero first row, and the order-t matrix has unit
anti-diagonal and zeros before it. Its determinant is therefore +/-1.
The coefficients b_j of B satisfy

    b0=1, b_j=-sum_(i=1)^j e_(t+i)*b_(j-i),
    |b_j|<=2^(j-1) for j>=1.                            (2)

The last bound follows by summing the preceding bounds. On a hypothetical
infinite positive ordinary path, t exists at every fixed shift. When p<2q,
as at the three native ratios, the
[[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|ordinary-source order bound]]
gives t<=bitlen(y0)+s+1.

Apply (1) to the two rows of any later saturated S_D. It gives an integral
matrix U_D of degree at most h=D-t with

    S_D=U_D S_t, det U_D=-kappa_D X^(2h).                (3)

In particular all accumulated transition coefficients from this first
frame are integral, even when intermediate contact bases have nonunit odd
indices. More generally, the transition from S_d to S_D is

    U_(d,D)=S_D adj(S_d)/(kappa_d X^(2d)).               (4)

Cross-determinants have contact 2d, so (4) is polynomial of degree at most
D-d and its coefficient denominators divide kappa_d. Products of successive
transitions equal (4); multiplying every intermediate denominator would
overcharge this exact identity.

## Evaluation at the same source

For a row (A,P) at order d put

    alpha=p^(d+1) A(beta), eta=c*p^d P(beta),
    k=(alpha*y_s+eta)/q^(2d).

These are integers. For the first frame let I_t have rows (alpha_i,k_i).
Its determinant is -pc. Thus g=gcd(k0,k1) is positive, odd, and divides pc;
in particular gcd(k0,k1,q)=1.

Define T_D=p^h U_D(beta). It is integral by (3), and evaluation gives

    I_D=T_D I_t diag(1,q^(-2h)),
    T_D*(k0,k1)^T=q^(2h)*(k_(D,0),k_(D,1))^T,
    det T_D=-kappa_D q^(2h).                            (5)

This retains the entire q-adic precision, not just the parity discrepancy.
The same fixed initial quotient vector k appears at every D.

The homomorphism z -> z dot k modulo q^(2h) is onto. Hence

    Gamma_h={z in Z^2:z dot k=0 mod q^(2h)}

has index q^(2h) in Z^2. The row lattice of T_D is contained in Gamma_h
by (5), and its index there is exactly |kappa_D|. Since this index is odd,
Gamma_h is the odd saturation of that row lattice. This determines the
evaluated image, not the coefficient cost of its polynomial preimages.

For example Gamma_h always contains the fixed zero direction
(k1/g,-k0/g). Every vector z in Gamma_h with z dot k nonzero satisfies

    ||z||_1 >= g*q^(2h)/max(|k0|,|k1|).                 (6)

Thus a small vector supplied by a determinant argument may lie in the
zero-value direction. A useful lift must still be selected and priced.

For completeness, an explicit sufficient metric condition is available.
Let H_beta(P)=sum_i |P_i| beta^i and

    M_beta(U)=max_i sum_j H_beta(U_ij).

At least one component of the right side of (5) is nonzero, since I_D is
invertible. Consequently

    p^h M_beta(U_D) (|k0|+|k1|) >= g*q^(2h).            (7)

A cofinal upper bound M_beta(U_D)<=C rho^h with fixed C and
rho<q^2/p would therefore exclude the hypothetical source. Such an upper
bound is not proved. It is a stronger sufficient condition on integral
frames, rather than an automatic consequence of their odd saturation or a
replacement for the fully paid quotient problem.

## Full original-coordinate lift

Let y0=(aN+b)/H be one of the three native charts, and retain
C_s=q^s y_s-p^s y0. For each order d the complete original image is

    a_o=a*p^s*alpha,
    b_o=alpha*(p^s*b+H*C_s)+eta*H*q^s,
    a_o*N+b_o=H*q^(s+2d)*k.

Put K_d=(s+2d)v2(q)+v2(H). If J_t has rows
(a*p^s*alpha_i,odd(H)*k_i), its determinant is odd. The polynomial row with
original coordinates (slope,value/2^K_D)=(u,v) is exactly

    R_D(u,v)=(u,q^(2h)*v) J_t^(-1) T_D^(-1) U_D S_t.   (8)

Formula (5) verifies (8), including the full shift bank through the original
image. For coprime odd u,v, the coefficient denominator in (8) is odd.
Clearing its least denominator and dividing the entire affine content gives
the primitive original pair (u,2^K_D*v-Nu), as in
[[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|L11288]].
The exact price is

    H*q^s*p^D [p*y_s H_beta(A)+c H_beta(P)],             (9)

where (A,P) is the rational row (8). No index in (5) bounds (9) by itself.

## A small counterexample to paid contraction

Take p=9,q=8 and one original N=7361771, so y0=(N+5)/2=3680888.
Its eight digits are 01001010 and its states are

    3680888,4140999,4658624,5240952,5896071,
    6633080,7462215,8394992,9444366.

Every displayed step satisfies 8*y_(j+1)=9*y_j+e_j. Orders 3 and 4 are
successive odd orders, both with saturated basis determinant -X^(2d).
Choose bases

    S3: (X^2,X^3), (-1+X^3,-X);
    S4: (-X+X^3+X^4,-X^2+X^4), (-1+X^2,-X+X^3-X^4).

The integral transition has rows (X,X) and (1-X,1), and determinant X^2. The local
image matrices (alpha,k) and polynomial row bills B_d are

    I3=[[5184,72791],[-1953,-27423]], det I3=-9,
    B3=(19081723904,41111838720);
    I4=[[25848,5671],[-12393,-2719]], det I4=-9,
    B4=(481548500992,389088280576).

The physical price equals twice the rational polynomial bill. Any row
with integral original coordinates has basis coefficients m/9,n/9.
At order 3, odd slope forces n odd; integrality of k forces m=0 modulo 9,
and odd k then forces m even. The two basis rows have disjoint coefficient
supports, so the minimum is attained at m=0,n=-1. It is

    mu3=2*41111838720/9=9135964160.

At order 4, odd slope again forces n odd and odd k forces m even.
Integrality of k gives m-n=0 modulo 9. Hence |m|+|n|>=9.
The only overlapping coefficient is P's X^4 coefficient, with opposite
signs. Therefore

    B4(x R0+y R1)
      >=(B4(R0)-2*8^4)|x|+B4(R1)|y|
      >=B4(R1)(|x|+|y|).

The bound is attained at m=0,n=9, giving

    mu4=2*389088280576=778176561152,
    mu4/(8^2*mu3)=742127/557615>1.

The primitive polynomial for the first minimum is (1-X^3,X), with entire
original affine content 9 and primitive pair (217,1229), of valuation 19.
The second is (-1+X^2,-X+X^3-X^4), with content 1 and primitive pair
(-12393,-72605), of valuation 25. Thus the increased normalized price
retains every odd refund; dropping that content would miss the obstruction.
This finite example disproves contraction at every odd order. It does not
disprove a bound after grouping transitions or a conditional eventual bound.

Fixing the old primitive slope is also expensive in this example. In the
order-4 basis the original coordinates (u,v) have polynomial coefficients

    x=(2719u-12393v)/9, y=(5671u-25848v)/9.

At u=217 the full norm is a convex piecewise-linear function of v. Checking
the odd neighbors of each coefficient zero gives its exact minimum over
odd v at v=47, with price 2170040827772928. Both coordinates are coprime,
and the coefficient clearing and full affine refund are 9. Its ratio to
mu4 is 2069512203/742127. Transporting both old coordinates (217,3047)
costs 10681152857571459072, with the same complete refund. These exact
checks are retained in the counterexample evidence. They refute a cheap
update that preserves the old slope in this finite example; they do not
refute an eventual estimate that chooses both coordinates again.

## Controls and limits

The first-frame identities are algebraic. They also hold on the genuine
infinite positive binary p=3,q=2 paths; (7) forces sufficient transfer growth
there. Its threshold q^2/p is 4/3, compared with 64/9, 16384/243 and
4194304/2187 at the native ratios. Merely naming those different thresholds
does not establish an upper bound below the native ones.

The signed fixed words for y=0,-1 have no cofinal odd orders. The specified
3x-1 cycles through 5 and 17 share the positive ratios 9/8 and 2187/2048
but have the wrong carry sign and positive-source chart for (5). The 5x+1
cycles through 13 and 17 have full ratio 125/128, outside p>q. None is
excluded by this theorem. No arbitrary hypothetical forbidden orbit has
been shown to generate a priced row in these three constant-ratio languages.
