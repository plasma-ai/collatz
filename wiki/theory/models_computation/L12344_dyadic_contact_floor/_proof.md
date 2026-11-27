---
name: theory/models_computation/L12344_dyadic_contact_floor/_proof
title: "Proof of L12344"
desc: "Complete author derivation with original source, all denominator and content costs, and exact control boundaries."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Proof of L12344

Author-recorded proof of [the precise statement](_index.md).

Fix the statement's N,d,M,T and polynomial E over Z_(2). Put
I_M=(2,X)^M. Its coefficient criterion is
v2([X^k]R)>=M-k for 0<=k<M. The initial feasible pair has
degree at most d, prescribed evaluations (1,T-N), and residual in I_M.
For any resulting rational pair put
W=N sum_j |A_j|2^j+sum_j |P_j|2^j.

## Finite congruence relaxation attains the floor

Suppose this prescribed image has any feasible Z_(2) coefficient row
and T>N. It has a feasible row with all coefficients strictly positive,
the same degrees and images, and fully refunded price exactly T.

Here is an explicit density construction, not an image-index assertion.
Starting from (A_0,P_0), add to either component combinations of

    (2^M/H)(X^j-2^j), 1<=j<=d, H any positive odd integer.    (D2)

Every addition has zero evaluation at 2 and belongs to I_M. Since I_M
is an ideal and E is over Z_(2), (D1) is preserved. For either target
evaluation v>0, use the strictly positive real polynomial with coefficient
v/((d+1)2^j). Round its coefficient differences at j>=1 to the grid
2^M/H, and let the constant term enforce the unchanged evaluation.
At every j>=1 the absolute error is at most 2^(M-1)/H. The constant
error is at most (2^d-1)2^M/H. The explicit odd value

    H=(d+1)2^(M+d+2)+1

makes every coefficient positive when v>=1. Apply it to v=1 and T-N.

Let D be the least common coefficient denominator of the resulting row.
It is odd. The integral row has affine evaluations D(1,T-N), whose
entire original content is D. Its coefficient gcd is one: any such gcd
divides D by evaluation, while least clearing forbids cancellation of
a factor of D from every coefficient. Consequently clearing and the
actual affine-content refund give the price W=T, with primitive value T
and exact conductor M. No denominator is discarded or counted as free.

At unit parity orders [[theory/models_computation/L12342_native_full_conductor/_index|the exact unit-order interpolation]] supplies the
initial feasible row. The statement also holds at nonunit orders whenever
the finite congruence class is nonempty; feasibility is not inferred from
the unit theorem there. A separate Hermite image solve establishes it at
N=27,M=8,d=4 in both native representations.

Thus replacing all exact coefficient equations by any finite collection
of such congruences does not retain the exact quotient's strict excess
over the arithmetic floor. A generic perturbation (D2) can also be made
divisible by any fixed additional finite congruence modulus: finite
congruences alone do not repair this density issue when arbitrary odd
clearing is completely refunded. Infinite compatibility or a quantitative
restriction on the admissible denominators is a different hypothesis.

## Repair: allow only the native prime-power budget

The preceding proof might seem to spend unnatural odd primes. There is
also a precise construction with a prescribed odd clearing budget D.
Let Q be a feasible Z_(2) row with images (1,T-N). For each coefficient
of DQ take its least nonnegative residue modulo 2^(M-j). For each
component let S be the weighted evaluation of these residues. Then

    0 <= S < (d+1)T,
    S == D*v mod T, with v=1 or T-N.                 (D3)

The second assertion follows because each coefficient was changed by
an element of I_M. Add Dv-S to the constant coefficient. The evaluation
is now exactly Dv, and (D1) is unchanged. This row is nonnegative
whenever both residual budgets S<=Dv hold. In particular it succeeds if

    D >= (d+1)T and T>N.                            (D4)

Its entire original content is D and its price after that refund is T.
If the coefficient gcd is g, least clearing of the divided rational row
is D/g and its full affine content is D/g. This correctly retains the
possible coefficient gcd; it is not automatically one in this version.

This proves both finite statements for every prescribed feasible image.
The source, degree bounds, complete clearing and affine content remain
unchanged. Unit-order native interpolation can supply feasibility,
but is not needed as a premise once the feasible row is specified.
