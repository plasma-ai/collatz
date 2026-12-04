---
name: theory/models_computation/L8436_positive_phase_mean_saturation/_proof
desc: "Bezout corrections preserve positive weights and a prescribed power-of-three total; cyclic fixed-point equations characterize unrestricted merged returns."
tags: []
sources: []
created: 2026-10-28T10:35:19Z
updated: 2026-10-28T10:35:19Z
---

# theory/models_computation/L8436_positive_phase_mean_saturation/_proof

For a mixed-parity positive ordinary cycle, put
g=gcd_i(x_i-x_0). All rows are congruent modulo g. An even step
x_i=2x_(i+1) implies g divides x_(i+1), so g divides every row.
Conversely the gcd of the rows divides every difference. At an odd
step, 2x_(i+1)=3x_i+q shows that this gcd divides q. A positive cycle
has both parities: all even steps strictly decrease, and all odd steps
strictly increase when q>0. Thus the argument applies to every cycle
in the statement. Primitive means that the gcd of all its rows is one.

For the arbitrary integer row set in the first assertion, Bezout gives
integers b_i with

    sum_i b_i = 0,                 sum_i b_i*x_i = 1.

Set Delta=M-m and C=Delta*max_i |b_i|+1. For L=3^h put

    R = L-N*C,
    A = L*(y-m)-C*sum_i(x_i-m).

Since 0<y-m<Delta, all sufficiently large h satisfy R>0 and
0<=A<=R*Delta. Write A=k*Delta+E, where 0<=E<Delta and 0<=k<=R.
Start with C copies of every row; add R-k copies of a row attaining m
and k copies of a row attaining M; finally add E*b_i to each
multiplicity. Every resulting multiplicity a_i is positive because
C>|E*b_i|. Their sum is L. Before the last correction the weighted
sum is

    L*m + C*sum_i(x_i-m) + k*Delta = L*y-E.

The correction adds E, giving sum_i a_i*x_i=L*y. Every row is an
actual row of the original set. The same argument works with L=B^h
for any integer B>=2; the role of three in the cycle application is
denominator payment.

Now restrict exactly to the schedules specified in
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|L8432]].
A successful schedule has an output cycle with the source odd-step
ratio. Its boundary is a positive convex mean of source rows, hence
at least m. If this boundary equalled m, both native cycles would
share a row and determinism would identify them, contradicting strict
descent. Therefore max(Y)>m, while the cap gives max(Y)<M.

Conversely suppose such a native Y exists. Choose y=max(Y), which is
an integer in (m,M), and construct the above weights on every phase
of X. Let P,H be the length and odd count of Y. Traverse both cycles
for lcm(N,P) clocks. Equality K/N=H/P makes the two complete affine
slopes equal, say A. If B_i is the constant of the return from source
phase i and B_Y that of Y, their fixed-point equations give

    B_i = (1-A)*x_i,
    B_Y = (1-A)*y = sum_i a_i*B_i/L.

Together with the common slope this is the required full weighted
carry identity. Treat the entire return as one merged block. Every
output row is already native and positive, with maximum less than M;
both cyclic boundaries close. This proves sufficiency without a
return-horizon cutoff.

The equivalence is a characterization, not an existence proof for Y.
For example the primitive offset-five source through 187 has minimum
187 and maximum 4162. The constructed mean 188 has positive weights
of total 3^38, but its native future enters the cycle through 19 and
does not return to 188. Denominator payment alone has not closed the
boundary.

All statements use ordinary integer source rows and their actual
phases. Scaling a primitive source can change its affine gcd, and
the affine-gcd-one hypothesis must then be checked again. The
positive-weight theorem also applies to native control cycles of
3x-1 and 5x+1; it asserts no descent for them. For the displayed
5x+1 controls the determinant is 3, so the separate denominator
payment by powers of three is unavailable.
