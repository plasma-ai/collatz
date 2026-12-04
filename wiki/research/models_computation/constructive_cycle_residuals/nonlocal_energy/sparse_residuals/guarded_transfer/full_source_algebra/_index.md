---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra
desc: "Full-rank cycle algebra, irrational conjugate pieces and conditional norm detectors leave literal source selection open."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:56:10Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/_index|evidence/]]: Exact finite replay of algebraic repairs, norm collisions, cylinder witnesses and exploratory spectral displays.

***

The target is exclusion of every nonterminal positive integer 3x+1 cycle.
The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/_index|mixed-fibre argument]] retains one complete
source, its original conductor D=2^A-3^K, all rotations and actual maximal
block quotients. A successful supplier must produce an integer vector v of
even coefficient sum with 0<|v.a|<2, with explicit coefficient costs.
Every coordinate on an ordinary source is an odd positive integer, so that
literal residual would be a contradiction. A rational-source detector is
not this supplier.

## Argument and standing

1. Assume a nonterminal ordinary source and retain its complete list.
   The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|source preliminaries]] give rotations above one,
   4A<7K and an exponent-one unit of image one and mass five.
2. [[theory/models_computation/L9668_full_rank_cycle_order/_index|L9668]] encodes
   all rotations in R_Z=Z[T]/(T^K-2^A), with (T-3)B=F and
   R_Z/(T-3)=Z/D. This works even when gcd(K,A)>1.
3. [[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|L9665]]
   compiles a sufficiently small normalized single or a nonzero pair after
   exact zero removal to a literal even-sum vector, with source-window costs.
4. **[GAP 1.]** Force such a single or pair using the complete source
   recurrence, closure, positive heights and the 3x+1 sign. Neither the
   algebraic encoding, conjugate smallness nor a norm detector supplies it.
5. The literal residual contradicts ordinary integrality. This implication
   is conditional on step 4, which remains equivalent to the target by
   the consumer and vacuity. No weaker-keystone status is claimed.

All retained proofs and finite checks have author standing only. No proof
or refutation of the target is claimed.

## Information retained by the algebra

The Kummer identity with theta^K=2 and n_j=(K-1-j)A+Ks_j is correct,
but its coordinate integrality criterion and full-D norm require a
coprimality restriction. The proof of L9668 gives primitive counterexamples
(1,3) and (1,1,1,1,1,5), and the corrected norm formula. In the exact
census K=2,...,8, K+1<=A<=2K+1, D>0 and gcd(K,A)>1, there are
1389 primitive cyclic representatives; 1167 have integral collapsed beta
but a nonintegral source. The full-rank order loses none of those coordinates.

No selected root satisfying G^K=2 and G^A=3 modulo D is needed.
Direct source recurrence gives

    N_j = 3^j 2^(-s_j) N_0 (mod D).

An actual block quotient has the multiplier 2^(-k_s) times its start.
Thus, for a literal vector v, define lambda_v by summing these multipliers
with its coefficients. Then

    v.N = lambda_v N_0 (mod D),
    v.a is integral iff D' divides lambda_v,
    D'=D/gcd(D,N_0).

On the even-sum band |v.a|<2, integrality is exactly zero: each original
list numerator is odd, v.N is even and D is odd. The unrestricted image
lattice of L9661 gives strict residual existence iff D'>1 under its unit
and block hypotheses. This is not a pointwise equivalence for a restricted
finite pool or horizon, and it is not an impossibility theorem for all
source-dependent linear arguments.

## Conjugate selection and its failed extraction

[[theory/models_computation/L9669_irrational_crossing_components/_index|L9669]]
proves that a sign crossing supplies conjugate components in (-1/3,0)
and (0,2^(-e_j)). On the relevant positive rational class every such
component is irrational. Integer combinations of the source list are
rational. Therefore shrinking one component does not compile a literal
residual. Native integer cycles also have small components, while their
even-sum literal residuals stay outside the strict band.

The complete trace of B gamma_v is exactly v.x. Choosing a useful integer
functional remains a possible route, but nonzero image, even coefficient
sum and literal bounds all need proof after the conjugates are combined.
A proper subset of conjugates need not have integral sum or product.

The replay uses exact integer source recurrences followed by exploratory
192-bit MPFR displays. It includes both calibration words, four native
cycles, terminal repetitions, the noncoprime witness, dilute lengths
5,12,53,306, and the unchanged complete sources of lengths 15601 and
190537. Representative positive-crossing values are:

