---
name: theory/models_computation/L12889_finite_context_kernel_recovery/_proof
title: "Proof of L12889"
desc: "Pure-state elimination proves smooth recovery and the nonnegative-load rigidity lemma; localized repairs retain their conductor obligation."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# Proof of L12889

***

## Consistency equations

The P and Q blocks have (N,E,C) equal to (5,8,319) and
(7,11,3767), where C is their affine numerator. A state is a word of
length ell. An edge appends one letter, drops the first, and processes
the letter at the fixed index c of its length-(ell+1) context.

At a state cut put U=-Kx-rho. On each odd phase the desired recurrence
is 2^a U_next=3U-t, with integer t. Its offset recurrence is

    2^a rho_next=3rho+t-K.

Aggregating over a source block L gives exactly

    T_e=K C_L+2^E_L rho_next-3^N_L rho_prev.

For power loads t=2^d, digits at a shared state cut must agree. The
native condition is b_i=a_i-d_i+d_(i+1)>=1. These are hypotheses on a
code, not consequences of mere integer macro loads.

## Smooth coefficients at every window size

Let T_P,T_Q be the integer loads on the all-P and all-Q self-loops.
Their offsets satisfy

    rho_P=(T_P-319K)/13,
    rho_Q=(3767K-T_Q)/139.

Starting from the all-Q state, append P exactly ell times. The processed
source word is Q^h P^j, where h=ell-c and j=c. Define

    u=3^(5j), v=2^(8j), A=3^(7h), B=2^(11h).

The aggregate load T_path is an integer: it is formed from the integer
edge loads with integer powers of two and three as weights. Telescoping
the edge equations and substituting the two self-loops gives

    K=(139 v B T_P+13 u A T_Q-1807 T_path)/(93312 u B).

Here 93312=2^7*3^6=13*3767+139*319, so K belongs to Z[1/6].
In rho_P the apparent factor 13 cancels: modulo 13, v=u and
93312=139*319, whence K=T_P/319. In rho_Q the apparent factor 139
cancels: modulo 139, A=B and 93312=13*3767, whence
K=T_Q/3767. All denominators in these congruences are units modulo
the indicated prime. Thus both pure-state offsets are smooth.

Every state is reachable from the all-P state. Solving its incoming
edge equation for rho_next divides only by a power of two. Hence all
state offsets, and then all within-edge offsets, lie in Z[1/6].

The same argument holds on a larger full context graph containing P,Q:
the pure loops and connecting path still exist, and all other states
are reachable. For the single-exponent letters 1 and 3 the corresponding
determinant is -6, giving the analogous smooth-recovery statement on the
full {1,3,5} context graph. A selected support graph without these paths
does not automatically inherit the argument.

## Ordinary recovery and positive native closure

On one actual positive ordinary source, U=-Kx-rho belongs to Z[1/6].
Iterating its integer forcing around the period expresses U with
denominator dividing D=2^E-3^n. Since gcd(D,6)=1, U is integral.
If t_i=2^d_i and b_i>=1, put y_i=-U_i/2^d_i. The offset recurrence
gives 2^b_i y_(i+1)=3y_i+1. The periodic Green numerator of -U has
strictly positive weights and D>0, so every y_i is positive.

Each y_i has a possible dyadic denominator and also a denominator
dividing odd D, by the target's same-type fixed-point formula. Thus it
is integral. Positive b forces odd labels, and therefore exact native
valuations. The target retains n and E; E<2n rules out a terminal
presentation. Nothing in this argument bounds its complete maximum.

## Identity on both pure interiors forces identity everywhere

Assume d>=0 and both pure self-loop patterns have d=0. Set
lambda=K-1 and Gamma_e=T_e-C_L. Every Gamma_e is nonnegative, since
it is the positively weighted sum of 2^d-1 on the edge. The pure
offsets are rho_P=-319lambda/13 and rho_Q=3767lambda/139.
On the Q^hP^j path above, the aggregate excess load is

    -lambda * 3^(5j)*2^(11h)*93312/(13*139).

Its nonnegativity forces lambda<=0. The reverse pure-P to pure-Q path
gives a positive multiple of lambda and forces lambda>=0. Thus lambda
and both pure offsets vanish. Nonnegative-load transport from a pure
state gives every rho_s>=0; transport from that state back to a pure
state gives rho_s<=0. Hence all offsets and all excess loads vanish.
The positive weights then force every digit to be zero.

Nonzero pure-interior loads and signed differences from another code
are outside this rigidity statement. It does not prove that every
nonidentity code preserves or increases height.

## Kernel interfaces and localized repairs

For an ordinary source and any positive integer q, define
r_i=x_i mod q and U_i=(x_i-r_i)/q. Then U is integral and

    g_i=(3r_i+1-2^a_i r_(i+1))/q

is integer forcing. For q=2^alpha*3^beta, E>=alpha and n>=beta, the
residue is a local function of the exponent word:

    x_i=-sum_(S_j<alpha) 3^(-j-1)*2^S_j mod 2^alpha,
    x_i=sum_(k=1)^beta 3^(k-1)*2^(-a_(i-1)-...-a_(i-k)) mod 3^beta.

The first formula follows by solving forward and discarding the term
divisible by 2^E; the second follows by solving backward and discarding
the term divisible by 3^n. Inverses exist in their stated modulus.
Fixed smooth moduli consequently give finite-window codes; a
source-selected growing modulus need not be a fixed-window code.

For a primitive ordinary cycle, its odd labels are distinct. Sorting
them as x_1<...<x_n, the integer vectors floor(x_i/x_j), one for each
q=x_j, form a triangular matrix with diagonal 1. All positive integer
moduli therefore span Z^n. The primitive qualification is essential:
the repeated terminal presentation (2,2), with labels (1,1), yields
equal vector coordinates and does not span Z^2. This spanning result
supplies no power-digit or height selector.

Every same-type target word b corresponds to digits d, up to an additive
constant, by b_i=a_i-d_i+d_(i+1). The periodic kernel numerator is
2^d_0 c(b), so ordinary target recovery is exactly D|c(b). Rounding
representations certify this divisibility; they do not enlarge the set
of possible target cycles.

Two native ordinary periodic orbits sharing one odd label are the same
orbit, since the native successor is a function. Thus a correction
leaving even one source-orbit label unchanged cannot strictly lower
the complete maximum. Localizing the forcing instead produces the
nonlocal response

    V_0=(sum_i 3^(n-1-i)*2^S_i*h_i)/D.

An ordinary baseline requires this numerator to be divisible by D.
For a single digit change of magnitude r the extra condition is
D|(2^r-1), because the remaining factor is a unit modulo D. At a binary
baseline, positive native exponents allow only r=1, impossible for
D>1. On the coefficient-five ordinary source (33,83,13), word (1,5,1),
D=3 and a two-unit change gives (17,43,27), word (1,3,3), with complete
maxima 416 and 216. That allowed control descent uses 3|(2^2-1).
