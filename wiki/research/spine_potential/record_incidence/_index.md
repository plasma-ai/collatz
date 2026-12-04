---
name: research/spine_potential/record_incidence
title: "Collective incidence for the restricted A/B record map"
desc: "A complete conditional sketch, fixed-source consumers, fixed-count clearance and exact limits of tested counting repairs."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Collective incidence for the restricted A/B record map

[[research/spine_potential/_index|..]]

[[research/spine_potential/record_incidence/affine_constraints|affine_constraints]]: Sharp pairwise families, simultaneous series and source-priced repetitions at their exact scope.

[[research/spine_potential/record_incidence/counting_repairs|counting_repairs]]: Actual affine source classes, swap cubes and finite failures of unit or separate translated charges.

[[research/spine_potential/record_incidence/evidence/_index|evidence/]]: Portable finite certificates for the counting consumers and scoped obstructions.

***

The open target is [[theory/spine_potential/record_incidence/L8723_positive_path_exclusion/_index|exclusion of every infinite positive A/B path]],
where A sends an even k to 3k/2 and B sends k=7 modulo 8 to (9k+1)/8.
The path belongs to one unchanged positive ordinary integer. All results
here have author standing; no infinite positive counterexample or exclusion
proof is supplied.

## Complete conditional sketch

1. Define E_n and R_n by n literal forward and backward steps. Keep
   J_t(X)=|E_t intersect R_t intersect [1,X]| and C_n(Y)=|E_n intersect [1,Y]|.
   The exact pullback is J_t(X)=#{y in E_(2t):F^t(y)<=X}. The leaf
   cutoff, rather than a necessary intermediate pruning inequality, is used.
2. An infinite path supplies distinct states from the same source.
   [[theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/_index|The lower-count consumer]] gives, for every fixed K>0,
   J_t(K(9/4)^t)>=t+beta ln t-O(1), and
   C_n(K rho^n)>=(ln rho/ln(3/2))n+beta ln n-O(1), where
   beta=ln(4/3)/(ln(3/2)ln(log_2 3)). Thus one K with an upper bound
   C_n(K(3/2)^n)<=n+O(1) infinitely often would suffice.
3. Refine actual words by their total B count b. Their source residues have
   modulus 2^(n+2b) and density binomial(n,b)/2^(n+2b). The
   [[research/spine_potential/record_incidence/counting_repairs|affine swap
   identity and exact refinement]] retain the common positive origin.
4. [[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_index|Fixed-count arithmetic]] removes each bounded number of A
   or B letters eventually in the critical windows. It uses the published
   fixed-dimensional Subspace Theorem with a local argument excluding every
   exceptional hyperplane. It gives no rate uniform in the letter count.
5. **[GAP 1]** Bound the combined remaining middle strata at that common
   origin. [[theory/spine_potential/record_incidence/L8730_common_origin_upper_count/_index|The proposed upper-count statement]] is open.
   The tests below do not supply it. If it holds, step 2 excludes the
   restricted A/B path.
6. **[GAP 2, outside the restricted target]** Extend the construction to
   arbitrary actual record words and to carry-only record edges. A proof
   restricted to A=1 and B=011 does not discharge this bridge.
7. **[GAP 3, full no-divergence consumer]** Construct an empty original-source
   cut for every finite source pool, then use the record-cut criterion.
   **[GAP 4, full Collatz conclusion]** Exclude nontrivial positive cycles
   separately. Neither obligation follows from a restricted path result.

The relation of the upper-count supplier to the restricted target is only a
proved sufficient implication. Neither equivalence nor strict weakness has
been established; no keystone classification is claimed.

## The full record-cut consumer and the remaining bridge

For shortcut Collatz, write n+1=2^d q with q odd and put H(n)=2^d q^9.
Let S(n) be its first actual orbit value above n, or zero if the walk repeats
before an exit. Define R(z) as the minimum H(y) over original positive
sources having z as a strict running record, including their initial record.
The author-recorded
[[theory/spine_potential/L1561_original_source_record_cuts/_index|original-source
cut criterion]] proves R tends to infinity exactly when no positive orbit
diverges. For a source pool P_B={y:H(y)<=B}, a finite N containing P_B
has empty boundary {n<=N:R(n)<=B,S(n)>N} precisely when all its source
orbits remain at most N. Producing such a cut for every B is the missing
unrestricted supplier; its criterion is not a construction of the cuts.

