---
name: theory/g1_tower/L13138_coherent_source_gain_gaps/_proof
title: "Coherent source lifts cannot have eventually frequent good gains \u2014 proof"
desc: "Complete author argument with original source, full content and explicit scope limits."
tags: []
sources: []
created: 2026-10-30T12:01:04Z
updated: 2026-10-30T12:01:04Z
---

# Coherent source lifts cannot have eventually frequent good gains — proof

***

Use the positive shortcut map T(x)=(3x+1)/2 for odd x and
T(x)=x/2 for even x. One ordinary positive seed x0 is fixed and C=x0+1.
At a maximal even block of length r, let L and E count all preceding
odd and even steps and put T0=L+E. Its literal deposit is
b=2^T0(2^r-1)/3^L. The prefix a is the sum of EVERY earlier deposit.
For y=x+1 the odd rule is y -> 3y/2 and an even block is
y -> (y+2^r-1)/2^r. Induction therefore gives the exact source identity
C+a=2^T0(x_before+1)/3^L. The before-block state is even, so
v2(C+a)=T0. All prefix denominators are powers of 3.

## 1. An infinite paid coherent lift

Use K=Q(eta), eta^2+eta+3=0, O=Z[eta], theta=eta/3, and the good
ternary prime pi=(eta). The prime over 2 is inert and its valuation is
normalized by v2(2)=1. Fix a complete even-block start on ONE infinite
literal orbit. Let a be its entire original prefix and 3^G the least
denominator of a. For its successive complete blocks use L_j,E_j,r_j,
T_j=L_j+E_j, nu_j=v3(2^r_j-1), and literal mass

    u_j=2^Tj(2^rj-1)/3^Lj.

Set, for j>=0,

    t_j=floor(2j/5),
    b_j=t_(j+1)-t_j in {0,1},
    m_j=L_j-G+j-nu_j,
    Phi_j=2^tj(2^rj-1)eta^mj/3^Lj.

Start alpha_0=a. At each step choose a nearest point c_j in the ENTIRE
correction coset giving

    alpha_(j+1)=alpha_j+Phi_j c_j,
    v_pi(alpha_(j+1))>=j+1-G,
    v2(C+alpha_(j+1))>=t_(j+1).

[[theory/g1_tower/L13120_complete_source_crt_guarantee/_index|The complete local coset theorem]] also applies at b=0: its binary
condition is then empty, while its ternary condition remains surjective.
Its difference lattice is 2^bj eta theta O, with covering radius
R 2^bj, R=3/sqrt(11). Thus every step exists and

    |c_j|<=2R,       Norm(c_j)<=36/11.                    (1)

The induction starts because v_pi(a)>=-G and v2(C+a)>=0. It closes
since v_pi(Phi_j)=j-G and v2(Phi_j)=t_j. Negative m_j are harmless:
all quantities remain in O[1/3]. No sequence of new integer seeds is
chosen. A deterministic tie choice, or any sequence of nearest ties,
constructs the path on this same original C.

To pay the real displacement, put lambda=log2(3)/2. Consecutive maximal
even blocks satisfy L_j>=L_0+j and E_j>=E_0+j. Consequently

    T_j-lambda*m_j
      >= A+(2-log2(3))j,
    A=(1-lambda)L_0+E_0+lambda*G>=0.

Since 3^5<2^8, 2-log2(3)>2/5. Since t_(j+1)<=2j/5+2/5,

    |Phi_j c_j|/u_j
      <=R*2^(t_(j+1)-T_j+lambda*m_j)
      <=R*2^(2/5)<2.                                    (2)

This is a bound at every step, not just a finite compactness argument.
The fraction 2/5 here counts complete blocks. It is not the unrelated
pd elapsed-time mass bound used elsewhere in the L527 sketch.

The claim assumes sum_j u_j<infinity and 2 sum_j u_j<C+a.
More generally any summable source admits such a late initial
block because its tail tends to zero and C+a>=C>0. Then every x_j=C+alpha_j satisfies

    |x_j|>=C+a-2 sum_j u_j>0,

and x_j converges in the complex embedding to a nonzero limit x_infty.
Meanwhile v2(x_j)>=floor(2j/5) tends to infinity. There is no conflict:
the real limit need not be an ordinary integer or a fixed algebraic
number of bounded height. The missing height estimate is exactly why
this infinite path is not yet a supplier.

## 2. The complete nearest-correction alphabet has fixed primes

