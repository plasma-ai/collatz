---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs
desc: "Periodic shadow budgets, reduced rational centers, affine prefix lattices and the precise quantifier obstruction to uniform discrepancy."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs

***

These repairs aim at the source-sensitive estimate missing from the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/_index|complete conditional sketch]].
They retain the affine conductor 2^u*x_u=P_u*m+B_u whenever an actual
positive integer is used. Their failures have different, limited scopes.

## Fixed expanding shadows

Let W be an expanding word of length p, P=3^o>Q=2^p and positive
carry B. Its affine map is x -> (P*x+B)/Q and its periodic point is
-B/(P-Q)<0. If a positive integer x follows W repeated r times, then

```text
Q^r divides (P-Q)x+B > 0,
Q^r <= (P-Q)x+B.
```

Indeed the r-fold formula gives
Q^r*(P-Q)*x_(rp)=P^r*((P-Q)x+B)-B*Q^r. Integrality of x_(rp) and
coprimality of P and Q imply the divisibility. Strict positivity then
gives the bound. This excludes an eventually periodic expanding itinerary
of one positive integer. For 3x-1 and W=110, however, x=5 gives
(9-8)*5-5=0: the precise positivity premise fails on the cycle.

To use this in the full proof still requires a theorem forcing a
hypothetical infinite positive-integer survivor to repeat some expanding
block enough times to exceed its budget. That input is unproved here.
Random or arbitrary aperiodic words do not refute a forcing theorem whose
hypothesis includes one fixed positive integer.

## Reduced rational-center payments

For an actual expanding prefix, put

```text
d=P_u-2^u>0,  g=gcd(d,B_u),  D=d/g,  C=B_u/g,
z_u=-C/D,
D*m+C=2^u*R_u,       R_u=(x_u-m)/g.
```

The integer d is odd, so g and D are odd. The affine identity implies
g divides x_u-m, and hence R_u is a positive integer. Thus the negative
rational z_u agrees with m modulo 2^u with its reduced denominator
retained. The remaining approximation payment is exactly R_u; it cannot
be replaced by an unspecified small error.

The proposed decreasing-budget property R_(u+1)<=R_u during coefficient
survival is false, as
[[theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_index|L7503 records with the following exact witness]]:

| m | u | P_u | B_u | 2^u | x_u | g | R_u |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 3 | 9 | 5 | 8 | 31 | 1 | 4 |
| 27 | 4 | 27 | 23 | 16 | 47 | 1 | 20 |

Both entire prefixes are coefficient-surviving. The exact scans of every
expanding prefix before first descent of 27,31,703,10087,63728127 give
minimum payments 1,1,11,1261,124469. For 27, R=1 occurs at u=54 with
x_u=244 and g=217; it is still above the original start. A unit payment
therefore is not a contradiction either.

A more general accumulation law forcing a forbidden payment on every
hypothetical infinite surviving integer is unknown. Bounded negative real
centers alone would not provide one, because their denominators grow and
ordinary and 2-adic limits cannot be interchanged.

## Finite carry does not replace the same-source condition

Writing lambda_u=P_u/2^u, the exact normalized-carry identity is

```text
B_u/P_u=sum_(i<u, odd step) 1/(3*lambda_i),
x_u/lambda_u=m+B_u/P_u.
```

Finite total carry, expansion and aperiodicity can hold together for formal
words. For a first test take

```text
W V W^2 V W^3 V ... ,       W=110, V=1110.
```

Every individual block and every prefix of it has multiplier greater
than one. Each completed block multiplies lambda by at least 9/8,
and each block has at most four letters. The normalized carry contributed
by block number j, counting from zero, is at most (4/3)*(8/9)^j.
Its infinite sum is at most 12. The occurrences of 111 inside the V
blocks are separated by unbounded strings of W blocks without 111, so
the infinite word is not eventually periodic.

An exact 710-letter prefix, through W^20 V, has normalized carry about
2.9044207453. The formal path from the positive value 3 fails actual
parity at time 3: its state is 4 but the next letter requests the odd
branch. Every finite word separately has a positive integer residue
realizer: recursively choosing the next bit fixes one additional binary
digit of the start because the incoming coefficient is odd. This gives
no single fixed positive integer realizing the infinite word.

The example refutes only an implication from the relaxed three conditions
that has discarded that fixed-integer requirement. It does not refute a
same-source carry theorem. The missing integrality input remains essential.

## Unrestricted signed affine relations

For an odd positive start m and a fixed H, put the prefix rows at a common
dyadic conductor:

```text
v_i=(2^(H-i)*P_i,2^(H-i)*B_i),       0<=i<=H.
```

The proposed contradiction would find a signed combination (A,C) with
0<A*m+C<2^H, using integrality to make A*m+C divisible by 2^H.
[[theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice/_index|L7502 proves]]
that their integer span is exactly

```text
{(A,C): A*m+C == 0 modulo 2^H}
 = span_Z{(1,-m),(0,2^H)}.
```

Thus taking an unrestricted span has recovered the original congruence,
not supplied a new size bound. The positive narrow combination is
impossible for every realized finite prefix, including prefixes that
soon descend. The short generator (1,-m) has the wrong signs. Two
independent vectors with |A|<=X and |C|<=Y would also require 2XY>=2^H,
by the determinant condition.

The evidence constructs this basis at ten actual prefixes, two for each
of the five starts above, and checks the determinant index. The same
lattice identity holds for 3x-1 and 5x+1. A possible repair must add a
specific size estimate using prefix order, coefficient constraints or
the selected branch advantages. None follows from the unrestricted span,
and none is established here. This result does not rule out constrained
or nonlinear correctors.

## What a discrepancy counterexample does and does not say

Let E_H be the residues modulo 2^H whose first H coefficient prefixes
survive, and p_H=|E_H|/2^H. The parity map bijects residues with length-H
words. A fair homogeneous word has negative logarithmic drift; directly,
for sufficiently small s>0,

```text
p_H <= ((1+3^s)/2^(s+1))^H -> 0.
```

This follows by bounding survival by its terminal multiplier to power s
and averaging. The all-odd word is realized by residue 2^H-1 and survives.
For example T^i(2^H-1)=3^i*2^(H-i)-1 is odd for i<H. Therefore the
translated unit interval containing that residue has discrepancy 1-p_H.
No absolute K can satisfy

```text
|#(E_H intersect J)-|J|*p_H| <= K*sqrt(|J|*p_H)
```

for every translated integer interval J and every H. This is an exact
moving-singleton counterexample, not a numerical extrapolation.

It changes the source as H grows. It therefore does not refute the
desired estimate on a fixed original I_N with a constant depending on N.
Nor does a square-root error necessarily exceed one when reference mass
is small: K_N*sqrt(mu_A) tends to zero for fixed K_N. A crude Fourier
norm failing to prove this does not invalidate every phase-sensitive
estimate. Finite tests in a regime with expected count above one do not
address the extinction scale.

The remaining tool question is an oriented discrepancy estimate anchored
to the same positive source interval. No explicit estimator with that
bound is constructed. The translation-uniform first test identifies a
necessary quantifier restriction, not a theorem against the fixed-source
route. A bound for the coefficient-survival sets would address GAP 1C;
the separate conductor obligation GAP 1K would still remain.