| Source | Edge | Left component | Right component |
| --- | ---: | ---: | ---: |
| (1,2,2) | 0 | -0.02172365 | 0.06347102 |
| (1,1,3) | 0 | -0.06496261 | 0.06475429 |
| 15601-letter source | 161 | -0.28361142 | 0.07434454 |
| 190537-letter source | 3 | -0.07973646 | 0.38030756 |

These decimals are exploratory, not certified inequalities. The proof of
smallness is L9669. Other coordinates on the large sources have enormous
components, so no uniform bound at every coordinate is supported.

## Norms detect an assumed defect

[[theory/models_computation/L9670_shifted_norm_defect_detector/_index|L9670]]
retains Q(t)=Norm_R(F+t(T-3)). Every ordinary source has D dividing
Q(t) for every integer t. One norm can vanish modulo D because different
unselected roots vanish at different primes; the proof gives the three
D=1631 examples and their exact prime data.

On all 7951 primitive cyclic representatives with K=2,...,10 and the
three weights beginning at ceil(K log2(3)), the full-algebra t=0 test
has eleven nonintegral-source collisions. Adding t=1 leaves the word
(1,2,3,2). Its t=2 norm detects the defect. These counts concern the
full-rank algebra, not a collapsed Kummer norm.

The finite family t=0,...,K-1 detects every defect at a prime p>K.
The proof uses Q(t)=N_0 H(t) modulo p^e with a unit leading coefficient
for H modulo p. It assumes v_p(N_0)<v_p(D). Completeness at smaller
primes is open here; even full completeness would still need an argument
forcing the defect from a hypothetical ordinary source.

Literal outputs on the three D=1631 rational examples remain available:

| Vector | Literal value | Mass | Height | Support |
| --- | --- | ---: | ---: | ---: |
| x_7-5x_0 | 1974/1631 | 6 | 5 | 2 |
| -x_7+9x_0-4x_1 | -14/1631 | 14 | 9 | 3 |
| 4x_6-16x_0+6x_1 | 1250/1631 | 26 | 16 | 3 |

The full-D rounder also succeeds on both calibrations and vanishes on the
terminal source. It detects nonintegrality; it does not force strictness
on the ordinary zero fibre. Fifteen native/repeated sources have divisible
shifted norms for every tested shift, as required.

## Global selection can choose a local formula

[[theory/models_computation/L9671_elevated_local_residual_cylinders/_index|L9671]]
gives a literal cylinder (9,11) for the one-edge formula 28a-18b=a-9,
realized by the complete word (1,1,1,1,1,5). Local strict cylinders avoid
the full integer itinerary lattice, but can lie above earlier admissible
integers. Their formulas need not explicitly contain D or N.

The fixed-window rearrangement failures in the mixed-fibre argument retain
their narrower scopes. They do not forbid selecting another window or a
different source-dependent formula. An argument forcing some actual
coordinate into an applicable strict cylinder is still missing.

## Remaining link and tested continuation

The live question is a deterministic complete-source selection theorem:
force a small normalized single, or positive near-band mass after both
identical-function and distinct-function collisions have been removed,
or coverage by applicable strict source cylinders. All normalized images
on an ordinary source are odd integers, so this requires a genuinely new
inference from closure and positive height. A fixed mixed K-depth proposal
has passing first tests; no universal proof or counterexample is supplied.

Simultaneous source windows and exact height caps remain a possible next
attack. Their first tests include successful moving-anchor repairs of two
complete reordered sources and L9671's elevated cylinder. A full integer
dual functional in the order is another possibility, but isolated conjugate
components fail its literal extraction test. Both continuations must retain
coefficient costs and all original source relations.

Two additional mechanisms have first tests but no forcing theorem. Prime-split
norm selection resolves the three D=1631 collisions and leads to L9670's
conditional detector. Positive digit-set incidence in the full-rank order
has only the finite cell counts above, with no integral sources in those
cells; comparison with the number of words divided by D proves no
distribution bound. Neither experiment is an exclusion argument.

No recognized external open-problem implication is known beyond the
ordinary-source equivalence with L526. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/_index|reproduction account]]
retains the complete finite test domains, exact inputs, controls and limits.
