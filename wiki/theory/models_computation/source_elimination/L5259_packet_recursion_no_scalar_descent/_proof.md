---
name: theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_proof
desc: "The same original integer can expand under packet recursion, lose fuel on repetitions and gain arbitrarily much fuel at a switch."
tags: []
sources: []
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:01:38Z
---

# theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_proof

***

Author-recorded proof of
[[theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_index|the scoped scalar-descent obstruction L5259]].
Its standing is tier 0.

## The original domain and its exact ternary condition

Use T(x)=x/2 on even positive integers and T(x)=(3x+1)/2 on odd positive
integers. For odd x, write x+1=2^i3^s v with gcd(v,6)=1 and set

    pi(x)=(i+s,v),  rho(j,v)=2^j v.

Fix a positive original n=3^d u, with d>=1 and u positive and prime to
three, satisfying

    ell>=3,  n+5=2^(3ell+1)C,  C positive and odd,
    U=9^ell C=31 mod32.

By the exact coordinate calculation of
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258, the same original reaches a shifted exit with a known rank debt]].
Write

    H=v2(U+1),  w=(U+1)/2^H,
    r=floor((H-2)/3),  e=H-1-3r,
    A=3^(2r+1)w,  Z=2^e A-5,
    c=(8/9)^ell,  R=n+1.

Thus r>=1, e is in {1,2,3}, and w is a positive odd integer prime to
three. The original rank and the exit rank are related by

    R=4c*2^(3r+e)w-2c-4,
    Z+1=(3/4)(9/8)^(ell+r)(R+2c+4)-4.                (1)

To keep the original complementary head guards explicit, fix either
v0=3 or v0=6 and require

    4^(d+2)u+5=v0 mod9.

Define residues and integers

    u0=(v0-5)*4^(-(d+2)) mod9,
    A0=2ell+d+2,  G=3ell+H+1,
    K0=2^(3ell+1)+5*9^ell,
    w0=(K0+3^(2ell+d)u0)*2^(-G) mod3^A0.             (2)

All inverses in (2) are inverses modulo the stated odd modulus. The
exact original condition on w is

    w=w0 mod3^A0,
    n=(2^G w-K0)/9^ell.                             (3)

Indeed (3) makes n=3^d u with u=u0 mod9, so d is exact. Conversely it
follows by eliminating C and U from the original guards. The residue w0
is prime to three, since w0=2^(-H) mod3.

Every positive odd w satisfying (3) reconstructs a positive original:
the congruence makes C=(2^H w-1)/9^ell an integer, and its numerator is
positive and odd, so C is positive and odd. Then
n=2^(3ell+1)C-5>0 and U+1=2^H w has exact binary valuation H. These
observations justify the positive domain in the counterfamilies below.

## The first unforced burst and its rank

Suppose e=1. Then Z=2A-5 is odd, its first odd step is 3A-7, and its
complete burst is OE^k with

    k=v2(3A-7)>=1,  m=(3A-7)/2^k,
    s=v3(3A-7+2^k).

The integer m is positive and odd. Dividing its successor by its exact
ternary factor gives the canonical rank

    rho(pi(m))=2^s(3A-7+2^k)/(3^s2^k).               (4)

In particular, a contraction to at most 8R/9 is exactly the inequality

    9*2^s(3A-7+2^k)<=8*3^s*2^k R.                  (5)

The reference scale in (5) is the original R from (1).
Because 3^(2r+1) divides A and r>=1, the cases k=1,2,4 have respectively
s=0,1,2. Their canonical endpoint integers are respectively

    (3A-7)/2,  (A-3)/2,  (A-9)/12.

These follow by taking the exact ternary valuations of 3A-5,
3(A-1), and 3(A+3). A local rank reduction in (4) alone does not remove
the factor in (1).

## Exact recursion on the branch k=1

For odd A, the condition k=1 is equivalent to A=3 mod4. Therefore
h=v2(A+1)>=2. At the actual endpoint m,

    m+5=3(A+1)/2=3*2^(h-1)w',
    w'=(A+1)/2^h.

The integer w' is positive, odd and prime to three. Define

    r'=floor((h-2)/3),  e'=h-1-3r'.

