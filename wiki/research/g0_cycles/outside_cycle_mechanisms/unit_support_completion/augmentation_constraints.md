---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints
desc: |
  Exact Pell-index junction restrictions, two deflation charges and inert ordinary windows delimit the missing cyclic supplier.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints

***

The target is L526: every positive shortcut-Collatz periodic point is 1
or 2. The support is fixed from one hypothetical nontrivial positive
ordinary unit-3 cycle before generation. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|whole product-and-deflation sketch]]
separates accepted supply, rank cost, balanced occupation, endpoint
matching and integral descent. No implication supplies the missing
positive periodic-source acceptance theorem. All elementary results here
are author-recorded; uses of L7856/L7858 and dependent complete lists
remain conditional.

## The quantitative target and the exact charge

Conditional on L7856, the joint-sign consumer
[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]]
requires more than

    C(r,b)=sum_(d=0)^min(r-1,b-2) binom(b-2,d)*2^(r-d-1)

distinct eligible rows at actual scalar rank r and signature count b,
with its two forced classes distinct. Both costs must be recomputed after
augmentation. No source-dependent lower count meeting this target is held.

For pairwise-coprime whole states,
[[theory/g0_cycles/unit_support/L7889_deflation_charge_characters/_index|L7889 gives two independent rational charges]].
An odd deflation with input and output square divisors W,Z and state
difference c has charges 2*sum c and 2*b.c. Equal degree alone does
not retain the source rational span: a=(1,2,3), c=(1,-1,0) has second
charge -2. At most two whole-state directions can be added, but partial
state factors also occupy a space of dimension sum_i(omega(n_i)-1).
This is an exact cost statement, not permission to ignore new signatures.

For aggregate length N, rational balance needs sum c=0. Integer balance
also needs N+2*sum i*c_i=0 modulo k. The example k=3,c=0,N=1
has only H=(1/3,1/3,1/3). The exact mean defect is s=2*b.c,
in (2g/k)*Z where g=gcd_i(A-k*a_i). These algebraic conditions
neither force accepted rows nor impose nonnegative occupation.

For a prime-balanced family of eligible signed rows, multiplication gives

    sum E-N*log_2(3)=sum log_2(1+epsilon/(3u))=(N/k)*delta+s,
    delta=A-k*log_2(3).

This is an equality. If its word has an all-positive normalization with
harmonic mean H' and minimum m', the value lies strictly between

    (3m'/(3m'+1))*N/(3*ln(2)*H')
    and N/(3*ln(2)*H').

Apply x/(1+x)<ln(1+x)<x to each x=1/(3n'). These bounds give
an approximate harmonic-mean comparison with the source, not an exact
sign equivalence based on harmonic means alone. For s<0, positivity
forces N>k*abs(s)/delta; for s>0 the upper bound forces
N>3*ln(2)*s*H'. Neither inequality selects a row or cancels a conductor.

## The all-odd first layer

[[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_index|L7888 narrows the exceptional cyclic dependence]]:
it needs at least two powerful nonsquare states and at least two cuts i
whose squarefree parts q_i divide rad(j_(i-1)*j_i). A sign-changing
cut needs q_i dividing rad(gcd(j_(i-1),j_i)). All indices are full
odd indices greater than one. If all are powers of one fixed prime,
the new columns are independent, retaining the balanced mean A/k.

The formal pattern

    N=(3,4,4), U=(1,4,0), V=(1,0,2), N=U+2V

satisfies parity and the retained-prime constraints but is excluded by
[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_index|L7890's literal growth theorem]].
Every actual all-odd dependence has one coefficient sign and gives positive
prime balance. The index-77 lift of 7->11 still supplies two actual consecutive
powerful nonsquares, without a cycle or the neighboring full indices.

The remaining mixed-index compatibility input is **unknown**: at least two
unequal proportional endpoint junctions in opposite ratio directions must
satisfy the simultaneous Chebyshev equalities, literal successors, coefficient
return and both dyadic and 3-characters. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|exact junction analysis]]
retains the finite boxes, primitive-prime overlap and full balance-cone tests.
These narrow the real exception without proving global incompatibility.

Even a complete first-layer incompatibility theorem would leave the
no-square/all-fundamental, shared-prime and later-generation counting branches.
The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|literal fixed-seed alternative]]
supplies degree-zero positive dyadic charge and actual balanced occupation
without first generating a nonfundamental parent. Its open link is full
conductor divisibility of source-conditioned rearrangements.

## Index conventions and heavy accepted parents

For odd X_1 and odd j=2h+1 in the odd-X Pell subgroup,

    W_j=U_h(X_1)+U_(h-1)(X_1),
    Z_j=U_h(X_1)-U_(h-1)(X_1),
    t=t_1*W_j^2,  t+1=(t_1+1)*Z_j^2.

Here U is the second-kind Chebyshev polynomial. Recurrence modulo 2
and 3 shows that odd unit-3 eligibility and orientation are preserved
exactly when the base is eligible and 3 does not divide j. A full even
index can instead arise from an even fundamental X and gives the
separate square-splitting branch of L7884.

An even index in the odd-X subgroup makes t+1 an odd square. It
excludes unit-3 eligibility because that entry cannot have 3-valuation
one; it does not force dyadic exponent zero. The pair (8,9) has
dyadic exponent three and fails because v_3(9)=2. Multiplier-five
eligibility permits odd index three: 5*289-1=4*361.

