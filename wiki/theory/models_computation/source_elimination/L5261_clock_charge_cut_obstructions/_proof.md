---
name: theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_proof
desc: "Exact clock and odd-count charges classify resolved merger classes and exclude specified odd minus-one and negative fractional dyadic cuts."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_proof

***

Author-recorded proof. No universal termination assumption is used.

## Clock and odd-count balance

For resolved x set H(x)=tau(x)-2*kappa(x), where tau is the first hitting
time of 1 and kappa counts its odd steps. The terminal 1,2 cycle has time
2 and odd count 1. Hence for every t>=0,

    H(x)=t-2*q_t(x)+H(T^t(x)).

A meeting with differences Delta and a therefore implies
H(x)-H(y)=Delta-2a. Conversely this equality implies
Delta=tau(x)-tau(y) mod2. Choose t,r sufficiently large with t-r=Delta.
The two resolved orbits are then on the same phase of 1,2, and the
cocycle forces q_t(x)-q_r(y)=a. This proves sufficiency too. It provides
no H value for a hypothetical nonterminating input.

## Exact fractional charge and all intermediate guards

For n=2^B C-5, a length-t actual word with A odd letters has source
coefficient 2^(B-t)*3^A*C. An r-letter inverse word with k odd letters
multiplies this coefficient by 2^r/3^k. Its terminal shadow is therefore

    beta=p-2^e*3^a*C, e=B+r-t, a=A-k.

Because gcd(C,6)=1, a negative two- or three-adic valuation of this
coefficient cannot cancel with the integer p. No other prime occurs in
the denominator. This proves the exact reduced denominator formula.

An inverse word uses E:x->2x and O:x->(2x-1)/3. Starting from an integer,
any nonintegral intermediate value has negative three-adic valuation.
Multiplication by two preserves that valuation and the next inverse O
lowers it. Final integrality therefore forces every preceding value to
be integral. Inverse E gives an even positive integer. At an integral
inverse O the positive input is 2 mod3, at least 2, so its output is
positive and odd. Thus final integrality proves all literal guards.

For e>=0,a=-b<0,beta<0 the exact state is

    p=(2^e*C-S)/3^b, S>0, 3 does not divide S,
    2^e*C=S mod3^b.

The inverse updates are E:(e,b,S)->(e+1,b,2S) and
O:(e,b,S)->(e+1,b+1,2S+3^b), with the new congruence at the O branch.
Every extra O reads one more ternary condition on the unchanged C.

## Odd minus-one heads and the even boundary

The actual prefix (OOE)^l OE ends at (3^(2l+1)*C-7)/2. After a further
suffix of length L with q odd letters, put h=L+1 and A=2l+1+q. The
endpoint and shadow have the forms

    Z=(3^A*C+g)/2^h, gamma=g/2^h, g odd.

Each inverse letter reduces a nontrivial dyadic denominator by one.
An integer terminal shadow thus needs at least h letters; its first
h letters already reach an integer because an earlier negative
three-adic valuation could never recover. If the final shadow is -1,
reversing the remaining integral segment gives the native negative
trajectory of -1. That trajectory is fixed. Every extra inverse letter
is O, so the h-cut was already -1.

If its remaining coefficient exponent is s=A-k, the h-cut actual value
is 3^s*C-1. For j>=1 additional O letters the odd head is

    p_j=2^j*3^(s-j)*C-1, 1<=j<=s.

Integrality and the unit condition on C force j<=s. Every p_j has
canonical rank 2^s*C and is reached from p_s=2^s*C-1 after s-j initial
O letters. The fiber statement is exactly the positive-core convention
of [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
At j=0 the cut is even; its odd part can have a different rank. No
odd-head exclusion is asserted for that boundary.

Appending all s odd inverses gives equal total odd counts in the two
forward paths, with clock difference B-s. Conversely a sufficiently
late merger of n and p_s in that class has incoming length at least s;
removing the initial O^s from p_s leaves the required h-cut. The cocycle
therefore proves

    a minus-one class at s exists iff H(n)-H(p_s)=B-s.

Since n+1=2^B*C-4, the strictly paying odd range is exactly 1<=s<=B-1.
In that range 2^s*C<8(n+1)/9; for s>=B it exceeds n+1. This does not
classify even cuts or every smaller-rank incoming path.

## Two all-clock exclusions from finite resolved data

For l=1,C=5,n=75, H(n)=5. The canonical companions at s=1,2,3 are
9,19,39, with H values 1,2,1. The actual differences 4,3,4 never equal
the required 3,2,1. For l=3,C=1175,n=1203195, tau=160,kappa=88,H=-16.
At s=1,...,9 the quantities H(n)-H(2^s*C-1)-(10-s) are

    -19,-25,-25,-21,-21,-12,-12,-11,-11.

All these paths are resolved by exact integer iteration in the evidence;
none is an unproved use of Collatz. Thus every paying odd minus-one
class is absent at every clock for these two inputs.

At an exact h-cut e=0. A negative fractional shadow with a=-b<0 gives
p=(C-S)/3^b, so 1<=p<=(C-1)//3. Clock/count balance requires

    H(p)=H(n)-B-2b.

For n=75 the interval is {1}, with minimum H=0, while the required value
is at most -1. For n=1203195 the complete interval 1<=p<=391 has
minimum H=-13, while the required value is at most -28. The interval
is finite and every value is individually resolved in the evidence.
This proves absence for every b>=1 and every clock. It does not exclude
e>0; that larger class contains primitive early mergers.

## Integrality and controls

All final heads and meetings are positive integers, and all guards refer
to the same C. The cocycle is specific to components reaching the 1,2
cycle. The native 3x-1 cycle through 5 has time/odd vector (3,2), so
that same H would change by -1 around the cycle. The native 5x+1 cycle
through 13 has vector (7,3), giving +1. These components cannot inherit
the asserted single-valued H. The inverse algebra alone has analogues
for other maps and proves no convergence theorem.

The finite exclusions and algebra are author-recorded. They neither
resolve the universal selector nor supply an independently reviewed tier.
