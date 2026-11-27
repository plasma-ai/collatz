---
name: theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_proof
desc: "Elementary ternary lifting gives an exact incoming head whose rank pays the original source and whose quotient cochain has logarithmic cost."
tags: []
sources: []
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:01:38Z
---

# theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_proof

***

Author-recorded proof of
[[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_index|the guarded progression construction L5260]].
Its standing is tier 0.

## Conventions and fixed parameters

Let T(x)=x/2 on even positive integers and T(x)=(3x+1)/2 on odd positive
integers. For an odd x, write x+1=2^i3^s v with i>=1, s>=0 and
gcd(v,6)=1, and define

    pi(x)=(i+s,v),  rho(j,v)=2^j v,
    Q(j,v)=pi(oddpart(3^j v-1)).

A complete odd run followed by a complete even run gives one Q step.
The smallest integer in the fiber (j,v) is 2^j v-1. Write o=(1,1) for
the absorbing state, let L be Q pushforward killed at o, and put
delta_o=0. These are the conventions of
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250's original-source accounting]].

Fix integers

    ell>=3,  d>=1,  r>=1,  e in {1,2,3},
    v0 in {3,6},
    H=3r+e+1,  K=2r+1,  A0=2ell+d+2,
    G=3ell+H+1,  K0=2^(3ell+1)+5*9^ell.

Define the residues

    u0=(v0-5)*4^(-(d+2)) mod9,
    w0=(K0+3^(2ell+d)u0)*2^(-G) mod3^A0.             (1)

An inverse in this display or below is the inverse modulo the displayed
odd modulus. The residue u0 is prime to three. Reduction of (1) modulo
three gives w0=2^(-H) mod3, so w0 is prime to three as well.

The purpose of (1) is exact preservation of the original guards. If
a positive odd w satisfies w=w0 mod3^A0, then

    n=(2^G w-K0)/9^ell=3^d u,
    u=u0 mod9.                                      (2)

In particular d=v3(n), once n is positive. The same congruence makes

    C=(2^H w-1)/9^ell                                (3)

an integer. Its numerator is positive and odd, so C is a positive odd
integer. Consequently n=2^(3ell+1)C-5>0 and u>0. Also

    U=9^ell C=2^H w-1=31 mod32,
    v2(U+1)=H,
    4^(d+2)u+5=v0 mod9.                             (4)

Thus (1) encodes both the exact original ternary valuation and the
specified complementary unit guard. In particular
v3(4^(d+2)u+5)=1. Since

    32*4^d u+11=2(4^(d+2)u+5)+1=1 mod3,

the other expression 3(32*4^d u+11) also has ternary valuation one.

## A lift to the boundary of the affine reserve

Choose a>=1 such that

    2^a(2^e3^K w0-5)=-1 mod3^(K+A0).                (5)

Such an a exists by an elementary lifting argument, which we give to
keep the arithmetic input explicit. For j>=1,

    v3(4^(3^(j-1))-1)=j.                            (6)

The base is 4-1=3. If 4^(3^(j-1))=1+3^j z with 3 not dividing z,
cubing this expression shows that the next difference has exact
valuation j+1. This proves (6) by induction. Hence powers of 2 have
order 2*3^(j-1) modulo 3^j. Starting with either unit modulo three,
the three exponents

    a+t*2*3^(j-1),  t=0,1,2,

give the three possible lifts of its value modulo 3^(j+1): by (6), the
factor 2^(2*3^(j-1)) is 1+3^j z with z prime to three. Exactly one of
these lifts realizes any prescribed next ternary digit. Repeating this
finite procedure realizes every unit modulo 3^(K+A0).

The bracket in (5) is 1 modulo three. Thus (5) forces 2^a=-1 mod3,
so a is odd. Rearranging (5) gives

    5*2^a-1=2^(a+e)3^K w0 mod3^(K+A0).

Because w0 is prime to three, this proves

    v3(5*2^a-1)=K,
    D=(5*2^a-1)/3^K>0,
    D=2^(a+e)w0 mod3^A0,  3 does not divide D.       (7)

The division in (7) is therefore exact, not a formal fractional
inverse. Its valuation is precisely the renewed reserve boundary.

## A progression preserving the original integer guards

Choose any integer

    S>=max(2a+2ell+2r+10, K+A0+1),                  (8)

and choose a positive odd w in the progression

    w=(D+3^(S-K))*2^(-(a+e)) mod3^(S-K+1).          (9)

The modulus is odd, so each residue class has infinitely many positive
odd members. Since S-K>=A0+1, reduction of (9) modulo 3^A0 and use
of (7) give w=w0 mod3^A0. Equations (2)--(4) therefore apply to every
such w. In particular all these reconstructed originals are positive;
no additional size cutoff is needed.

