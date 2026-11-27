---
name: research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals
desc: "Paid phase differences, fixed residue-floor failures and the open finite trapping-or-return selector."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:41Z
---

# research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions|adaptive_excursions]]: Source-paid actual excursions, their adaptive residue floors, and the limits of return-rank selection.

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|evidence/]]: Exact replay of phase-pair minima, actual excursions, residue floors, weighted past counts and controls.

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/finite_tests|finite_tests]]: Exact finite coverage, repetition payment and controls for phase-local quotients and orbit bands.

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns|guarded_returns]]: A large-minimum native source has both a higher-rank paid return and a strict same-cell full-gcd target.

[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/weighted_pasts|weighted_pasts]]: Nonbinary past packing by exponent mass, with exact failures of near-minimum localization.

***

The target remains [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|whole-target sketch]]
chooses a globally least primitive nontrivial ordinary source in rank
$(E=A-K,b,m)$. It requires a strict ordinary target or an exclusion using
that source's complete rows and size. The arbitrary binary supplier and
the remaining nonbinary supplier are both open. All results here have
author standing only.

## What the source pays

For the complete divisor $D=2^A-3^K$, rotated numerators $N_i$ and
$G=\gcd(N_0,D)$, the native source has $X_i=N_i/G$ and $c=D/G$.
Ordinarity is actual $c=1$. The
[[theory/g0_cycles/L12360_binary_first_floor_coverage/separation|pair transport lemmas]]
pay the entire $G$ when a phase difference is divided by its powers of
two and three. Write the positive quotient as $U$ and use $Y=U/G$ as
an actual integer seed at the unchanged forcing.

At an ordinary source, $U/D$ is a positive integer. For
$M=2^a3^h$ its least positive residue $r_M$ gives the necessary bound
$U\ge r_MD$. This is a consumer, not a theorem that a violating pair
exists. The same distinction applies to a short return or an orbit band.

## Precise failures and repairs

The [[theory/g0_cycles/L12360_binary_first_floor_coverage/_index|fixed modulus-twelve coverage statement]]
is false on a complete primitive binary word with $(K,A)=(15601,24727)$.
Every normalized pair has $U/(r_{12}D)>1$. The source also meets the
coupled one-cut and valley floors, so those floors do not restore
rational coverage. A 306-letter word separately defeats modulus six.

The large source is nevertheless repaired by its minimum paid pair seed.
Its actual three-step prefix $311$ has a positive even return error
below $2c$, all states above $c$, and excess $2<9126$. This is a finite
application of [[theory/g0_cycles/L12356_unit_near_transition_descent/_index|the complete near-return consumer]].
Its four-step prefix $3112$ also has five states in $(c,10c]$, with
excess $3<9126$. The
[[theory/g0_cycles/L12361_paid_orbit_band_descent/_index|orbit-band consumer]]
turns such bounds into a contradiction at actual unit forcing: five
odd states exceed the four available values in $(1,10]$, forcing a
smaller ordinary return. No native contradiction follows at $c>1$.

The same pair lies in the translated residue interval $5<U/D<17$.
Thus the failure is specific to the first positive floor; it is not a
barrier to all phase-local intervals. Unlimited precision or intervals
chosen after evaluating a nonintegral quotient merely detect its
nonintegrality. A uniform theorem still owes a controlled selection.

The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/adaptive_excursions|actual-excursion analysis]]
refutes a fixed raw-seed size requirement: a complete source with every
stripped raw pair above $35c$ still has a strict near-return certificate
and a strict subunit crossing. It also proves the conductor identity and
the implication from subunit crossing to an adaptive dyadic floor, while
exhibiting exact unit and higher-rank return alternatives. These supporting
derivations do not supply a uniform selector. The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/weighted_pasts|weighted past count]]
extends range packing to nonbinary sources using their mean exponent.
Its generic near-minimum localization fails; an ordinary upper range or
joint local multiplicity bound remains missing.

The [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/guarded_returns|guarded source $1^7 2^{10}$]]
shows that even $m\ge33c$ and a coprime paid seed below $m$ do not
force that seed's eventual cycle to have smaller rank. Another seed
from the same source supplies a strict same-cell target preserving its
full gcd. Thus this source requires selection across seeds, without
refuting such selection.

The exact supporting claims are
[[theory/g0_cycles/L12768_large_raw_seed_excursion/_index|L12768's raw-seed size failure with an actual subunit excursion]],
[[theory/g0_cycles/L12769_paid_seed_conductor_transport/_index|L12769's conductor and complete-prefix transport]],
[[theory/g0_cycles/L12770_adaptive_dyadic_floor_criterion/_index|L12770's precise nonintegrality criterion]],
[[theory/g0_cycles/L12771_weighted_cyclic_past_packing/_index|L12771's nonbinary width lower bound]],
and [[theory/g0_cycles/L12772_weighted_past_localization_failure/_index|L12772's failure of generic near-minimum localization]].
They retain author standing and supply no uniform ordinary selector.

## Exact next link

**[GAP 1]** On every globally least ordinary binary source, select a
fully paid pair seed, or another explicitly paid source seed, with a
forbidden residue interval, a strict subunit crossing, or a nontrivial
return of lower original primitive rank, possibly certified by a near
return or finite orbit band after an actual transient. **[GAP 2]** Supply the
same alternative independently for arbitrary remaining nonbinary sources.

For the band branch the missing input is a finite trapping-or-return
selection theorem. A tested seed can hit the unit boundary, leave a
proposed upper band, or spend the excess budget before it traps.
The prefix budget is sufficient for the band consumer, not necessary
for every later return: a permitted transient is not charged to the
target cycle, whose primitive full rank is compared with the source.
A proof must couple these alternatives across seeds from the same
complete source. Independent residue choices or excursion frequencies
cannot supply that implication. Actual forward orbits may change the
clock and leave the binary language, which the rank argument permits.

The large failure has a four-step band at the original forcing, so this
is a first-tested repair with an unknown uniform supplier. It is not
proved impossible, and it requires no separate external framework at
present. The combined ordinary alternatives would prove L526 with the
held reduction; L526 makes them vacuous. Strict weakness has not been
established, and no keystone standing is asserted. The Collatz conjecture
stated in Lagarias (1990) implies L526; no implication involving a
distinct recognized external open problem is established here.

Explicitly, let $\Gamma_B$ be the primitive binary exponent language,
$\Gamma_N$ the primitive positive words containing an exponent at least
three, and $R=(A-K,\#\{e_i>1\},\min X_i)$ on ordinary nontrivial cycles.
Each gap asks for an exclusion $E_{\min}(\Gamma,R)$: a globally least
countercycle cannot belong to that language. A language exclusion implies
this least-source exclusion, but no converse is established. The two
languages partition the possible countercycles, so their two least-source
exclusions together are equivalent to L526. This follows from well-ordering
of $\mathbb N^3$; no finiteness of the set of cycles is needed.
