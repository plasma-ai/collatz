---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/occupation
desc: Summable depth weights make additive source drift negligible at record banks on an actual H1 orbit.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:00:53Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/occupation

***

The occupation estimate is author-recorded. It uses
[[theory/g1_tower/L3865_pd_chain_clock_budget/_index|L3865's complete ordered-toll
bound and positive-clearance geometry]] and, only to exclude bounded banks,
[[theory/g1_tower/L3863_future_minimum_state_scale/_index|L3863's future-minimum
bank growth]]. The latter retains the fixed-dimensional input of L1452.
The argument counts distinct full states `(d,u)`; it never assumes that
the banks alone are injective. The bounded-mantissa clauses of L381 have
their own fences and are not a premise here.

## Occupation theorem used here

[[theory/g1_tower/L3879_integer_state_occupation/_index|L3879 proves the complete occupation estimate]]. With
`a_i=3^D_i/2^k_i`, `b_i=A_i/2^k_i`, `S_N=C_N/3^P_N`,
`Gamma_N=(log2 3)P_N-K_N` and `U_N=max_(i<=N)u_i`, it gives

```text
Z_N=sum_(i<N)-log2(1-b_i/u_(i+1))
   =log2(1+S_N/u_0)=o(log2 U_N),
max_(i<=N)Gamma_i/log2 U_N -> 1.
```

The finite inequality counts distinct pairs `(d,u)` with weight
`(15/16)^d/u`. Its proof and the exact use of L3863 are in
[[theory/g1_tower/L3879_integer_state_occupation/_proof|the claim proof]]. This rules out bounded-above cumulative
multiplier phase on H1, but supplies neither a positive linear clock rate
nor an upper outside-factor price.

## Two countertests and a diffuse family exclusion

**Repeated-state error: false without the injectivity hypothesis.** The
legitimate 3x+1 cycle through 1 has d=u=1 at every anchor and row
`3u+1=4u'`. Eighteen repeated visits contribute `18w=135/8`, exceeding
the proposed whole one-bank depth pool `T_1=15`. Treating repeated visits
as new states would make the weighted occupation sum false. The evidence rejects that use. H1
and divergence supply the required absence of repetitions.
Conversely, the terminating orbit from 7 visits bank 1 at depths 3 and 1;
the distinct-pair bound permits this actual bank return and is checked
on it. Global bank injectivity is neither assumed nor asserted.

**Balanced diffuse word: nonrealizability.** Consider the
native formal word with

```text
d_i=16+floor(log2(log2(i+3))),
P_N=sum_(i<N)d_i, K_N=floor(alpha P_N),
g_i=K_(i+1)-K_i-d_(i+1),
W=product_i 1^d_i 0^g_i.                                  (P8)
```

Here g_i>=1, the depth increments are zero or one, all anchor scores
strictly decrease, and `Q_i=3d_(i+1)-2g_i>=d_i -> infinity`. It is an
H1 positional word and all its finite prefixes have positive integer
realizers, including the exact terminal odd-bank condition. Also
`0<=Gamma_N<1`. The same exact source calculation as in the [real-source identity](source_drift.md) gives

```text
S_(i+1)-S_i=(1-2^(-g_i))2^(-d_(i+1)-Gamma_(i+1))
          in [2^(-d_(i+1)-2), 2^(-d_(i+1))).               (P9)
```

Consequently `S_N` is of order `N/log N`. For any fixed positive real
source the corresponding real bank has that same order. Its bank log
dominates every fixed block's O(log log N) clock and also dominates d_N.
Thus the direct fixed-block comparison and L3863's bank/depth consequence
are asymptotically consistent with this real behavior. The occupation
lemma excludes an ordinary integer realization: it would give the negligible-additive-log estimate,
whereas both sides' logarithmic scales in the exact source identity are of order log N and
Gamma is bounded. Equivalently it contradicts the record-bank phase consequence. This is a proper
subfamily exclusion, not a counterexample to L527.

The exact evidence constructs 1,024 rows, checks the native clocks and
clearances, and reconstructs positive integer sources for the prefixes
of lengths 16,64,256,1024 with terminal odd bank. Their original-source
bit lengths are 432,1804,7287,30414. Each source is also run forward
through its full claimed prefix. The sources vary with prefix length;
none is called an infinite realizer.

**Large phase is not a paid source gain: false as a finite inference.**
The complete globally-pd refill fixtures from the [initial-phase construction](initial_phase.md) keep u_0=rho=1.
For g=3,4,5 their initial depths are 30,76,472 and the complete first-row
phases are approximately 41.549,112.457,738.102 bits. Their additive
corrections are tiny and their banks set records, but their original
source has not escaped. The full initial depth and multiplier remain
paid. The examples disprove an inference from one large phase excursion
or small eta to a large source-class gain. They do not settle an
asymptotic H1-restricted inference with one fixed initial depth.
