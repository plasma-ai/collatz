---
name: theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_proof
desc: "Exact argument and scope for L2373."
tags: []
sources: []
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:25:00Z
---

# theory/g0_cycles/L2373_complete_primitive_sum_transport_descent/_proof

***

## Words and witnesses

Use the bases and generators L0,R0,L1,R1,G,N of L2372. A generator list
means append its left word to the left block and its right word to the
right block. Starting with L0,R0, append

    O0=(G N^3 G N^4 G N^4)^8.

Call the resulting words A0,B0. They have length 326,total 517. With
one reversal at position 2 of A0B0, the complete target has primitive
literal period 1304 and maximum in (95103f,95104f), below the reference
source's maximum in (469044f,469045f). Both complete blocks change.

The source for the primitive-sum descent is A0B0 with reversal set

    F0={2,76,90,102,116,130,142,156,170,182,196,210,222,
        236,250,262,276,290,302,316,326}.

Positions are zero based throughout. Its literal period is 1304, unsigned
word period 652, minimum in (46f,47f) and maximum in (100736f,100737f).

For the target start with L1,R1. For j=0,...,26 append G followed by
N^2 when j is in {0,7,14,21}, and N^3 otherwise. Rotate this generator
list by 17 entries, replacing O by O[17:]+O[:17]. Append the resulting
27 G and 77 N to the base. Call the complete blocks A1,B1. Their clocks
are again (326,517), and a particular target reversal set is

    F1={88,100,112,124,134,146,158,170,182,194,206,216,
        228,240,252,264,276,286,298,310,322}.

The exact evidence computes every physical state twice: from the complete
literal fixed-point numerator and forward recurrence, and from the paired
inverse grid. It checks all 1304 exact valuations and closure, both primitive
periods, and every quoted integer interval using rational comparisons.

## The complete conductors

Put X=2^517,Y=3^326,B=16,D=X^2-Y^2,M=X^2+Y^2. At the unchanged f,

    (X-Y)/gcd(X-Y,17f)=7,
    (X+Y)/gcd(X+Y,17f)=X+Y,
    M/gcd(M,15f)=5.

For both constructed word pairs, L2372 cancels the entire 518-bit plus
factor by the identity P(B_i)-P(A_i)=2(X+Y). Direct integer evaluation
gives 7|P(A_i)+2X. For each specified flag set, 5|J(A_iB_i).
These are the full residual conditions, not reductions chosen by enlarging f.
The inverse-grid criterion now certifies the complete ordinary cycles.
For each specified 21-flag cycle, den(S_0/17)=17, so the sum fold at f
is unavailable.

## All odd subsets of the target's high positions

The only target exponents greater than H=4 are the 27 left G letters
of exponent 5. Use z=J/2^prefix modulo five. The left base has z=2.
A normal left G is the identity, while reversing its high letter acts
as z -> 4-z; both fix 2. Left N acts as 3z+1 and fixes 2. On the right,
the base has z=2, G is the identity and N multiplies by three. There
are 77 N, so z_right=1. Since Y/X=2 modulo five, the full signed
numerator is zero modulo five: 2*2+1=0. This holds for every subset
of high positions; odd cardinality is required for the literal closure.

Thus there are 2^26 admissible odd subsets and binomial(27,21)=296010
with 21 reversals. A separate backward recursion in z checks the counts
for each odd cardinality, independently of the forward J dynamic program.

For any such flag choice, the unsigned word and all cyclic P_i are fixed.
The expansion of J_i has coefficients of absolute value one, so
|J_i|<=P_i. Consequently

    |W_i| <= theta S_i,  theta=15D/(17M)<1.

Every inverse phase is at least min(S)*(1-theta)/32, and every phase
is less than max(S). Exact evaluation gives

    min(S)*(1-theta)/32 > 67f,
    max(S) < 63478f < the source's maximum.

The finite unsigned word has least period 652. If a literal word had
period r<1304, averaging paired literal exponents would make r a period
of that unsigned word. Since r divides 1304, the only remaining possibility
is r=652; that would make the two literal halves identical and their
height zero. Admissible odd twist has height four, so the literal period
is 1304. This proves the uniform strict original-rank decrease.

## Exact limitation

For the displayed target at forcing one, qminus has 511 bits and qM has
1033 bits, and their required numerators are nonzero modulo them. The
forcing-one sum has reduced denominator of 512 bits. For F1,

    den(J(A1B1)/M) = den(W_0/(15f))

has 1033 bits and fails to divide 15. In the displayed source F0 the
corresponding denominator has 1031 bits. These ordinary changed-forcing
cycles are therefore not E_min sources. The construction proves an
operation on its exact inputs; an actual-height source supplier is unknown.
