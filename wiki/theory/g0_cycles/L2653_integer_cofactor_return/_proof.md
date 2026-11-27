---
name: theory/g0_cycles/L2653_integer_cofactor_return/_proof
desc: "A complete finite integer-return procedure retains actual valuations, full closure and monotone partial rows. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2653_integer_cofactor_return/_proof

***

Composing K rows gives D*Z_i as a sum of positive fixed weights
times the forcings 2^h_j, with D=2^A-3^K>0. The same weights with
unit forcing give D*B_i. Thus B_i<=Z_i<=4B_i; for integer Z_i
this is the stated closed integer box. The ordinary near-cell
inclusion uses L2643, not a converse identification of every return
with a canonical near-cell source.

Put F_v(Z)=(3Z+2^nu_2(Z))/2^v on positive integers for which
nu_2(Z)<=2 and the quotient is integral. Its domains and values are:

| v | allowed r modulo 8 | F_v(r), in order | increment for Z -> Z+8 |
|---|---|---|---|
| 1 | 1,2,3,4,5,6,7 | 2,4,5,8,8,10,11 | 12 |
| 2 | 1,2,4,5,6 | 1,2,4,4,5 | 6 |

These tables include each period seam and prove that F_v is
nondecreasing on its whole partial domain. It is not strictly
increasing: inputs 4 and 5 can have the same image.

Let D_v(L) be the least allowed input >=L and let
I_v(Y)=min{Z in the domain: F_v(Z)>=Y}. If
F_v(8q+r)=c_v*q+d_(v,r), q>=0, then

    D_v(L)=min_r [8*max(0,ceil((L-r)/8))+r],
    I_v(Y)=min_r [8*max(0,ceil((Y-d_(v,r))/c_v))+r].

Initialize L_i=ceil(B_i), U_i=floor(4B_i). For every cyclic edge
i -> j=i+1 apply the following updates, requeuing affected edges:

    L_i <- max(L_i,D_(v_i)(L_i)),
    L_j <- max(L_j,F_(v_i)(L_i)),
    L_i <- max(L_i,I_(v_i)(L_j)).

Any actual return remains above L throughout. Domain rounding
preserves this invariant. Forward propagation preserves it by
monotonicity. Backward propagation preserves it because the actual
input is one allowed input whose image is at least L_j. Thus a
bound exceeding its U certifies emptiness.

Every effective update raises an integer bound. Without an
emptiness certificate there are at most sum_i(U_i-ceil(B_i)) total
unit increases. A fair queue therefore stops. At a nonempty fixed
point every L_i is in its row domain. The forward inequality gives
F_(v_i)(L_i)<=L_j. The backward inequality and monotonicity give
F_(v_i)(L_i)>=L_j. Hence the lower endpoints form an exact return.

To decode a return, h_i=nu_2(Z_i) makes x_i positive odd. Its exact
row gives 3x_i+1=2^e_i*x_(i+1), so e_i=nu_2(3x_i+1)>=1.
The exponent sum is A. The cycle cannot consist of 1 because that
would give A=2K. If its primitive period were a proper divisor,
both K and A would share the repetition factor, contrary to
coprimality. No target integrality is assumed at any point.

## Finite verification and limitations

The direct method enumerates each integer Z_0 in its interval,
then uses its actual valuation and every exact row. It checks
232962 starts in all 817 stated cells, with no return. An independent
algorithmic route applies the proved bound updates to the same cells
and also empties every box. Both implementations are author checks,
not independent mathematical review.

The propagation uses 9671508 bound updates in these cells; (306,485)
alone uses 9437617, ending with phase 55 lower bound 325001 above
upper bound 324999. No speed claim or useful asymptotic bound is
inferred. The invariant only proves finite termination; a fixed point
would be a cycle, so termination does not prove uniform emptiness.

The exact generalized row implementations retain 3x-1 cycles through
5 and 17 and 5x+1 cycles through 13 and 17, as well as the respective
small fixed controls. Negation gives the negative 3x+1 controls while
retaining the sign. These checks prevent a false universal exclusion
from being inferred from monotonicity and positive inverse weights.

For changed positive forcing, the global integer row monotonicity
can fail. At b=5, inputs 4<5 have numerators 32>20. The ordinary
unit forcing and integer spacing are actual inputs to this proof.
The missing theorem is uniform emptiness for the ordinary partial
maps, or a lower-original-rank construction from a surviving source.
