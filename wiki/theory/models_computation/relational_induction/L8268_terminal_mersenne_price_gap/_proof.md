---
name: theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/_proof
desc: "A full native source family has an explicitly certified smaller helper while two natural Mersenne substitutions remain above the original price."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/_proof

***

All exponents and originals are finite ordinary integers. Extremely large
powers below are defined by formulas; their expansion is unnecessary.
Use the words and constants in the statement, with their fixed r,t,s,q.
The source provenance is the full native family of
[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261]],
not an independently chosen mixed endpoint.

## An exact congruence class of originals

Put

    R=(d*C*2^(-L)-B0)*A^(-1) modulo 3^N.

All inverses exist. Finite exact modular calculation, reproduced by the
retained checker from the stated words, gives R=-1 modulo 3 and
v3(R+1)=a+1. The order of 2 modulo 3^N is 2*3^(N-1): the initial
order is two and v3(2^(2*3^j)-1)=j+1 by factoring successive cubes.
Consequently 2^e=R has exactly one exponent class modulo that order.
It consists of odd e, and v3(2^e+1)=1+v3(e) gives v3(e)=a.

The definitions in the statement imply

    n=(AN*2^e+BN)/DN,
    AN=2^L*A, BN=2^L*B0-d*C, DN=d*3^K.

Since 9*DN=3^N, the congruence proves n is integral and divisible
by 9. Positivity follows for sufficiently large e. Then k is integral
as well. Endpoint integrality makes W native. Its prescribed suffix
and source residue give k=2 modulo 9. Substituting the definitions
shows

    u+1=2^(3q)z, v3(z)=1, z odd,
    k+1=2^s*[2^(3q+2)z-3]/3^(s-1).

Thus the bracketed odd integer gives the exact s, and the same native
mixed departure and OEO^q cycle reach X=3^a z-7=2^e-6.
No native carry or original price has been dropped.

## The certified helper and the unpaid substitutions

The integer m=2^(a+1)(z/3)-1 is positive and its first a+1 odd
steps end at 2^e. Its next e even steps end at 1. This certificate
is unconditional, unlike a prospective use of the unknown top-bit
head's certificate under induction.

For any e>=4 and odd v, direct native iteration gives

    2^e v-6 --EOEE--> 3*2^(e-4)v-1,
    2^e v-6 --EOEE O^(e-4)--> 3^(e-3)v-1.

The first endpoint is T(ell) for ell=2^(e-3)v-1. For v=1 and
odd e, e-3 is even. The even-exponent Mersenne identity in
[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|L8264]] gives

    3^(e-3)-1 --EE--> (3^(e-3)-1)/4,
    ell2=2^(e-4)-1 --O^(e-4) EO--> (3^(e-3)-1)/4.

The heads ell and ell2 therefore are valid co-orbit substitutions.
Their price, not their native guards, fails.

Here are the finite comparisons establishing that failure. Write
AM=2^(a+1), BM=AM-3^(a+1), DM=3^(a+1). Subtracting the
fractions reduces the necessary signs to A'2^e+B' for the pairs

| Required inequality | A' | B' |
| --- | --- | --- |
| n>m | AN*DM-AM*DN | BN*DM-BM*DN |
| 3*2^(e-4)-1>n | 3*DN-16*AN | -16*DN-16*BN |
| ell2>n | DN-16*AN | -16*DN-16*BN |
| n<2^e | DN-AN | -BN |

All four leading coefficients are positive, as exact substitution of
W verifies. Choose e in its class larger than the bit lengths of the
four absolute constants plus two. Each expression is then positive.
The least nonnegative representative already meets this threshold; it
has 907 bits as an exponent. The checker reconstructs that representative
by modular lifting without constructing 2^e. All larger representatives
work as well, proving the infinite family.

## Actual hard originals

Every prefix of S0=W O^s EO (OEO)^q has coefficient at least one
and positive carry; the finite word check is exact. It follows that the
source stays above n through S0. During EOEE the minimum is
3*2^(e-4)-1>n. The following odd run increases. Since n<2^e,
its top-bit clock b is less than e; that clock lies within the displayed
prefix and long odd run. Thus n is hard at its genuine original b.

The actual top-bit head remains h=n-2^b. No unconditional certificate
for this symbolic h is asserted. In an outer induction below n it would
be available, and it might enable a different paid relational closure.
The known convergent m is another integer below n, not a substitute
for h's missing original-conditioned trace.

The evidence also replays the long-run and Mersenne formulas literally
at a=6,e=729, independently of the enormous symbolic originals.
These are exact price obstructions to the two displayed substitutions,
not an obstruction to every grammar and not a conjecture counterexample.
