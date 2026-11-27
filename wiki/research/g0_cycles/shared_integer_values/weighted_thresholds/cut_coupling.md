---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling
desc: Collective incidence matching, unequal affine weights and literal-unit completion repair finite local failures while leaving the nonzero strict-cut supplier open.
tags: []
sources: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling

***

Keep one connected positive unit source, with the same actual y_i in
both equations 2^e_i*y_(i+1)=3*y_i+1. A balanced integer vector
c gives a weighted rank cut F=sum c_i*y_i: in sorted coordinates,
F is the sum of cumulative coefficient weights times adjacent gaps.
Neither the weights nor the strict real window may be discarded.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts|collective
two-incidence construction]] gives divisibility by a smooth modulus M.
Its incoming and outgoing histograms are matched separately; their
pairings need not agree. A certified cut satisfies |F|<M, including
F=0. Integrality then forces zero. The remaining supplier must force
a nonzero value, an inadmissible root or incompatible certified equations.

## Overtaking is necessary, not a classification

Consider a matched cut whose required contexts all lie in one forward
arc from a, of exponent sum S_A. Suppose its affine form A*x+B is
strictly signed on x>0 by A,B of the same weak sign, not both zero,
and its actual magnitude is below its modulus M. Let
r=[y_a]_(2^(S_A+1)) be the least nonnegative dyadic representative.
Then r>y_a.

Otherwise r is a positive odd integer following that whole arc. The
incoming and outgoing contexts give the cut an integer value divisible
by M at r. Its strict sign makes its magnitude at least M. Monotonicity
in the signed affine coordinates then gives magnitude at least M at
y_a, a contradiction. If some incoming contexts lie outside the arc,
one must shorten their common depth and use the resulting smaller
modulus; the original bound cannot simply be reused.

For a positive rational x of odd denominator, its least dyadic
representatives increase with precision. They remain at most x at
every precision exactly when x is an integer: bounded representatives
eventually stabilize, and their difference from x is divisible by
arbitrarily large powers of two. This arithmetic criterion is not
a converse construction theorem for any specified cut family.

For example, the unit word (1,1,3) has vertices (19,31,49)/5 and
finite overtaking at every anchor, but all joint one-edge classes
are singletons. It has no nonzero balanced cut supported in one such
class. The coarser literal residue pair y_1-y_0=12/5 repairs it;
at anchor zero its form is (x+1)/2 and its modulus is twelve.

A sound certificate must be absent on every hypothetical integer
countercycle. That fact does not prohibit proving its existence from
the same hypothesized cycle and obtaining a contradiction. A necessary
overtake condition does not classify orbit-conditioned nonlinear
threshold constructions. The scopes of L2182 and L2905 remain unchanged.

## Coupling a given affine pool

[[theory/g0_cycles/L2593_affine_cut_coupling/_index|L2593 gives the exact
two-vector all-anchor criterion]]. At a fixed anchor, two independent
affine forms suffice to give a nonzero constant linear combination;
clear rational denominators to use integer weights. More than two
freely weighted forms add no linear power at that anchor. Equal-weight
or small-weight searches can miss this conclusion.

For independent vertex vectors c,z the determinant recurrence is

    (3/2^e_a)*H_(a+1)-H_a=(rho-1)*(c_a*f_z-z_a*f_c),
    H_a=A_(c,a)*f_z-A_(z,a)*f_c,
    rho=3^K/2^E,       f_c=sum c_i*y_i.

Some anchor has independent forms exactly when their two actual values
are not both zero. Reanchoring distinct vectors can help even though
rotating a single equation adds only the complete closing defect. The
criterion accepts a pool whose certified values all vanish. It is a
consumer, not the missing global supplier.

## Explicit finite repairs

For each row below, take K ordinary odd rows from the stated seed and
close that exponent word rationally. Each source is primitive with
gcd(K,E)=1 and all values above one. For the first three, K=29,E=46
and reduced denominator q=1738366812781; the fourth has K=46,E=73
and q=581794846086789331463. Two simple certified cuts, with the
weights shown, give these same-sign forms. Supports and moduli are
retained in the input.

| Seed | Anchor | Weights | Numerator U*x+V | Denominator |
| --- | --- | --- | --- | --- |
| 573 | 8 | (1,-2) | -55119347505*x-24729565936743 | 2^45 |
| 903 | 7 | (2,1) | 63997280118*x+35756650530162 | 2^45 |
| 3073 | 22 | (3,-7) | -9338585709*x-21480410703837 | 2^45 |
| 2043 | 0 | (1,1) | 13725582581540853*x+414680492554941276105 | 2^64 |

For seed 3073 the cuts are C=y_12+y_21-y_8-y_22 and
H=y_12+y_28-y_23-y_27. Their values are 151958218752/q and
266566554072/q, both strictly between zero and their modulus twelve.
An integer source would force both to vanish; the displayed 3*C-7*H
cannot vanish at a positive anchor.

Separate incidence histograms also provide single-cut repairs of arity
four on the first three words, without increasing arity:

