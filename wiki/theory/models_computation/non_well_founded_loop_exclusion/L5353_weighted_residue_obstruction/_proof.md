---
name: theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/_proof
desc: "Primitive aggregate support, finite exact carry ranks, and incompatible leading-unit and dynamic inequalities."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/_proof

All residue arguments below are taken modulo m. Matrices act on column
vectors. A word is read from left to right, so its last digit acts last.
Set S=F+T and V=A+B+C.

## Weak carries are exact

Sum the six entrywise weak carries. Their left sides sum to P=VS and
their right sides to Q=SV, giving P>=Q>=0. For every k>=1, cyclic
invariance of trace gives tr(P^k)=tr(Q^k).

Every column of P contains the edges j -> 6j+d for all 0<=d<6, with
positive weights. After k steps these include every offset from 0 to
6^k-1. Hence P^k is strictly positive once 6^k>=m, and P is irreducible.

If P_ij>Q_ij, follow a positive path in the support of P from i back to
j. Together with the edge from j to i it gives a closed-walk term in a
trace. Its product for P is strictly larger than for Q; every other
closed-walk product for P is at least the corresponding product for Q.
This contradicts equality of the traces. Thus P=Q. The six carry slacks
are entrywise nonnegative and sum to zero, so each is zero.

## The finite real solution space

Both words in each carry have the same residue endpoint from every
starting j. Each column has only one positive entry, so equality is
equivalent to equality of the sums of the two log weights. The six
literal equations, for every j, are

    w_f(j)+w_0(2j)   = w_0(j)+w_f(3j),
    w_f(j)+w_1(2j)   = w_0(j)+w_t(3j),
    w_f(j)+w_2(2j)   = w_1(j)+w_f(3j+1),
    w_t(j)+w_0(2j+1) = w_1(j)+w_t(3j+1),
    w_t(j)+w_1(2j+1) = w_2(j)+w_f(3j+2),
    w_t(j)+w_2(2j+1) = w_2(j)+w_t(3j+2).

Let D_m be their 6m by 5m integer coefficient matrix. There is always a
solution family

    w_(b,d)(j)=alpha_b+h(bj+d)-h(j).                    (1)

Both sides of a carry telescope to alpha_2+alpha_3 plus the same
endpoint potential difference. This family has dimension m+1. Indeed,
if all its weights are zero, the binary zero digit at residue 0 gives
alpha_2=0. The binary digit edges then make h constant: from residue 0
they reach every residue by reading an ordinary binary expansion. The
ternary zero digit at residue 0 gives alpha_3=0. The only parameter
kernel is thus the one-dimensional space of constant h.

Consequently rank_R(D_m)<=4m-1 for every m. The local evidence uses exact
Gaussian elimination over the prime field with 1009 elements to check

    rank_(F_1009)(D_m)=4m-1

for precisely

    m=1,2,3,4,6,9,12,18,27,36,54,81,108,162.

A nonzero minor modulo a prime is a nonzero integer minor, so the real
rank is at least that modular rank. Equality follows from the upper
bound. Thus (1) is the whole real solution space at each listed modulus.
No interpolation or extrapolation to untested moduli is made.

## The boundary contradiction

At the leading unit a=e_1, the comparison Aa>=Ta has a common residue
endpoint 3 on its two sides. Equation (1) cancels their potential terms
and gives alpha_3>=alpha_2. Similarly Ba>=F^2 a has common endpoint 4,
giving alpha_3>=2 alpha_2. The third boundary comparison is unnecessary
for the contradiction.

Since there are finitely many columns, the two dynamic row comparisons
give log margins delta_e,delta_o>=0 with

    w_f(j)>=delta_e,
    w_t(j)-w_2(j)>=delta_o

for every j. At least one margin is positive under either strictness
alternative in the statement. Evaluate the first inequality at j=0
and the second at j=-1. Their endpoints fix the respective residues,
so (1) yields

    alpha_2 >= delta_e,
    alpha_2-alpha_3 >= delta_o.

Combining these with the two boundary inequalities first forces
delta_o=0 and alpha_2=alpha_3, then alpha_2<=0 and delta_e=0. This
contradicts the required positive margin.

For a strictly positive output row r, conjugate by the diagonal matrix
with entries r_j/r_1. The new output is a positive constant times the
all-ones row, the initial vector is still e_1, the supports are unchanged,
and every entrywise comparison is preserved. This reduces to the case
just proved, including m=1.

## Controls and integrality

The maps preserve the nonzero positive orthant, and a strictly positive
dynamic row difference has positive value on every vector in that
domain. Weak entrywise comparisons remain weak through every subsequent
nonnegative map. Therefore these would be sound loop-exclusion
certificates if the inequalities could be satisfied.

The leading-unit comparisons used above are specific conditions on the
finite canonical integer numeral. Arbitrary rational or 2-adic
itineraries do not provide that initial vector and an exact same-string
return. The obstruction rejects a class of certificates; it does not
prove that the target or either control has no cycles. The
[[research/models_computation/non_well_founded_loop_exclusion/_index|four exact positive control loops]]
would contradict any alleged strict certificate for their respective
rule systems by the same finite-loop soundness argument.
