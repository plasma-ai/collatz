---
name: theory/g0_cycles/literal_compensation/L10614_block_commutator_admission/_proof
desc: "An exact weighted block commutator characterizes native admission after literal block swaps, retaining every determinant prime power."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10614_block_commutator_admission/_proof

***

The two block carries are

    C(UV)=Y_V*c_U+X_U*c_V,
    C(VU)=Y_U*c_V+X_V*c_U.

Their difference is the displayed kappa. Placing the blocks after a
prefix of total S and before t letters multiplies this difference by
2^S m^t. This multiplier is a unit modulo d, since d divides the odd
determinant and is coprime to m. Source admission gives d|C(e), so
target admission is equivalent to d|kappa. For disjoint swaps the
prefix totals and suffix lengths of the other swaps are unchanged;
the weighted differences therefore add exactly.

For any positive exponent word the cyclic formula gives native root
b0*C(target)/D. Admission makes it integral. Every rotated phase is
also integral: the row expresses it with power-of-two denominator,
while its rotated carry expression has odd denominator dividing D.
The reduced numerator and denominator of every carry phase are odd,
so its exponent is the exact valuation. Positivity follows from b0/D>0
and positive carries. The last row is included in the cyclic formula.
None of these facts forces a strict primitive-period/maximum drop.

The unequal-arc witness L10608 has c_V=395,c_W=1,
X_V-Y_V=781,X_W-Y_W=1, so kappa=-386=-2*193. Its prefix has total 12,
giving -193*8192. This is an illustration, not a premise of the identity.

A paired adjacent-letter example uses

    e=(1,1,2,1,5,3,1,3,2,1),
    f=(1,1,2,1,3,5,1,3,1,2).

The changes at positions 4 and 8 are-62208 and-262144. Their sum is
-181*1792. The carries 1430081 and 1105729 are both divisible by 181.
At native offset 5467, D=181*5467, both words give ordinary primitive
ten-cycles; their maxima are32471 and 27935. These facts are explicitly
replayed by the cyclic-anchor search. The witness shows compensation
at an already admitted primitive factor; it is not an ordinary-unit
source or a universal supply theorem.