After a B=011 first-record block, x=9k-1 gives the A/B chart above.
Excluding an infinite itinerary in that chart treats only this record
language. Arbitrary records can leave it and can have carry-only edges,
for example 386 to 395. Universal record properness is the
[[theory/spine_potential/L529_no_divergent_orbit/_index|no-divergence target]];
the [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|cycle target]]
remains separate before obtaining the full conjecture.

## What the failed repairs actually exclude

| Proposed supplier or repair | Exact outcome | What remains outside it |
| --- | --- | --- |
| Density or two small prime-adic dimensions plus real growth | Does not control the ordinary diagonal; arbitrary geometric integer sets defeat the dimension inference | The actual affine identities at a fixed original source |
| Extra pairwise CRT separation from an adjacent swap | Sharp at every depth in the explicit growing-source family | A fixed-K collective estimate |
| Unit endpoint error in every letter-count stratum at all levels | False at n=3,b=2 and at the retained critical-window tests | An eventual common-origin estimate |
| Separate translation-independent allocation | Exact maxima cost 25 at n=14 and 33 at n=18, versus actual counts 0 and 1 for K=1 | Joint control at the positive origin |
| Absolute Fourier cost for every separately charged subfamily | [[theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/_index|Unbounded cost despite an empty fixed window]] | Signed phase cancellation or a full unpartitioned stratum |
| Elementary one-B peeling before absolute Fourier | Exact post-peeling failures through n=512 | Arithmetic removal of whole edge strata |
| Fixed-dimensional arithmetic with a growing letter count | No uniform dimension or exceptions supplied | A proved uniform estimate on growing middle strata |
| Arbitrary positive grouping for the stated large-Q application | [[theory/spine_potential/record_incidence/L8727_positive_partition_cost/_index|Fails uniformly on hypothetical bounded-A-run sources]] | Other form systems and exceptional-space analysis |
| Signed local adjacent-offset elimination | Its rows vanish identically on actual vectors, which remain exceptions | An exclusion input after elimination |
| Nonnegative local, amortized, subsequence or product digit charges | [[theory/spine_potential/record_incidence/L8729_nonnegative_digit_charge_obstructions/_index|Four exact rational certificate obstructions]] | Other functions or signed weights |
| Signed local inverse ranks with separate prime envelopes, width at most nine | [[theory/spine_potential/record_incidence/L8728_local_digit_inverse_rank_barrier/_index|Cannot reach the needed logarithmic rate]] | A proved joint arithmetic envelope or a different rank |

The fixed-count arithmetic repairs the one-B Fourier obstruction: every
fixed-B family is eventually absent from the critical window. The Fourier
failure therefore does not refute the repaired middle-stratum problem.
The positive-partition obstruction is conditional on a hypothetical orbit;
it is neither such an orbit nor a proof that it exists.

## Exact tests and ordinary-source discipline

The [[research/spine_potential/record_incidence/evidence/_index|portable exact
evidence]] retains the K=28,t=9 pair, the K=300,t=7 twelve-point set,
the sharp adjacent-swap family, all required digit-charge certificates,
complete rational digit periods, and the finite counting and partition tests.
The first joint window contains 18620 and 27930. The second has twelve
points from five different sources. All cutoffs and words are checked.

A family of finite CRT points whose required K grows is not an infinite
path from one source. The same applies to the positive shadows of negative
rational cycle centers used to disprove uniform ranks. No limit of dimensions
or changing finite windows supplies ordinary-source realization.

The native-minus B fixed point k=1 blocks any empty-intersection claim that
forgets its sign or distinctness. The native-five record words and exponents
are different. The retained Mahler definition and paired recurrence are a
warning about ordinary realization only; no theorem about that problem and
no equivalence with it is imported.

## Remaining decision

The most consequential open step is GAP 1. The supplied methods have been
repaired through exact word grouping, several digit-rank classes, signed
local ranks, Fourier moments, elementary peeling, fixed-dimensional
arithmetic, arbitrary positive partitions and local signed elimination.
Their failure points are stated above, and every named construction has an
exact first test. None yields a constructed, tested supplier for the middle
strata. A signed-phase estimate or a joint arithmetic envelope would be a
missing input at present, not a method already available to apply.

The restricted target remains open. The results narrow specific proof
classes and remove fixed-count edge cases, but leave substantial distance
to the collective bound. There is no claim that every possible continuation
is blocked.
