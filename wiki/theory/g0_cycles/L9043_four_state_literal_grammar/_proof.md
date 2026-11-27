---
name: theory/g0_cycles/L9043_four_state_literal_grammar/_proof
desc: "A four-state literal grammar transports the full divisor and decreases binary primitive rank."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9043_four_state_literal_grammar/_proof

***

Use four source types, with n the final two-run length:

    U_n=1 2^n,       phi_U=(21x+25)/32,
    S_n=11 2^n,      phi_S=(21x+29)/16,
    G_n=121 2^n,     phi_G=(63x+91)/32,
    H_n=1211 2^n,    phi_H=(63x+91)/64.

For each ordered type pair, replace a source block using the literal
bridge T_t=phi_out T_source phi_in^(-1). The exact minimum final-run
thresholds are:

| input type / next type | U | S | G | H |
| --- | ---: | ---: | ---: | ---: |
| U | 2 | 2 | 2 | 2 |
| S | 3 | 2 | 2 | 2 |
| G | 1 | 1 | 1 | 1 |
| H | 3 | 2 | 2 | 2 |

The literal certificates below specify all sixteen images, their small
exceptions, and their separate K,A charges. The evidence regenerates and
checks their two rational coefficients. The U,S submatrix is included.

Here is the exact certificate rule. If source prefix P has k,a,N_P and
lambda_out/lambda_in=3^dK/2^dA, the forced target numerator on P 2^n is

    C4*4^n+C3*3^n,
    C4=2^(a+dA)(lambda_out+mu_out),
    C3=2^dA lambda_out(N_P-2^a)-3^(k+dK)mu_in.

A candidate image R 2^(n-h) Q has coefficients

    2^A(R)(3^K(Q)+N(Q))/4^h,
    3^K(Q)(N(R)-2^A(R))/3^h.

The checker requires equality of these exact rational coefficients and
of both counts, then directly checks the finitely many n<h exceptions.
Thus this is a symbolic proof over independent 4^n and 3^n, not a finite
large-n test. Around a cyclic source the slope ratios telescope, so
separate K and A charges each sum to zero.

Strictness is global. Every S and H image contains an exponent at least
three, including its small cases. U->U and G->U do as well. A G_n with
n>=2 is strict. The only remaining closed all-binary walk is a repetition
of G_1->G_1, whose source is (12)^(2m) and has D<0. Thus every cyclic
source with D>0 admitted by the table has a nonbinary target.
For example the G_1->S image is 221 and G_1->G is 2121; these small images
are not individually strict, so the asymptotic strictness flag alone
must not be used as the proof.


## Literal certificates

In the table the general image is R 2^(n-h) Q for n>=max(threshold,h).
The small column lists any additional allowed n<h. Empty R or Q is omitted.

| Edge | dK | dA | Threshold | R | Q | h | Small images |
| --- | ---: | ---: | ---: | --- | --- | ---: | --- |
| U to U | 0 | 0 | 2 | empty | 113 | 2 | none |
| U to S | 0 | -1 | 2 | empty | 121 | 2 | none |
| U to G | 1 | 0 | 2 | empty | 1121 | 2 | none |
| U to H | 1 | 1 | 2 | empty | 1122 | 2 | none |
| S to U | 0 | 1 | 3 | 114 | 113 | 4 | 3: 11313 |
| S to S | 0 | 0 | 2 | 114 | 121 | 4 | 2: 1113, 3: 11321 |
| S to G | 1 | 1 | 2 | 114 | 1121 | 4 | 2: 11113, 3: 113121 |
| S to H | 1 | 2 | 2 | 114 | 1122 | 4 | 2: 11114, 3: 113122 |
| G to U | -1 | 0 | 1 | 3 | 113 | 2 | 1: 213 |
| G to S | -1 | -1 | 1 | 3 | 121 | 2 | 1: 221 |
| G to G | 0 | 0 | 1 | 3 | 1121 | 2 | 1: 2121 |
| G to H | 0 | 1 | 1 | 3 | 1122 | 2 | 1: 2122 |
| H to U | -1 | -1 | 3 | 1114 | 113 | 4 | 3: 111313 |
| H to S | -1 | -2 | 2 | 1114 | 121 | 4 | 2: 11113, 3: 111321 |
| H to G | 0 | -1 | 2 | 1114 | 1121 | 4 | 2: 111113, 3: 1113121 |
| H to H | 0 | 0 | 2 | 1114 | 1122 | 4 | 2: 111114, 3: 1113122 |

The evidence checks 4795 compatible complete words of up to three blocks
with n=1,...,5; 4353 have D>0 and 4327 of those are primitive. Double
and triple presentations retain the original primitive rank charge.
This finite replay is separate from the symbolic certificate proof.
The table is a parsing condition, not coverage of every binary word.

The [[research/g0_cycles/recursive_denominator_targets/algebra|full-source algebra]] gives the following
consequence. When a literal target has the same K,A and
N(t)=lambda N(w)+mu D with lambda,mu in Z[1/6], ordinary closure transfers
because D is prime to six. Every rotation is then integral. For a
primitive binary source a nonbinary same-cell target has smaller primitive
rank: either its root is shorter, lowering A-K, or its count b decreases.
The positive unit-three hypothesis excludes the cycle of one, since a
nontrivial ordinary source has A<2K. For lambda=a/s reduced with s supported
on two and three, the full rational gcd is

    gcd(N(t),D)=g gcd(a,D/g),    g=gcd(N(w),D).

These statements do not preserve exact gcd for every rational source and
do not cover ordinary sources outside the specified language. The native
3x-1 and 5x+1 cycles, negative 3x+1 cycles and positive one are retained in
the evidence. Their sign, forcing or multiplier hypotheses differ from
this positive unit-three descent.