Here r'>=0 and e' is in {1,2,3}. Applying the complete OOE identity
while the remaining binary valuation is at least four gives the exact
literal path

    Z -- OE(OOE)^r' --> Z',
    Z'=2^e'3^(2r'+1)w'-5.                           (6)

The case r'=0 has no OOE block and is a separate branch; its smaller
reserve is not a proof of payment against R.

Restrict now to transitions e=e'=1 and r,r'>=3. Set

    a_r=3^(2r+1),  b_r=2^(3r+2),
    D_r=a_r-b_r>0,  lambda_r=a_r/b_r.

The exact transition condition is

    a_r w+1=b_(r')w',  w' positive and odd.           (7)

In particular, at a self repetition r'=r,

    w'=(a_r w+1)/b_r,
    Z'+5=lambda_r(Z+7).                             (8)

Since lambda_r=(3/4)(9/8)^r>1 for r>=3, both w'>w and Z'>Z.
A decrease of the free unit, or a lexicographic decrease with r first
and w second, therefore fails on this branch.

The self repetition is compatible with the original condition (3):
impose the odd binary residue

    w=(b_r-1)*a_r^(-1) mod2^(3r+3).                 (9)

It makes a_r w+1 have exact binary valuation 3r+2. Since the binary
modulus in (9) is prime to 3^A0, choose w in that residue and solve its
remaining linear congruence modulo 3^A0. This gives infinitely many
positive original integers in each fixed ternary class (3).

For example, one exact instance is

    n=196950514683,  ell=3, d=1, v0=3,
    r=3, e=1, w=68462813, Z=299456344057,
    r'=3, e'=1, w'=73109459, Z'=319780773661.

Substitution in (4) and (1) shows that its intermediate canonical rank
also exceeds n+1. Thus this instance has not paid the original rank
before its repeated packet expands.

## Finite dyadic fuel on a fixed branch

For r>=3 and positive odd w, define the finite positive integer

    F_r(w)=v2(D_r w+1).

The positivity of D_r w+1 ensures its valuation is finite. Equation (8)
gives the exact identity

    D_r w'+1=(a_r/b_r)(D_r w+1),
    F_r(w')=F_r(w)-(3r+2).                           (10)

One fixed positive integer cannot repeat this same branch forever. In
the displayed instance the fuel falls from 12 to 1.

Nevertheless, any prescribed finite number N of self repetitions is
compatible with (3). For an explicit binary prescription, put h_r=3r+2
and choose an odd w with

    D_r w+1=2^(N h_r+1) mod2^(N h_r+2).              (11)

The odd D_r is invertible modulo this power of two. At each of the first
N transitions, (10) leaves fuel at least one; before the transition it
is at least h_r+1. Then

    a_r w+1=(D_r w+1)+b_r w

has exact binary valuation h_r, so the next value is an odd integer
and (8) applies. Its positivity follows from expansion. The binary
condition (11) can be combined with (3) just as in (9). The original
integer varies with N. This construction asserts no infinite positive
orbit on a fixed branch.

## Arbitrary fuel restoration at a switch

At a transition r to a different s=r', equation (7) instead gives

    D_r w+1=b_s w'-b_r w.

The two terms on the right have distinct exact binary valuations,
because w and w' are odd. Consequently

    F_r(w)=min(3r+2,3s+2).                           (12)

There is no corresponding upper bound on F_s(w'). To see this within
the original guarded domain, fix r=3 and s=4. For any integer J>=1,
first prescribe an odd residue q by

    q=(2^J-1)*D_s^(-1) mod2^(J+1).

Then impose on the initial w the binary condition

    w=(b_s q-1)*a_r^(-1) mod2^(3s+J+3),             (13)

and combine it with (3). The resulting actual quotient
w'=(a_r w+1)/b_s is positive and odd and satisfies w'=q mod2^(J+1).
Thus (13) realizes

    F_3(w)=11,  F_4(w')=J.                          (14)

All these are transitions of the same integer being followed; the
congruence construction only supplies different initial integers for
different requested values of J.

For J=60, an exact positive original with ell=3, d=1 and v0=3 is

    n=800352832096173599005457669115,
    w=278214080142073895299424477,
    w'=37137096757245825745839925,
    Z=1216908386541431218039682662393,
    Z'=1461938950945739176310734487545.

The literal path between the displayed endpoints is OE(OOE)^4 and
Z'>Z>n. More generally, every r=3 to s=4 transition obeys
Z'+5=lambda_4(Z+7), so its exit rank increases because lambda_4>1.

## Exclusion of the stated scalar potentials

Suppose fixed real alpha>0, beta and gamma made

    P(r,w)=alpha log(w)+beta r+gamma F_r(w)

strictly decrease on every permitted transition with e=e'=1 and
r,r'>=3. If gamma<=0, a self repetition from (8) increases log(w),
keeps r fixed and decreases F by 3r+2. Therefore P strictly increases,
contradicting the proposed decrease.

If gamma>0, use the r=3 to s=4 family (13). Its change is

    P(4,w')-P(3,w)=alpha log(w'/w)+beta+gamma(J-11).

The exact equation (7), with w>=1, bounds the ratio independently of J:

    a_3/b_4 < w'/w <= (a_3+1)/b_4.

The logarithmic term is therefore bounded, whereas gamma(J-11) tends
to infinity. The change is positive for sufficiently large J, another
contradiction. Both families can be restricted to any of the original
ternary classes (3).

This is a barrier for the stated additive functions of log(w), r and
F_r(w). It does not exclude functions of additional arithmetic data or
history, and it does not establish an infinite positive trajectory.
The original R is retained throughout the paths and is never replaced
by the nominal rank of a later endpoint.

The reproducible checks, including the displayed integer witnesses and
native control cycles, are in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py`.
