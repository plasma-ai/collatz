---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/value_rank
desc: Specialized value rank, 24 guarded original-image witnesses and a finite relation-height exclusion.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/value_rank

***

The complete source and constants are defined in [characteristics](characteristics.md).
Every polynomial here uses the original X after 1110. The distinction
between direct image norm and auxiliary coefficient-lift norm is retained.

## Fixed-image arithmetic criterion

[[theory/g1_tower/L3979_guarded_image_value_rank/_index|L3979 proves the exact value-rank criterion]]:
a fixed saturated bounded-degree image L with a root-free class modulo
three has cofinally unbounded guarded NONZERO value gain if and only if
dim_Q span{P(xi):P in L}>=2. Full independence of all image values is
unnecessary. The proof controls the penultimate congruence-basis length
using the rank of the exact-zero kernel. It does not obtain its value-rank
hypothesis from formal independence.

For the full quadratic image, this premise is exactly irrationality of xi.
For a restricted image it is a specific value-rank problem, and neither
one is solved here for the Thue-Morse source. The root modulo-three guard
already excludes integer roots at every retained finite polynomial.
What remains is cofinal affordable price, not a second nonvanishing
assumption under a hypothetical positive integer source.

The distinction matters for the target. A proved algebraic relation
P(xi)=0 with no positive integer root would itself exclude an integer
source, even though it would not satisfy L3979's nonzero-value consumer.
Source irrationality is stronger than positive nonintegrality as a
statement about sources; no strict relative classification with L527 is
inferred from that observation.

## Six original images

Use columns Z^j T(Z)^i, 0<=i<=D, 0<=j<=2, and impose
K=3(D+1)-r initial coefficient cancellations. Specialize Z=1 and
substitute T(1)=-(27X+35)/C-f_0 before taking the integer image.
Intersect its integer normal kernels by successive unimodular Bezout
operations, starting with Z^(D+1). This gives exact saturation; the
maximal-minor gcd is one. A double rational nullspace need not do so.

Intersect that lattice with P(xi)=0 modulo 2^V, reduce an integer basis,
and inspect combinations with weights in [-2,2]^r. Divide every
coefficient's full gcd and test the root guard and actual source value.
The following table records pairs (H,b), where H is exact and
2^b<=||P||_1<2^(b+1). Thus every listed surplus is strictly greater
than H-b-1; no floating-point sign test is needed.

| D | r | K | V=1199 | V=2398 | V=4796 | V=9592 |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 7 | (1203,772) | (2396,1368) | (4794,2567) | (9593,4969) |
| 2 | 3 | 6 | (1202,400) | (2405,801) | (4799,1600) | (9597,3199) |
| 3 | 2 | 10 | (1200,1096) | (2398,1691) | (4796,2891) | (9592,5291) |
| 3 | 3 | 9 | (1202,698) | (2400,1099) | (4797,1898) | (9597,3496) |
| 4 | 3 | 12 | (1203,1064) | (2402,1464) | (4799,2262) | (9597,3862) |
| 4 | 4 | 11 | (1203,735) | (2406,1035) | (4801,1633) | (9598,2834) |

These are selected finite witnesses and basis norm upper bounds, not
globally shortest vectors or successive minima. The
[[theory/g1_tower/L3979_guarded_image_value_rank/evidence/_index|retained exact evidence]]
rebuilds their contact images and checks all 24 primitive polynomials
against the literal parity source at 12288 and 12545 bits. At D=2,r=3
the saturated image is all of Z[X] of degree at most two. Its six
contacts therefore impose no constraint on the final coefficient image;
that finite improvement is not a source-specific height theorem.

Keep the D=2,r=2 plane but evaluate at 7. At the same four precisions an
exact-zero direction remains bounded while the other basis direction
grows with 2^V. Each selected guarded polynomial obeys the integer
ceiling 2^H<=7^D||P||_1. This is a control on the geometric inference,
not a claim that 7 realizes the Thue-Morse tape.

## Finite relation-height exclusion

For the full quadratic congruence lattice, let B be its exact row basis.
The evidence verifies |det B|=2^V and every row congruence from literal
letters. Put R=max_ij |(B^(-1))_ij|. If 2^h R<1, any lattice vector
with coefficient l1 norm at most 2^h has integral B-coordinates of
absolute value less than one, hence is zero. At the four precisions
the certified h are 399,799,1597,3197. In particular there is no
nonzero rational quadratic source relation with primitive integer
coefficient norm at most 2^3197. This is a finite height exclusion,
not a transcendence theorem or a bound on higher-degree relations.

As a value-rank control, xi=sqrt(73), xi=1 modulo four in Q_2, has
rank two in the rank-three quadratic image. Its exact-zero direction
X^2-73 has roots modulo three. Four retained guarded witnesses at
V=128,256,512,1024 have positive increasing gains and are not multiples
of that relation. This tests the distinction between value rank two and
full rank, without extrapolating a finite sample.

## Remaining link

The useful input would be a source-specific lower bound forcing growth
of a second nonzero value direction, or an a priori sub-2^V bound for
the largest basis length in this fixed image. L3979 explains what
such a theorem would buy; it does not provide one. A proved guarded
algebraic relation is a separate alternative, absent through the
certified finite height. The [deformed-pencil tests](deformed_pencils.md)
attack concrete price mechanisms instead of enlarging an undirected
search. Even solving this calibrated arithmetic problem would leave
[arbitrary-H1 selection](selection_scope.md) open.
