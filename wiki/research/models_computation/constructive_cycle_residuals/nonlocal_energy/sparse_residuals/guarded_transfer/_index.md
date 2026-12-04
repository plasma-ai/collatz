---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer
desc: "Mixed affine families retain exact zeros and literal costs; complete-source strict-band selection remains open."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-29T07:25:35Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index|evidence/]]: Self-contained original inputs and optimized-Python-safe full replays for guarded residuals.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/fixtures|fixtures]]: Exact guarded channels, source-local literal costs, native controls and a compressed shadow first test.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/_index|full_source_algebra/]]: Full-rank cycle algebra, irrational conjugate pieces and conditional norm detectors leave literal source selection open.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/_index|mixed_fibres/]]: Mixed affine images and exact zero-subtracted pair counts repair finite horizon failures; ordinary source selection remains open.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|source_window_selection/]]: Record caps, exact two-sided compilers and repeated-block residuals narrow source selection but retain the closed ordinary zero fibre.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/two_fibres|two_fibres]]: A guarded pair-of-pairs certificate gives two strict band events after exact zero-fibre subtraction.

***

The target is exclusion of every nonterminal positive integer 3x+1 cycle.
Retain one complete primitive exponent word e, its original positive
D=2^A-3^K, every rotation x_i=rho_i/D and every maximal-block quotient
q_s=(x_s+1)/2^k_s. All coordinates of an ordinary source are odd positive
integers. The literal contradiction requires an integer coefficient
vector v of even sum with 0<|v.a|<2, with its coefficient costs explicit.

The ordinary-source preliminaries are elementary. Excluding the terminal
cycle leaves odd rotations x_i>=3. Multiplying the source equations gives
2^A=product_i(3+1/x_i), and (10/3)^4<2^7 implies 4A<7K. If every
exponent were at least two, each step would strictly decrease a rotation
greater than one, contradicting closure. Finally a maximal block obeys
3^k q_s=2^(e-1)x_(s+k)+1 with e>=2. Its right side is odd integral,
while q_s has only a power of two as a possible denominator. Therefore
q_s is an odd integer. This is where one ordinary source provides the
integrality of the entire allowed list, including its quotients.

## Current argument

1. Assume a nonterminal ordinary cycle. All its rotations exceed one;
   the usual elementary source inequalities give 4A<7K, and an
   exponent-one edge supplies a literal unit u of mass five.
2. [[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|The complete rational counterexample]] refutes the stronger
   bounded supplier PS OR PS_3, even with all quotients and unique
   factors of length L*. The repair below permits growing coefficients;
   this counterexample alone does not refute bounded quadruple alternatives.
3. [[theory/models_computation/L9662_guarded_affine_orbit_selection/_index|The guarded affine theorem]] gives a family with no zero
   fibre, for each coordinate and each nonzero shift a-1 or a+1.
   Its exact minimum norm is the least centered orbit magnitude m
   divided by the original D. Mass, height, support and a coefficient
   attaining that minimum are explicit. The broader
   [[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|mixed affine constructor]] permits both primes and retains its
   exact zero parameter. Two supplied normalized images can also give a
   literal residual, after equal-image pairs are subtracted exactly.
4. **[GAP 1.]** Force a small normalized image or a nonzero normalized
   pair gap below two somewhere in the complete source, using its
   recurrence, positive heights and closure. Pointwise one-channel
   forcing is false even with unbounded mixed parameters. On an
   ordinary source every normalized image is an odd integer, so the
   required theorem must exclude simultaneous source-wide avoidance.
5. [[theory/models_computation/L9663_source_local_smooth_division/_index|Two-sided source division]] compiles a successful family
   member to an even-sum literal vector of image in (0,1), with
   support at most five and costs determined by the chosen windows.
   A difference of two lifts at one channel uses at most seven rotations.
   [[theory/models_computation/L9661_balanced_residual_interface/_index|The balanced interface]] can also set its coefficient sum
   to zero while preserving its image at an explicit additional cost.