| Seed | Positive phases | Negative phases | Anchor | Numerator | Denominator |
| --- | --- | --- | --- | --- | --- |
| 573 | 1,16 | 14,18 | 2 | 29285056305*x+43317484946733 | 2^45 |
| 903 | 6,10 | 13,19 | 14 | 127766321919*x+44795542209543 | 2^45 |
| 3073 | 0,20 | 1,23 | 2 | 87944451003*x+6273718615557 | 2^44 |

Each has modulus twelve. The last cut has incoming histogram {1,2}
and outgoing histogram {1,2}, with different joint pairings. Imposing
one identical local class would omit it. These seven witnesses are
reconstructed by the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|shared
evidence entry point]], not accepted from a search log.

## Ordinary levels and their weighted repair

Suppose an ordinary prefix starts at t and its closed rational word
starts at t+epsilon. A local cut has F(x)=A*(x-t)+k*M. For a
fixed finite pool and sufficiently small nonzero epsilon, the strict
condition |F(t+epsilon)|<M holds exactly for k=0 or for |k|=1
with k*A*epsilon<0. The second alternative is a neighboring level
entering the strict window. If the ordinary endpoint is t+delta and
the full slope is rho<1, closure gives epsilon=delta/(1-rho).

[[theory/g0_cycles/L2594_simple_boundary_pool_obstruction/_index|L2594
shows that local zero density need not supply this neighboring slope]]
at simple arity at most six. The 37-row prefix from 31 to 53 has
1308 collided ordinary levels but no inward adjacent level on its
positive side, among all the specified histogram classes. The
coprime closed witness has K=9520,E=15089. An additional retained
witness appends 8817 ones and one exponent 5160, giving K=8855,
E=14035 and gcd(K,E)=35; both lie in the same proven one-sided
neighborhood of 31. Neither is an integer countercycle.

Integer weights repair the failure within that prefix. In general,
if C=A*(x-t), H=B*(x-t)+M and A>0, choose an integer n>B/A.
Then H-n*C has value M at t and negative slope. For sufficiently
small positive epsilon, both C and H-n*C lie in (0,M), with
determinant A*M. In L2594, C=y_1+y_17-y_12-y_36,
H=y_12-y_17, and n=9. This retains both incidences and leaves
the fixed simple-coefficient family. It does not prove the required
strict size or nonvanishing on every closed source.

## A literal-unit constant completes a nonzero input

[[theory/g0_cycles/L2595_literal_unit_cut_completion/_index|L2595
constructs a balanced constant from the literal rows]]. If e_i=1 and
e_j=b>=2, then

    J=(2^b-3)*(2*y_(i+1)-3*y_i)
        +(2^b*y_(j+1)-3*y_j)=L,       L=2^b-2.

For a balanced cut with 0<F<M, the two balanced forms L*F and
M*J-L*F lie in (0,L*M) and sum to L*M. If F is divisible by M
on an integer realization, both completed cuts are divisible by L*M.
This makes a positive constant contradiction explicit; the original
nonzero small cut already suffices to exclude integrality. The
construction does not manufacture its nonzero input.

In the 31 prefix, J=-3*y_0+2*y_1-3*y_4+4*y_5=2. The input C
above gives 2*C and 12*J-2*C, each in (0,24) on the two closed
shadows. At the ordinary start C=0, however, the complement equals
24 exactly. This is the surviving equality case.

For multiplier m and offset d, rows with 2^a<m<2^b instead give
J=(2^b-m)*R_i+(m-2^a)*R_j=(2^b-2^a)*d. The negative-unit
controls have negative constant. The multiplier-five controls admit
the generic identity but no nonzero small integer input. The trivial
cycle has no straddling pair. For positive offset q, clearing the unit
normalization scales both cut values by q while leaving L*M fixed:

| Word | L*M | Unit-normalized pair | Integer-cleared pair |
| --- | --- | --- | --- |
| offset-five, three states | 72 | (72/5,288/5) | (72,288) |
| offset-five, seventeen states | 24 | (96/5,24/5) | (96,24) |
| offset-59, six states | 48 | (192/59,2640/59) | (192,2640) |

The cleared values are nonzero multiples of L*M and fail the strict
bound. No control is excluded. Integrality enters when the same actual
integer vertices make a divisible small value zero, not through
independent endpoint residues or a rational relaxation.

## Exact remaining link

The weighted repairs invalidate exhaustion inferred from single-class,
equal-weight or fixed-simple-arity searches. They give a tested
construction family, not a uniform exclusion. The remaining input is
a selection and strict-size argument that forces a nonzero balanced
cut on every hypothesized nontrivial integer unit cycle, or rules out
the case where all certified inputs vanish compatibly. The unit constant
and the affine-rank identity do not supply that input. Proving a suitable
supplier may itself prove nonintegrality; it need not assume a separate
nonintegrality theorem first.

The next construction test is source-conditioned selection with unequal
weights and collective incidence matching, retaining the literal constant
and explicitly treating exact zeros. Its finite witnesses show that this
broader family repairs the named failures. No bound on the needed
coefficients or all-word nonvanishing theorem is established. The separate
coupled-endpoint zero-exclusion gap in L2588 remains target-equivalent.
All results here are author-recorded; L526 is open.
