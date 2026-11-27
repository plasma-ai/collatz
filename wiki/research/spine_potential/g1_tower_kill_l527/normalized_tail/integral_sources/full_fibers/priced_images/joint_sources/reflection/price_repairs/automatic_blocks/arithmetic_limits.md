---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/arithmetic_limits
desc: |
  Formal shift independence, phase counterexamples and endpoint heights delimit the surviving arithmetic gap.
tags: []
sources: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/arithmetic_limits

***

## Fixed common-base linear closure

Let F(Q,u)=sum_(r>=0) epsilon_r Q^(r^2)u^r, with nonzero signs
epsilon_r. If rational c_i are distinct modulo two and d clears
their denominators, the series F(Q,Q^c_i u) are linearly independent
over Q(Q^(1/d),u).

To prove this, write Q=t^d and clear a proposed relation to polynomial
coefficients in t,u. A term from u^b F(Q,Q^c_i u), in coefficient
u^n, has t-exponents

    d*n^2+d*(c_i-2b)*n+constant.

Distinct pairs (i,b) have distinct slopes c_i-2b. For sufficiently
large n the finite exponent ranges are disjoint. Within each range
is a nonzero polynomial multiplied by epsilon_(n-b), so cancellation
is impossible. Negative powers can first be cleared by a common monomial.

For Thue signs, binary descent of state c gives c/2 and 1+c/2 at
base (Q^4,u^2). Starting at zero produces arbitrarily many distinct
dyadic states in [0,2). Thus no fixed finite rational-linear
common-base span contains all these states. Nonlinear relations,
different argument maps, an infinite system with priced auxiliaries,
and relations after numerical specialization are outside this theorem.
It is not a prohibition on every finite Mahler system.

The exact first test takes c=0,1/2,1,3/2, Q=t^2, coefficient
degree at most four in u, truncation at 64 and t=2 modulo 1000003.
The 64 by 20 matrix has rank 20. The infinite conclusion rests on
the disjoint-exponent proof, not on this finite computation.

## Root-of-unity infinite rank has limited scope

For m>=2 the sequence w_j(zeta_m,X) at generic X is not C-finite.
Otherwise specialize a generic-X recurrence at two ordinary X values
away from its finitely many poles and subtract. C-finite sequences
are closed under subtraction, so zeta_m^p_j would be C-finite.
A finite-valued C-finite sequence is eventually periodic: its finite
set of recurrence states evolves deterministically. Ratios would
make zeta_m^d_j and then tau(j) eventually periodic.

If tau had eventual period P, then for large k,
tau(2^k-P)=tau(2^k)=1. But tau(2^k-P) is congruent to
k-s_2(P-1) modulo two, which alternates. This is a contradiction.
The argument gives no upper bound for multiplicities of selected
finite determinants. L3326 exhibits such multiplicities directly.

At Q=1, w_r=X+1-2^(r+1), so every pencil has rank at most two
and (Q-1)^(n-2) divides its determinant for n>=2. The homogeneous
value Phi_1(3,2)=1 supplies no independent odd dividend.

## Phase-periodic modulo every modulus does not mean countable

For arbitrary binary b_j, let k(j) be the largest positive k with
k!<=sqrt(j), and put d_j=6+j+k(j)! b_j for j>=1, with fixed d_0.
This gives an uncountable family. For every fixed m, eventually
d_j=6+j modulo m, so p_j modulo m is periodic with period dividing
2m. Distinct choices of b_j give distinct depth tapes.

Since d_j=j+O(sqrt(j)), run-start scores tend to minus infinity;
future maxima exist. In a unit-gap reset word, comparison with the
next run start forces a present-dominated residual depth r to satisfy
5r>=3d_(j+1)-2. Hence these are formal H1 words. No integer realizer
is supplied. A bounded binary-perturbation hypothesis would be a
different restriction and is not refuted by this example.

The finite generator called rand1 in the exploratory comparison uses
floor((Aj+B)/2^16) modulo two with A odd. It has period 2^17; its
finite data do not describe a genuinely aperiodic input.

## The fixed-term S-unit rewriting fails its bounded-height input

Under a hypothetical positive integer realizer of the unit-gap Thue
tape, the literal reset identity is

    2^T_i M_i=3^S_i M+E_i,
    E_(i+1)=3^d_i E_i+2^T_i,
    T_i=S_i+i+d_i-6,

where M_0=M, E_0=0 and S_i=sum_(j<i)d_j in this paragraph.
For i>=1 the endpoint
M_i is odd and nonzero modulo three, so the whole M_i is its
positive {2,3}-free part. The ordinary series E_i/3^S_i converges
to a finite positive beta. For M>0 the same identity therefore gives

    log2 M_i=(log2(3)-1)S_i-i-d_i+6+O_M(1)
             =((log2(3)-1)/2)i^2+O_M(i).

The nonunit endpoint height is unbounded and quadratic. Expanding
E_i instead gives i separate {2,3}-unit terms. Grouping them does
not give bounded-height coefficients. Thus the direct fixed-term,
application fails its bounded-nonunit-height hypothesis. A theorem for
growing term count remains a separate possible input; none is used here.

Finally, known calibrated payment is not exclusively cyclotomic:
L3335's proof uses a formal Q-power dividend and a unique least tail
term, without a premise from L3303. Neither that three-phase identity
nor the one-phase product-formula comparison proves arbitrary-H1
source height. No failed finite grid supplies a general prohibition.