Set

    Z=2^e3^K w-5,
    N=2^a Z+1=2^(a+e)3^K w-(5*2^a-1).

The integer Z is positive and odd because K>=3, e>=1 and w>=1.
Multiplication of (9) by 3^K2^(a+e) gives the exact congruence

    N=3^S mod3^(S+1).

Hence

    v3(N)=S,
    v=N/3^S is positive and odd,  v=1 mod3.          (10)

Now define the positive odd integer

    p=2^S v-1.

Since v is prime to six, pi(p)=(S,v), and p is the canonical member
of its fiber with rank p+1.

## Complete literal attachment and both quotient clocks

After j odd steps from p, for 0<=j<=S, the closed formula is

    T^j(p)=3^j2^(S-j)v-1.                           (11)

For j<S, the expression is a positive odd integer. The next odd step
is therefore legal, and induction proves (11) without assuming the
desired parity word. At j=S it equals

    3^S v-1=N-1=2^a Z.

Its exact binary valuation is a, since Z is odd. The next a even steps
are consequently legal and maximal, and they end at the actual Z.
Thus the complete burst from p is exactly O^S E^a and

    Qpi(p)=pi(Z).                                   (12)

The original guards (3)--(4) meet the hypotheses of
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258, which supplies the packet path to this same actual Z]].
With c=(8/9)^ell and R=n+1, that result gives

    R=4c*2^(3r+e)w-2c-4,
    Q^(ell+r+1)pi(n)=pi(Z),
    rho(pi(n))=R.                                   (13)

All clocks in (12)--(13) are retained; p is not asserted to reach n
itself. The old source and the incoming head meet at the indicated exit.

## Uniform payment of the original rank

Put B=ell+r and

    q0=(3/4)(9/8)^B * 2^a(2/3)^S.

At the first lower bound S0=2a+2B+10 in (8), the expression simplifies
exactly to

    q0=(3/4)(2/3)^10(8/9)^a 2^(-B)<=3/64.           (14)

Here B>=4; increasing S makes q0 smaller. By the definition of N and
the original-rank identity in (13),

    p+1=(2/3)^S N
       =q0(R+2c+4)-(2/3)^S(5*2^a-1)
       <q0(R+6)
       <=21R/64
       <8R/9.                                      (15)

The first strict inequality uses c<1 and 5*2^a-1>0. The next uses
R>=1, which implies R+6<=7R, together with (14). Thus (15) is uniform
over every positive odd member of (9). It does not rely on the net
affine constant term being negative or on taking w sufficiently large.

## Cochain cost and original-source accounting

Let x=pi(n), y=pi(p), and q=ell+r+1. Equations (12)--(13) give
Q^q x=Qy. The unequal-clock identity from
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 preserves both prefixes when transporting the original source]]
therefore gives the explicit finite cochain

    h=sum_(i=0..q-1)L^i delta_x-delta_y,
    (I-L)h=delta_x-delta_y,
    ||h||_1<=q+1=ell+r+2.                           (16)

The complete literal word from p can be long while its contribution
to (16) is one quotient step.

The cost is logarithmic in the original rank, uniformly over this
construction. Indeed C>=1 and U=9^ell C imply

    3ell+1<=log_2(n+5),
    3r+2<=H<=log_2(9^ell(n+5)+1).

These bounds give ell+r+2=O(1+log(n+1)). Together with the uniform
rank contraction (15), this is the local cost required by L5250's
finite source-normalization argument: a forest of such contracting
moves has at most a logarithmic number of moves for each original
label, and its total cochain has at most a squared logarithmic cost.
L5250's bound on the original source's log-square moment applies to
that accounting. No mass is discarded merely because a label moves
to p, and no nominal source weight at Z is substituted for its original
mass.

## Exact example and scope

One explicit parameter choice is

    ell=3, d=1, r=1, e=1, v0=6,
    H=5, K=3, A0=9, w0=524,
    a=42349 mod354294,  S=84716.

Take a=42349 and the least positive odd representative of (9). This
specifies all integers exactly without a decimal expansion of the
original. The original and head have respectively 134275 and 127069
binary digits, and exact arithmetic gives (p+1)/(n+1)<2^(-5293).
The literal clocks to Z are 14 from n and 127065 from p. Their quotient
clocks are 5 and 1, so (16) has norm at most 6. These formulas and
integers are checked by
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py`.

The construction proves a nonempty infinite progression for every fixed
parameter choice in the statement. It supplies no selector for an
arbitrary original n already under consideration: that n fixes w, and
the additional congruence (9) may not hold. Changing w to obtain a head
constructs another original integer, not a transport of the first one.