6. Such a literal image contradicts the ordinary integrality in step 1.
   GAP 1 is not proved by the finite constructions. Its unrestricted
   ordinary version is equivalent to cycle exclusion by this consumer
   and vacuity, rather than a strictly weaker keystone.

## The source-dependent next link

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|source-window selection argument]] gives record caps, an explicit
two-sided literal compiler and a recurrence-dependent pair bound after
subtracting every zero collision. Repeated expanding blocks supply
another positive residual. Complete source counterexamples delimit both
short-window coverage and unrestricted repetition coverage. The closed
ordinary-source branch remains the missing universal input.

For each rotation the two shift numerators obey

    2^e (rho_next+D)=3(rho_i+D)+(2^e-2)D,
    2^e (rho_next-D)=3(rho_i-D)+(4-2^e)D.

After removing factors two and three, the plus channel is preserved
across an exponent-one edge, and the minus channel across an
exponent-two edge. All other transitions keep the displayed
inhomogeneous multiple of the same D. A block of length k with last
exponent e also gives

    rho_s+D=2^k N_q,
    3^k N_q=2^(e-1)rho_(s+k)+D.

These are compatible relations of one source. Assigning independent
residues to the channel moduli would lose them.

The stronger assertion of a ternary visit by depth K is
[[theory/models_computation/L9664_matched_source_horizon/_index|refuted by a complete 190537-letter source]]. That same source also
avoids every binary visit through its weight A=301994. Neither finite
horizon is a coefficient-mass bound or an exclusion of all residuals.
The q_2-1 ternary channel visits at 287093<2K; its compiler retains a
four-coordinate literal vector with mass below 2^463022. A universal
larger horizon remains open.

The smaller first tests pass on all 3264 nonterminal positive cyclic
representatives of lengths two through nine over {1,2,3}, repetitions
included, and on 240 deterministically generated near-critical words
of lengths 17,41,53,97,306,971. They also pass on the fixed 41-letter
source at depth three, the compressed shadow at zero, and the complete
15601-letter counterexample at depth 137. These finite successes do not
override the complete counterexample or supply a uniform bound.
The [fixture account](fixtures.md) retains the exact constructions and
costs, and the [evidence](evidence/_index.md) reruns these first tests.

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/_index|mixed two-fibre repair]] succeeds on the same complete counterexample:
437 near parameter pairs minus 411 exact zeros leave 26 strict pairs
at depths through 2048. Its first selected pair, at depths 82 and 301,
compiles with support six and mass below 2^511. The next obligation is
to force positive strict mass after every exact collision using the
inhomogeneous switches, full closure and positive height. A
potential depending only on the normalized channel minima gives one
on every ordinary coordinate and has no strict descent by itself.

## Failure points and scope

The [pair-sum repair](two_fibres.md) has a successful source cylinder
and an exact positive near-band count after subtracting zero. Its
coarse averaged-span sufficient estimate fails even on that successful
fixture. The universal selection of a suitable cylinder below its height
cap remains open. A fixed cylinder's window, K,A,D and positivity alone
do not force its cap: complete-word rearrangements preserve those data
and exceed it. Selecting another actual block repairs the two tested
rearrangements.

The source-relation lattice has the exact index g=gcd(D,rho_0), but
coefficient costs and lift signs are not invariants of that quotient.
The balanced image group is (2g/D)Z. These facts explain why the
existing dual constructor has D-g strict images; they do not prove
g<D or rule out every further linear selection argument.

The point 151/5 refutes pointwise forcing for the guarded family. It
does not refute source-dependent forcing on a complete word. All four
complete native 3x-1/5x+1 controls and terminal repetitions retain no
small norm and no forbidden literal gap. Their native quotients and
native {2,p} norms are used in the checks. The dilute one-block family
and compressed shadow have successful rational certificates with
source-dependent costs.

All filed results are author-recorded tier zero. L526 remains open.
No recognized external open-problem implication of the exact remaining
selection condition is known beyond the stated cycle-exclusion
equivalence. No auxiliary rational obstruction is presented as the
commissioned ordinary-source supplier.