For a pairwise-coprime squarefree cyclic source, an accepted source
product with all abs(g_i)<=1 has squarefree odd endpoints. An odd
nonfundamental index would require a nontrivial square divisor and is
impossible. A square-splitting successor would have to be one; since
the positive g_i then vanish and sum g_i=0, all g_i vanish. This
would require constant integer coefficients of weight one, impossible
for k>=2. Thus an escape requires a heavy accepted parent. Odd
deflation requires heavy coordinates on both sides; a square split
instead requires all positive g_i even. Neither condition forces a parent.

One must retain orientation in size estimates. The negative index-five
row 3*7921-1=2*11881 has fundamental input one and endpoint factor
89. Its 3-input entry 23763 is below 256*3^5=62208, refuting the
extension of that positive-orientation lower bound to both signs.

Conditional on L7856 section 3, all neighbors on primes through 31
number 482, with maximum lower entry 1611308699. Their 86 eligible
rows split 45 positive and 41 negative. All have odd-X index one;
twelve have full even index two. Thus the absence of eligible odd
endpoint powers on this support uses that complete-enumeration premise,
not merely a bounded smooth-number scan.

## Exact inert and successor tests

The positive ordinary path 31->47->71->107->161 has support
{2,3,7,23,31,47,71,107}, fixed before considering products. Its
conditional complete support list has 34 neighbor pairs and seven
eligible rows. Only its four originals belong to the integer weight-one
coset; all have full index one. The other rows are positive 1->1 and
negative 1->1 and 31->23. Thus arbitrary coefficient size and subsequent
Pell deflation do not escape this path's coset. This refutes a generic
positive-window supplier, not a periodic-source supplier. The constant
exponent path has coincident forced signatures, so the distinct-class
formula C(r,b) is not applied to it.

A separate ordinary path with exponents (1,1,4) is

    391757527 -> 587636291 -> 881454437 -> 165272707,
    7*7481^2,    11*7309^2,  17*4157*12473, 251*523*1259.

Its first row deflates to 7->11 with ratio 22/21. The desired
successor 11->17 has ratio 34/33 and uses only original primes.
Nevertheless exact valuation ranks are three for the original ratios,
four after adjoining 22/21, and five after adjoining 34/33. Full
support therefore does not supply this successor even in the augmented
rational span. This rank test has no enumeration dependency.

## Changed conductors and other mechanisms

[[theory/g0_cycles/unit_support/L7887_integral_word_exchange/_index|L7887 supplies the general coupled changed-conductor identity]]:
for arbitrary blocks v,z, integral base n and R_y=c*C(y)-d_y*n,

    K=Y_z*R_v+X_v*R_z, D'=X_v*X_z-Y_v*Y_z, n'=n+K/D'.

Its ordinary integrality condition is D' dividing K. The controls
recover the supported negative cycle (5,7) from n=17, recover
(17,43,27) from multiplier-five n=13 with new primes 17,43, and
reject the offset-47 insertion at D'=13. No source-forced accepted
family satisfying the changed-conductor condition is constructed.

There is an elementary multiplicative independence fact for distinct
quadratic classes. Put epsilon_t=sqrt(t+1)+sqrt(t) and
alpha_t=epsilon_t^2. For d=sqf(t(t+1)), alpha_t is a positive
norm-one unit in Q(sqrt(d)). In the multiquadratic field generated by
the square roots of support primes, a conjugation sends alpha_t to
itself or its inverse according to the nontrivial character chi_d.
Given one alpha per distinct d and a multiplicative relation, multiply
its Galois conjugates with weights chi_d. Character orthogonality
gives alpha_d^(|G|*e_d)=1, hence e_d=0. Squaring handles the
epsilon_t. The exact character Gram tests are [4] for the trivial
positive control and diag(16,16) for the two negative rows through 5.
Pure multiplication cannot create a different quadratic class; nonlinear
ratio constructions and a source-forced accepted supply remain separate.

The special unit conductors have an elementary classification. If
2^A-3^N=1, reduction modulo 3 makes A even; the coprime odd
factors 2^(A/2)-1 and 2^(A/2)+1 are powers of 3, forcing (N,A)=(1,2).
If 3^N-2^A=1 and N is odd, reduction modulo 8 gives A=1,N=1;
for even N, the factors 3^(N/2)-1 and 3^(N/2)+1 are powers of
two differing by two, giving (N,A)=(2,3). Thus forcing unit positive
conductor would produce only the trivial normalization. No source
balance law forces that conductor. The ordinary controls have conductors
1,-1,-139,3,3 in the order T1, M5, M17, F13, F17.

An illustrative scale test reads the expression in section 2, Corollary
2.3 of the primary transcription
[[../library/matveev_2000_linear_forms/_index|Matveev's linear-forms source]].
Its theorem is not rederived or used as a premise. On the tested rows,
the formal real-rational expression has loss above 900000000 even on
the trivial control, whereas the actual negative logarithm of the small
logarithmic form is less than five. This test does not rule out refined
effective methods; a per-support height estimate still lacks a
source-forced support budget or accepted count.

## Evidence and standing

The [shared exact evidence](../../../../theory/g0_cycles/unit_support/L7888_pell_index_junctions/evidence/_index.md)
rebuilds the junction boxes, literal large row, scalar characters,
integer charges, ordinary controls, two conditional full support lists
and the changed-conductor examples. Every universal elementary assertion
has its written argument; finite checks are not extrapolated to sources
they do not enumerate. No claim settles L526, supplies a strictly weaker
independently confirmed keystone, or raises an independent tier.
