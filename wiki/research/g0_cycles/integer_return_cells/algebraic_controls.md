---
name: research/g0_cycles/integer_return_cells/algebraic_controls
desc: "The coprime number-field form retains integrality, while exact norm and modular-count controls delimit size-only and independent-factor consumers."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# research/g0_cycles/integer_return_cells/algebraic_controls

These author-recorded identities provide alternatives to the
[[research/g0_cycles/integer_return_cells/_index|inverse-cell consumer]].
Their failure points are specific to the indicated simple consumers.
They do not close algebraic or modular approaches as a class.

## A coprime number-field form

Use the minimum-discrepancy canonical origin and full clocks described
in [[theory/g0_cycles/L2435_integer_cell_closure/cells|the normalization
account]]. Suppose gcd(A,K)=1, and put tau=2^(1/K),
sigma_j=jA modulo K, beta=tau^A-3. Define

\[
 \gamma=\sum_j2^{L_j}\tau^{-\sigma_j},\qquad
 \delta=\sum_jc_j\tau^{-\sigma_j}.
\]

Multiplying the jth normalized row by tau^(-sigma_j), and using
tau^A tau^(-sigma_(j+1))=2^(s_j)tau^(-sigma_j), makes the sum
telescope to beta*delta=gamma. For sigma>0,
tau^(-sigma)=tau^(K-sigma)/2. The canonical clocks L_j>=1 for
j>0 therefore give gamma in Z[tau]. If the source is ordinary,
delta is also in Z[tau].

Conversely beta divides gamma in Z[tau] only if the coefficients of
delta in the basis 1,tau,...,tau^(K-1) are integers. The distinct
sigma_j then make every c_j dyadic rational. Each physical x_j
has odd denominator, so it is an integer. Odd-unit parity makes
it odd. This proves the coprime integrality equivalence; no rank-band
or small-defect condition is needed for this identity.

The norm of beta is (-1)^(K-1)(2^A-3^K). Moreover
Z[tau]/(beta) is Z/(2^A-3^K): if uK+vA=1, tau maps to 2^u3^v,
with 2 and 3 invertible modulo that odd conductor. Conversely these
units are already invertible in the quotient, since the conductor
vanishes there and is coprime to six, so the same Bezout identity
generates tau from the integers.

For g=gcd(A,K)>1, sigma repeats and this coefficient argument no
longer recovers individual states. The norm becomes, up to sign,
(2^(A/g)-3^(K/g))^g rather than 2^A-3^K. The time-indexed affine
system remains valid for every g and retains determinant, up to sign,
2^A-3^K. A gcd assumption cannot simply be dropped from the scalar
field argument.

At (K,A)=(5,8), the seven canonical cyclic composition classes give:

| Word | N(gamma) | N(delta) |
| --- | --- | --- |
| 2,2,1,2,1 | 1 | 1/13 |
| 2,2,2,1,1 | 3 | 3/13 |
| 2,3,1,1,1 | 139 | 139/13 |
| 3,1,1,2,1 | 35 | 35/13 |
| 3,1,2,1,1 | 37 | 37/13 |
| 3,2,1,1,1 | 53 | 53/13 |
| 4,1,1,1,1 | 2401 | 2401/13 |

A universal size bound abs(N(delta))<1 is therefore false even in
this small positive rational cell. A norm-integrality or residue
operation could add information; the size bound alone does not.

## Full-composition modular counts

Track (j,A_j,C_j modulo p), with
C_(j+1)=3C_j+2^(A_j), over all positive compositions of A into K
parts. The total must equal binomial(A-1,K-1). The exact checks in
the shared evidence give:

| K,A | p dividing 2^A-3^K | Total words | Zero carries |
| --- | --- | --- | --- |
| 5,8 | 13 | 35 | 0 |
| 7,12 | 23 | 462 | 14 |
| 7,12 | 83 | 462 | 0 |
| 12,19 | 23 | 31824 | 1404 |
| 17,27 | 71 | 5311735 | 72420 |
| 41,65 | 19 | 250649105469666120 | 13192058158923382 |
| 41,65 | 29 | 250649105469666120 | 8643072652031427 |

The (12,19) row has negative conductor and is an algebraic control,
not a positive 3x+1 source. Small-prime zero-free examples do not
give a uniform zero-free factor. Near uniformity in the large rows
leaves many survivors, and different prime-power conditions belong
to the same forcing word. Multiplying independent survival estimates
has no justification. A full-conductor bound below one, or an ordinary
source restriction strong enough to obtain it, is the exact open input.

## Scope of a scalar entropy-cost obstruction

Suppose K>=2 and 0<A-K log_2 3<=1/K. Positive forcing gives
X>=(K^2/log2-1)/3. Also A<2K, so some physical exponent is one
and X>3m/2; hence W=X-m>X/3. If a particular counting proxy
satisfies C_l>=c exp(h l) uniformly, with c>0 and 0<h<=log3,
then splitting at 3^l<=W proves

\[
 C_l(\lfloor W/3^l\rfloor+1)\ge cW^{h/\log3}.
\]

For h>log3/2 this proxy eventually exceeds K. This is a theorem
about that specified scalar proxy, not an ordinary-language lower
bound and not an obstruction to exact offsets, coupled cuts or a
source operation. The frozen offset witness demonstrates why keeping
actual residue positions changes the information consumed.
