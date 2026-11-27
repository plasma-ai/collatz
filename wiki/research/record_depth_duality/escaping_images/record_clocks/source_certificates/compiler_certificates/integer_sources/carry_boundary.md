---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_boundary
desc: "Signed Pascal propagation retains one ordinary integer's finite carry boundary; local sign and bounded-correction descents fail, while boundary-dependent escape remains open."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_boundary

***

This is an author-recorded argument with an open global step. It concerns
one prescribed positive integer source of 8g_(n+1)=9g_n+epsilon_n.
It proves no infinite native exclusion or full Collatz boundedness result.

## A failed smaller-source descent

The first differences

    K_n=g_(n+1)-g_n=(g_n+epsilon_n)/8

are positive integers, but obey
8K_(n+1)-9K_n=epsilon_(n+1)-epsilon_n. They need not be native sources.
Even choosing among the five smaller differences g_j-g_0, j=1,...,5,
does not give a universal finite inheritance rule. The fixed source

    g=434769975929407,
    maximal word=11010011111011011100100

has 23 native macros and no 000. Its five initial differences are

| j | g_j-g | Full native lifetime |
|---|---:|---:|
| 1 | 54346246991176 | 1 |
| 2 | 115485774856249 | 0 |
| 3 | 184267743704456 | 1 |
| 4 | 261647458658689 | 0 |
| 5 | 348699637982201 | 0 |

All 165 corrected candidates g_j-g+b with -16<=b<=16 remain positive
and smaller than g, and all stop within four macros. This refutes those
finite inheritance assertions, not every possible integer descent.

[[theory/models_computation/L11857_bounded_native_difference_corrections/_index|The bounded-correction theorem]]
goes beyond that finite example. For an alternating actual native input,
any integer corrections with |b_n|<=B and
(-1)^n+8b_(n+1)-9b_n in {0,1}, 0<=n<N, require

    9^(N-1)<=17(B+1)8^(N-1).

Every such finite input has one positive cylinder source. Hence no uniform
bounded correction normalizes all finite first-difference paths on the same
clock. A correction depending only on a fixed finite digit context is also
impossible. Source-dependent corrections allowed to grow are outside this
barrier, but their cost cannot be discarded.

## Exact signed propagation

Define on nonnegative integers

    A(k)=floor((k+4)/8),       F(k)=k+A(k),
    beta_m=4(8^m-1)/7,
    A^m(k)=floor((k+beta_m)/8^m).

The formula for A^m follows by nesting floors. A rounds k/8 to nearest,
with ties upward. The actual native K sequence satisfies K_(n+1)=F(K_n):
its error from 9K_n/8 has absolute value at most 1/8. Keep the original
source and define

    k_(n,m)=A^m(K_n),
    C_(n,m)=k_(n+1,m)-k_(n,m)-k_(n,m+1).

Each row has finite support in m, since its entries are iterates of A
on an ordinary nonnegative integer. This boundary is absent from an
unrestricted 2-adic digit strip.

Iterating the vector identity k_(n+1)=(I+S)k_n+C_n, where S shifts the
column index, gives exactly

    K_N=sum_(m=0)^N binom(N,m) k_(0,m)
        +sum_(u=0)^(N-1) sum_(m=0)^(N-1-u)
             binom(N-1-u,m) C_(u,m).

All sums are finite. This signed Pascal identity is an equality, not a
bound. Dropping negative terms or changing the original row changes the
quantity to be paid.

The low columns have the special native formulas

    C_(n,0)=0,
    C_(n,1)=0,
    C_(n,2)=-1 if epsilon_n...epsilon_(n+3)=1010, and 0 otherwise.

For a finite input the second formula requires K_n through K_(n+2),
and the third requires K_n through K_(n+3). They are not assertions
about unavailable terms beyond a finite endpoint.

To prove them put a(k)=k-8A(k), which lies in {-4,-3,...,3}. On the
native path a(K_n)=epsilon_n-epsilon_(n+1). Writing L_n=A(K_n)
gives 8L_(n+1)-9L_n=-Delta a(K_n), of absolute value at most two.
Thus L_(n+1)=F(L_n), proving C_(n,1)=0, and a(L_n)=Delta a(K_n).
One more difference, with its carry retained, gives

    a(A^2 K_n)=Delta^2 a(K_n)+8C_(n,2).

The right-hand difference before its carry is
epsilon_n-3epsilon_(n+1)+3epsilon_(n+2)-epsilon_(n+3), between -4
and 4. Only +4 lies outside the balanced residue set; it occurs exactly
on 1010, and requires carry -1. This proves the third formula, including
the asymmetry between 1010 and 0101.

## Exact failures of local sign and charge rules

All higher C being nonpositive is false. The positive source g=9664
has prefix 00100 and

    (A^m K_0)_m=1208,151,19,2,0,...;
    (A^m K_1)_m=1359,170,21,3,0,... .

