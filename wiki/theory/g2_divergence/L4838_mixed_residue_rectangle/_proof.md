---
name: theory/g2_divergence/L4838_mixed_residue_rectangle/_proof
title: "Proof of L4838"
desc: "Author proof of L4838: Commuting spatial root averages yield exact signed covariance formulas, a finite residue rectangle and an endpoint cost independent of its number of cells."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Proof of L4838

## Root averages and exact coefficient forcing

Let P_r^(q) retain spatial exponents congruent to r modulo q. Orthogonality of the finite root characters gives

    C_q|Q|^2=sum_(r mod q)|P_r^(q)Q|^2,
    C_p C_q=C_lcm(p,q).

The second identity is a Fourier divisibility condition. In particular it is not C_(pq) when p and q share a factor. Write C_qY(s,u)=Z(s,u^q). The passage to 2q and aq corresponds to root averaging of orders two and a in this quotient coordinate, even when q already contains both primes.

For T_(a,c), c in {1,-1}, let b=(a+c)/2. The actual parity split is

    F_N=E_N(s,u^2)+u O_N(s,u^2),
    Q_N=s E_N(s,u)+s u^b O_N(s,u^a).

For q=a^m,m>=1, a residue r satisfies exactly

    P_r^(q)Q_N=P_r^(q)(sE_N)
      +1_(r=b mod a) s u^b
         [P_((r-b)/a)^(q/a)O_N](s,u^a).

The index (r-b)/a is taken modulo q/a. Squaring each packet retains its even/odd cross term. This identity applies T to the input monomials of any tape. Only on an actual history does it also satisfy Q_N=F_N+s^N u^(x_N)-u^n; the latter condition must not be dropped.

## The signed finite-fiber formulas

Fix a quotient phase and its 2a roots. Brackets denote normalized averaging on this fiber. Set

    f=1+lambda Z, p=1+lambda C_2 Z,
    q1=1+lambda C_a Z, d=1+lambda C_(2a)Z,
    A=p-d, B=q1-d, C=f-p-q1+d.

The Chinese remainder indexing gives two independent finite coordinates, of sizes two and a, conditional on the base phase. The functions A and B depend on different coordinates and have mean zero. Thus <AB>=0 and <C>=0. All four positive densities are at least one. Define

    R=f d/(p q1), alpha=<1/p>, beta=<1/q1>,
    P=(d alpha-1)(d beta-1),
    Gamma=d<C/(p q1)>, K=<R-1-log R>.

Jensen's inequality for the reciprocal gives d alpha>=1 and d beta>=1, while z-1-log z>=0 gives K>=0. Using finite-coordinate independence only for the factors depending on those coordinates,

    <R>=d alpha+d beta-d^2 alpha beta+d<C/(p q1)>
        =1-P+Gamma.

Consequently the logarithmic cell, averaged over this fiber, is exactly

    I_fiber=<log R>=Gamma-P-K.

The term Gamma remains signed. Also fd-pq1=dC-AB. Bringing the resolvent cell to a common denominator gives the separate exact formula

    J_fiber=<1/p+1/q1-1/f-1/d>
      =<(d^2 C-(d+f)AB)/(d f p q1)>.

Integrating the base phase gives I_ij and J_ij. Although J_ij=lambda times the lambda derivative of I_ij, an inequality cannot be differentiated to preserve its sign. Equivalently J is the difference between two nonnegative refinement gains, not one nonnegative gain.

## Whole rectangles and time-only corners

Sum the second difference over 0<=i<L and 0<=j<M. Cancellation of the interior rows and columns gives

    sum J_ij=W(1)+W(2^L a^M)-W(2^L)-W(a^M).

The same identity holds for I,H. If both terminal moduli exceed max y_t-min y_t, their averages retain exactly the zero spatial-frequency modes. Each of the last three densities is then

    D_N(s)=sum_y |sum_(t<N:y_t=y)s^(t+1)|^2.