Write c=d+e theta with integers d,e. Equation (1) says

    3 Norm(c)=3d^2-de+e^2<=108/11<10.

The identity

    4(3d^2-de+e^2)=11d^2+(2e-d)^2

forces |d|<=1. The full alphabet consists of

    d=-1, e=-3,-2,-1,0,1,2;
    d= 0, e=-3,-2,-1,0,1,2,3;
    d= 1, e=-2,-1,0,1,2,3.

There are 19 points, including zero. For every nonzero member,
3 Norm(c) is one of 1,3,4,5,9. Thus c is a unit outside the prime
ideals over 2,3,5. The denominator 3 is explicitly retained.

It is WRONG to call Phi_j c_j an S-unit: its Mersenne carry 2^rj-1
can have new primes. Instead split that carry into TWO S-units:

    B_j=2^tj eta^mj c_j/3^Lj,
    A_j=2^rj B_j,
    x_(j+1)-x_j=A_j-B_j.                                (3)

When c_j=0 omit both terms. Otherwise A_j and B_j are units outside
the fixed set S0 of infinite places and prime ideals over 2,3,5.
Moreover r_j>=1 gives

    |A_j|+|B_j|
      =((2^rj+1)/(2^rj-1))*|x_(j+1)-x_j|
      <=3|x_(j+1)-x_j|<=6u_j.                           (4)

These separate archimedean bounds prevent a large cancellation from
being hidden inside the carry split.

## 3. Fixed-threshold useful prices cannot be eventually syndetic

For every j let D_j=3^hj be the least clearing denominator of alpha_j,
let H_j(X)=Norm(D_j X+D_j alpha_j), and divide its ENTIRE content to
get the primitive quadratic J_j. Its leading coefficient is a power of
3, so the content has no primes other than 3. Define

    g_j=(v2(J_j(C))-log2 ||J_j||_1)/2.

The preceding nonzero lower bound on |x_j| ensures J_j(C)>0.
Fix a real threshold g0 and an integer K0>=1. Call j good if g_j>=g0.
The integer consumer bounds the odd quotient at every good index:

    1<=J_j(C)/2^v2(J_j(C))<=C^2*2^(-2g0).               (5)

If the right side is below one there are no good indices. Otherwise
enlarge S0 by all prime ideals above rational primes at most its floor.
At good indices x_j is an S-unit for this ONE fixed finite S: its norm
has only the primes in (5), 2 and 3, and its denominators are powers
of 3. There is no cancellation of numerator valuations at other primes
because x_j belongs to O[1/3].

For good n<m<=n+K0 telescope (3):

    x_m-x_n-sum_(j=n)^(m-1)(A_j-B_j)=0.                (6)

After zero terms are removed, this is an equation of at most 2K0+2
nonzero S-units. The increments have total absolute value at most
6 sum_(j=n)^(n+K0-1)u_j, which tends to zero. In contrast |x_m| has
a fixed positive lower bound. Therefore, once n is sufficiently late,
every zero subsum of (6) which contains x_m must also contain -x_n.
In particular the inclusion-minimal such zero subsum contains both
endpoints and has no proper zero subsum.

Evertse's 1984 Theorem 1 gives only finitely many projective solutions
for each fixed length of such an S-unit equation with no proper zero
subsum. Taking the finite union over lengths 2 through 2K0+2 shows
that x_m/x_n belongs to a finite set. But convergence of x_j to its
nonzero limit gives x_m/x_n -> 1. Thus, for all sufficiently late such
pairs,

    x_m=x_n, hence alpha_m=alpha_n.                      (7)

The finite exceptional cutoff is not effective here. This use is only
of the published fixed-length theorem, not a uniform version in K0.

If good indices were eventually syndetic, consecutive good indices
would eventually have gap at most some fixed K0. Equation (7) would
make all their x_j equal to one nonzero element of K. Its finite v2
cannot exceed floor(2j/5) for unbounded j, a contradiction. Hence good
indices are NOT eventually syndetic. Equivalently, there are arbitrarily
long, arbitrarily late intervals whose gains are below the fixed g0.
In particular an eventually uniformly useful coherent path is excluded.

This does NOT show g_j -> -infinity, density zero of the good indices,
or their finiteness. Repeated equal endpoints and arbitrarily separated
good indices remain possible. Nor does it address independently chosen
finite windows, or full disk corrections whose sizes and prime supports
grow. The coherent-path repair is therefore blocked only when it asks
for eventually frequent good prices. The actual cofinal H1 supplier is
still open.
