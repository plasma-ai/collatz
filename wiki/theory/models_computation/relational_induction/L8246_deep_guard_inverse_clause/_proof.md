---
name: theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause/_proof
desc: "A compact ternary lift constructs a very long but finite native inverse clause on a nonempty deeper source guard."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause/_proof

***

Use [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|L8244's positive source family and complete ternary progression]].
Its constants are r=13,q=5, A=3^36,D=2^57,

    Cq=19*3^34*(A^5-D^5)/(A-D),
    w3=47/2^146 modulo 9,
    Ystar=(A^5*3^91*w3+Cq)/D^5 modulo 3^273.

All divisions in these congruences are inversions of units. The exit
parameter satisfies Y=Ystar modulo 3^273 and v3(Y)=34; the
original source price is n=kappa*Y+beta with kappa>1/2.

## A finite even exponent with exact source compatibility

Choose e even so that

    4^(e/2)=-2/(3Ystar-17) modulo 3^274.            (1)

The right side is 1 modulo 3. For every j>=0,

    v3(4^(3^j)-1)=j+1.

This follows by induction: if x=1+3^h u with 3 not dividing u,
then x^3-1 has valuation h+1. Consequently, given an exponent
modulo 3^(j-1) solving (1) modulo 3^j, exactly one of its three
extensions solves it modulo 3^(j+1). Beginning with exponent zero
modulo 1 constructs (1) in 273 finite lifting steps.

The `detour` field in the paired-refill witness file gives the resulting
273 ternary digits and e. The checker reconstructs every digit by modular
exponentiation and confirms (1) directly. The integer e has 131 decimal
digits. This large size is not a trajectory replay claim: the calculation
uses moduli no larger than 3^274.

Put a=2e+9 and define

    N(Y)=1+2^(e-1)*(3Y-17).

Equation (1) is exactly N(Ystar)=0 modulo 3^274. The coefficient
of Y in N has ternary valuation one. Thus the stronger condition
N(Y)=0 modulo 3^a determines one class modulo 3^(a-1), and that
class reduces to Ystar modulo 3^273. This assertion uses elementary
linear congruence division and inversion; it does not require writing
the enormous modulus as an expanded integer.

For each s>=84 this class is compatible, by ordinary CRT, with
Y=5+4^s U for U odd. It has arbitrarily large positive members.
The retained modulo 3 condition gives U=1 modulo 3. By the converse
in L8244 these members reconstruct ordinary positive w, the original n,
and all source word guards.

## The complete symbolic native word and price

For any such sufficiently large positive Y, set

    h=2^a*N(Y)/3^a-1.                              (2)

This is an odd integer. Write Z=N(Y)/3^a, a positive odd integer.
Starting from h=2^a Z-1, the native O^a word reaches

    3^a Z-1=N(Y)-1=2^(e-1)*(3Y-17).

The native E^(e-1) word then reaches 3Y-17. Thus

    h --O^a E^(e-1)--> 3Y-17.                     (3)

Every intermediate parity and division has been proved from (2); no
formal word is being accepted without its guard. Both exponents are
finite ordinary integers.

The coefficient of Y in h is

    (3/2)*(8/9)^e*(2/3)^9 < 1/2 < kappa.

The first inequality already follows by dropping the factor (8/9)^e
and comparing 3*2^9<3^9. Formula (2) retains the entire constant,
so for all sufficiently large positive members of the compatible
progression, 0<h<kappa*Y+beta=n. This is a genuine original-price
induction head. The prefix (3) meets the source at the refill exit,
before any need to rely on the later separation word.

This supplies a nonempty deeper guard for every s>=84. It says
nothing about the remaining Y in the original class modulo 3^273:
their valuations of N may not pay for e. Complete integer coverage is
still open. The verification is author-recorded, and the symbolic
calculation, rather than an astronomical expanded word, carries the
native-word and existence proof.
