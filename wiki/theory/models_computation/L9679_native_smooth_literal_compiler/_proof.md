---
name: theory/models_computation/L9679_native_smooth_literal_compiler/_proof
desc: "Costed division of native source forms by powers of two and three."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# theory/models_computation/L9679_native_smooth_literal_compiler/_proof

***

All indices refer to the same cyclic word, and D is never reduced. Its
numerators satisfy 2^e_j rho_(j+1)=3rho_j+D. They are odd, as is D,
and D is prime to three. A maximal block begins after a non-one
exponent and consists of k-1 ones followed by a non-one exponent e.
Composition gives

    3^k(x_j+1) = 2^k(2^(e-1)x_(j+k)+1).

Thus q_j=(x_j+1)/2^k has an odd integer numerator over D. On an
ordinary source q_j is an odd positive integer. If e_h=1, the native
rotation vector U=-3E_h+2E_(h+1) has U.a=1, mass five and odd sum.

## Ternary division

Put M=3^t. For a rotation use its actual t-letter predecessor row

    M x_(j-t) = 2^E_j x_j-C_j.

For q_j use the same row with x_j=2^k_j q_j-1. In either case write

    L_j a_j = M x_(j-t)+B_j,

where L_j is a power of two. Choose the centered inverse u_j of L_j
modulo M and set v_j=(1-u_j L_j)/M. Then

    a_j/M = u_j x_(j-t)+v_j a_j+u_j B_j/M.

Because M divides D(c.a), summing these identities shows that
C=sum_j c_j u_j B_j/M is an integer: the difference between the
left side and the literal coordinate terms is a rational with
denominator dividing D, whereas its displayed denominator divides M,
and gcd(D,M)=1. Hence

    (c.a)/M = sum_j c_j(u_j x_(j-t)+v_j a_j)+C U.a.

After merging repeated coordinates, support is at most 2s+2 and

    mass <= sum_j |c_j|(|u_j|+|v_j|)+5|C|.        (T3)

## Binary division

For M=2^t, compose actual forward rows until the cumulative binary
exponent is at least t, writing

    L_j a_j = 2^E_j x_(ell_j)+B_j,  E_j>=t,

with L_j odd. For a rotation L_j is a power of three. For q_j start
from 3^k_j q_j=2^(e-1)x_(j+k_j)+1 and continue forward.
Choose u_j L_j=1 modulo M, centered, and v_j=(1-u_j L_j)/M. Then

    (c.a)/M = sum_j c_j(u_j 2^E_j/M x_(ell_j)+v_j a_j)+C U.a,
    C = sum_j c_j u_j B_j/M in Z.

The integrality of C follows from the same coprime-denominator argument.
The support bound is 2s+2, and

    mass <= sum_j |c_j|(|u_j|2^E_j/M+|v_j|)+5|C|. (T2)

The case t=0 is the identity and needs no new support. These formulas
retain finite costs even when the predecessor or successor path wraps
around the period. Coefficient height is bounded by mass.

## Parity and the literal consumer

For nonzero F=c.a, divide successively by 2^v2(DF) and 3^v3(DF).
The original numerator of the resulting literal image is odd. Since
every native numerator is odd, its representing vector has odd sum.
If its absolute value is below one, the image of U minus that vector
lies in (0,2), has even coefficient sum, and incurs at most the stated
additional mass and support. No assumption that D fails to divide a
source numerator was used in the compiler.

An ordinary source makes every native coordinate an odd positive integer.
The last image would be an even integer in (0,2), which is impossible.
The absent input is a word-dependent selection meeting the strict bound;
this proof does not supply it. The same integer obstruction preserves
native 3x-1 and 5x+1 cycles. The exact replay also verifies both
calibrations (1,2,2) and (1,1,3).