If the exponents are distinct, D_N=N and W(1)=N/(N+1/lambda)+sum J_ij. A cycle generally has a nonconstant D_N(s); replacing it by N in that case is invalid.

Let Rect_A be contained in Rect_B, both large enough to resolve their corresponding prefixes. The signed payment P_N=-sum_Rect_N J_N satisfies

    P_B-P_A=-sum_Rect_A(J_B-J_A)-sum_(Rect_B minus Rect_A)J_B.

The new strip is a genuine boundary term. For example choose nondecreasing rectangle sizes from the width of all original states through N. The old density has zero cells in the new strip, whereas the new density need not.

## One endpoint correction

At a fixed phase, represent C_q|Q|^2 as the squared norm of the vector of values Q(s,zeta u)/sqrt(q). Its difference from the analogous F vector has norm at most two, because Q-F is the sum of two unit monomials with signs. The function

    v -> lambda ||v||^2/(1+lambda||v||^2)

has gradient norm 2lambda||v||/(1+lambda||v||^2)^2<=sqrt(lambda). The mean value inequality, followed by integration, proves |W_Q(q)-W_F(q)|<=2sqrt(lambda), uniformly in q. Adding the four corners gives the general bound 8sqrt(lambda).

If x_0,...,x_N are distinct, both successor and source prefixes have resolved density N. Their three terminal corners cancel exactly in P_Q-P_F, leaving only the q=1 difference. Denote it by B_(N,r) at lambda=4^(-r). Then

    sum_(r>=r0)|B_(N,r)|<=2 sum_(r>=r0)2^(-r)=4*2^(-r0).

Summing successive differences of this absolutely convergent sum leaves only two outer endpoints, bounded by 8*2^(-r0). No fee proportional to the number of windows or residue cells occurs. A moving upper scale cutoff requires its new scale strip; the infinite sum does not license deleting that strip.

## Exact pair transport and its reset

For two times in an original history set delta_t=x_(t+h)-x_t. If delta_t is nonzero and even, the states have the same parity e. Subtracting their actual successor equations gives

    delta_(t+1)=a^e delta_t/2,
    v_2(delta_(t+1))=v_2(delta_t)-1,
    v_a(delta_(t+1))=v_a(delta_t)+e.

If delta_t is odd, write x=x_t. Both other cases are

    delta_(t+1)=((a-1)x+a delta_t+c)/2, if x is even,
    delta_(t+1)=(delta_t-(a-1)x-c)/2, if x is odd.

The state x remains in this reset; a cell label alone cannot determine it. These equations use the actual states at both successor times. Evaluating T separately on an arbitrary input tape does not verify its claimed next displacement.

## Weak-density curvature with an exact remainder

For q=2^i a^j put Z=C_qY and let Z2,Za,Z2a be its next three coarsenings. Parseval gives

    V_ij=||Z||_2^2+||Z2a||_2^2-||Z2||_2^2-||Za||_2^2
        =sum_(v_2(delta)=i,v_a(delta)=j)|Y_hat(h,delta)|^2.

Every nonzero spatial mode belongs to exactly one cell. Each density is in [0,N^2]. For z>=0,

    log(1+z)=z-z^2/2+rho(z), 0<=rho(z)<=z^3/3,
    z/(1+z)=z-z^2+eta(z), 0<=eta(z)<=z^3.

The logarithmic remainder follows by integrating z^2/(1+z); the resolvent remainder equals z^3/(1+z). Linear terms cancel. Cubes are bounded by N^2 times squares, giving

    -lambda^2 V/2-lambda^3 N^2(||Z2||_2^2+||Za||_2^2)/3
      <= I_ij
      <=-lambda^2 V/2+lambda^3 N^2(||Z||_2^2+||Z2a||_2^2)/3.

For J replace the quadratic factor 1/2 by 1 and omit /3 in the remainders. These bounds hold for every lambda>0, without assuming a convergent power series. They certify a negative small-intensity tail, not the required cumulative payment at useful scales.