Thus C_(0,3)=1. Its determining prefix contains neither 000 nor 1010.
The source 5568 with prefix 00101 gives another positive third-column
carry. Positive high carries cannot be charged pointwise to nearby 1010.

The total signed Pascal contribution need not be nonpositive either.
For g=1107257349041294904 and N=6, the initial Pascal polynomial is
280590988555838968, while K_6=280590988555838969: the signed carry
contribution is +1. This source has 27 native macros and no 000.

All determining words of length m+2 were checked through m=10. They
give the following positive/negative counts for C_(0,m):

| m | Positive | Negative | All words |
|---|---:|---:|---:|
| 1 | 0 | 0 | 8 |
| 2 | 0 | 1 | 16 |
| 3 | 2 | 4 | 32 |
| 4 | 9 | 13 | 64 |
| 5 | 15 | 24 | 128 |
| 6 | 21 | 41 | 256 |
| 7 | 47 | 89 | 512 |
| 8 | 119 | 175 | 1024 |
| 9 | 198 | 344 | 2048 |
| 10 | 433 | 727 | 4096 |

Such a word fixes K_0 modulo 8^(m+1), which suffices to determine
C_(0,m); changing its source by 8^(m+2) cancels out of this expression.
Each word is replayed on its own unchanged positive source. These counts
are not occurrence probabilities or budgets along one infinite orbit.

For the formal tape (001) repeated, column three has time phases (1,0,0),
while column two vanishes. Hence no fixed local potential can make column
three nonpositive modulo a coboundary and charges to negative column two:
the potential telescopes over this three-cycle, leaving sum +1.

The full rational comparison strip is explicit. Extend A by choosing
a(x) in {-4,...,3} congruent to a rational x of odd denominator modulo
eight, and set A(x)=(x-a(x))/8. The three K phases at column zero
are (-8,-9,17)/217. The successive column numerators are

    m=0:  -8, -9, 17;
    m=1:  -1, 26,-25;
    m=2:  27,-51, 24;
    m=3: -78, 75,  3;
    m=4: -64,-72,-81;

and then repeat. All carries vanish except +1 at time phase zero in
columns m congruent to 3 modulo 5. The table has no eventually-zero
upper boundary, and is not an ordinary positive integer orbit.

Its finite carry rectangles do occur on positive integer paths. One
unchanged source, g=365106739697070680154580416, realizes the first
32 digits of (001) repeated. The 224 cells with times 0,...,15 and
columns 1,...,14 match this periodic table. Its full native tape stops
after 33 macros, so no infinite positive realization is asserted.
This first test rules out excluding the strip by a finite local rule
that is supposed to accept every valid finite native path.

## The unproved boundary step and its first test

The remaining proposal uses the entire finite row A^m(K_0) and its
subsequent boundary motion. It must show that signed higher-column
contributions under this boundary condition eventually force a failure
of the bottom native residues/signs. No such flux bound or cancellation
theorem has been proved. Exponential growth of K is compatible with the
signed identity because those unpaid positive terms can supply it.

As a stronger finite probe, let h_8(g)=floor(log8(g))+1 and L(g) be
the maximal native lifetime. An exact cylinder search verifies

    L(g)<=2h_8(g)       for every positive g<2^60.

It uses no no-000 restriction. There are 2^20 cylinders at depth 20;
the total counts at depths 21,...,30, including the zero source, are

    262087,65457,16333,3987,924,211,51,12,4,1.

The maximum positive lifetime is 29, attained by exactly

    1065702573493969856: 00110000101101100001011100101;
     268425907211663480: 01010011000001000100011000011;
     780441697687759423: 11010101100011011010011000001.

The maximum of L(g)-2h_8(g) is zero, already attained at g=7. The
search keeps the zero prefix until all positive extensions are exhausted.
Once 8^t>=2^60 every surviving positive source is its own representative
and is followed to its failed guard. Any earlier violation t>2h_8(g)
would already have 8^t>g and hence also appear as its least representative.
This proves the stated finite coverage, not a uniform floor construction.

The global proposal is outside the bounded-correction obstruction because
it retains unbounded integer height, and outside the fixed-strip example
because it retains the actual finite upper boundary. Its intended
qualitative conclusion is E_9; the stronger logarithmic probe is neither
assumed nor claimed as a consequence of Collatz. Even a future E_9 proof
would leave arbitrary-path coverage and matching FAST open in the complete
boundedness consumer.

For the 3x-1 native fixed sources 0 and 1 the first difference is zero,
so the positive-growth premise is absent and the carry row is zero. The
other retained 3x-1 and 5x+1 cycles do not have this native grammar and
growing distinct K path. The finite tests replay those cycles without
discarding them. These scope restrictions are essential.
