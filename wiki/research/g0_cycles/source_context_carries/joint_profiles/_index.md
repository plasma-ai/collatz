---
name: research/g0_cycles/source_context_carries/joint_profiles
desc: "Joint dual and height selection, exact prefix exclusions, and the remaining ordinary-source supplier."
tags: []
sources: []
created: 2026-10-29T23:55:00Z
updated: 2026-10-30T03:34:19Z
---

# research/g0_cycles/source_context_carries/joint_profiles

[[research/g0_cycles/source_context_carries/_index|..]]

[[research/g0_cycles/source_context_carries/joint_profiles/dual_classes|dual_classes]]: Cyclic dual denominators, failed canonical lifts, and an exact joint residue decoder.

[[research/g0_cycles/source_context_carries/joint_profiles/evidence/_index|evidence/]]: Portable exact replays of the declared profile, unequal-tail, prefix-lattice and language domains.

[[research/g0_cycles/source_context_carries/joint_profiles/paired_prefixes|paired_prefixes]]: Unequal-tail forcing, exact ordinary prefix lattices, and the unresolved equal-count interleaving problem.

[[research/g0_cycles/source_context_carries/joint_profiles/three_runs|three_runs]]: An exact three-run residual and its conditional ordinary exclusion, with the nonunit cancellation guard.

[[research/g0_cycles/source_context_carries/joint_profiles/unit_carry_pasts|unit_carry_pasts]]: Actual paired pasts give a finite unit-carry height filter, while ordinary two-sided windows refute fixed lookback and leave a mixed-history height price open.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
exclusion of nontrivial positive ordinary cycles]]. The
[[research/g0_cycles/source_context_carries/_index|all-context argument]]
supplies a nonzero paid carry, conditional on its stated height premise,
but does not select a useful ordinary return. The construction here instead
chooses a periodic height and a dual relation together. It repairs two
native examples exactly and still leaves ordinary selection open.

All new arguments and computations here are author-recorded. No whole-target
proof, independent verification, or strictly weaker keystone is claimed.
The [[research/g0_cycles/source_context_carries/joint_profiles/dual_classes|dual-class calculation]] records the failed constructors
and the exact finite repair. The [[research/g0_cycles/source_context_carries/joint_profiles/paired_prefixes|paired-prefix argument]]
develops a separate restricted-source route; [[research/g0_cycles/source_context_carries/joint_profiles/three_runs|three-run
exclusion]] handles only one thin class. The [evidence](evidence/_index.md)
recomputes every declared finite domain.

The [[research/g0_cycles/source_context_carries/joint_profiles/unit_carry_pasts|unit-carry
past argument]] keeps actual ordinary predecessors. Its finite height
filter coexists with arbitrarily long finite ordinary pasts and futures;
a uniform mixed-history height estimate remains open. Its separate
evidence is retained with L13054.

## Whole-target argument and its unresolved supplier

1. A hypothetical nontrivial ordinary cycle has a primitive positive odd
   word $e$, length $K$, mass $A$, and $D=2^A-3^K>0$. Its states satisfy
   $2^{e_i}x_{i+1}=3x_i+1$ and $Dx_i=\rho(\operatorname{rot}_i e)$,
   where $\rho(w)=\sum_i3^{K-1-i}2^{\sum_{j<i}w_j}$.
   All states exceed one. Multiplying the rows gives $K<A<2K$.
   Among all such cycles choose one with least positive minimum and rotate
   it so that $x_0$ is that minimum. This consumer differs from choosing
   least period or least rank $(A-K,\#\{e_i>1\})$.
2. Let $M$ have rows $(Mv)_i=2^{e_i}v_{i+1}-3v_i$. A binary vector
   $H\in\{0,1\}^K$ is useful if it is nonconstant, $H_0=1$, the exponents
   $f_i=e_i+H_{i+1}-H_i$ are positive, and $Mu=H$ has an integer solution.
   The last condition is the full ordinary determinant condition
   $D\mid\sum_i3^{K-1-i}2^{\sum_{j<i}e_j}H_i$.
3. **[GAP19-D]** Supply such a vector on every hypothetical least-minimum
   nontrivial ordinary source. The proposed tool is a joint exact decoder
   for the source's dual class, integer lift, legal height, minimum anchor,
   and full-$D$ residue. Finite successful native decoding supplies no
   uniform ordinary estimate for this step.
4. Given that vector, the inverse cyclic equations with nonnegative
   forcing give $u_i>0$ and $x_i-u_i>0$: both $H$ and $1-H$ are nonzero,
   and the explicit cyclic inverse has strictly positive coefficients
   when $D>0$. The rows modulo two give $u_i\equiv H_i\pmod2$.
   Thus $y_i=(x_i+u_i)/2^{H_i}$ is a positive integer and direct substitution
   gives $2^{f_i}y_{i+1}=3y_i+1$. Since $f_i\ge1$, each $y_i$ is odd.
   At phase zero, $y_0<x_0$. The target cannot be the base: it keeps
   $(K,A)$, whereas an all-base word has $A=2K$. After removing any
   repetition it is still a nontrivial ordinary cycle of smaller minimum,
   a contradiction.

This proves the consumer, not the supplier. GAP19-D implies L526 through
the argument above, and L526 makes its source class empty. It is therefore
equivalent to the target with this quantification, not a certified weaker
statement. The equivalence does not prevent attempting the joint decoder;
it states exactly what a uniform success would accomplish.

The earlier **[GAP19-U]** remains an alternative: from the all-context
relation choose a paid integer carry whose actual dynamics are impossible,
or close a nontrivial ordinary target of smaller original rank. Nonzero
carry, a subunit native value, and an ordinary trajectory ending at one
do not supply that conclusion. Neither gap is silently discharged by the
other construction.

## What moved, and what did not

Binary height-one profiles pay the full native $G$ and strictly lower the
minimum on both retained forty-letter examples, although their maxima
increase. A joint bounded-relation decoder also finds such profiles where
canonical sign cuts fail in every quotient class. This identifies the
integer lift as a material choice. Allowing every integer lift without a
selection estimate simply restores the unpaid original mask problem.

[[theory/g0_cycles/L13044_unit_forcing_split_period/_index|L13044 proves
that repeating an ordinary source word cannot create a new binary split]].
Thus repetition is an exact failed repair of GAP19-D. Higher heights and
changed counts are outside that theorem.

For paired sources, unequal-tail forcing identities extend to changing
prefixes. Five guarded native examples refute a uniform real bound $M<5$,
but [[theory/g0_cycles/L13045_two_prefix_integer_lattice/_index|L13045's
full prefix lattice excludes their ordinary lifts uniformly in the tails]].
The open link is selection or separation over arbitrary relevant prefixes.
The stronger equal-count fragment-order conjecture passes its stated finite
test, but a proposed cross-count induction fails on explicit ordinary
paths. Its unrestricted open-path form is not known to follow from L526.

[[theory/g0_cycles/L13046_three_run_paired_exclusion/_index|L13046 conditionally
excludes the three-run class]] using the retained effective measure and
finite-period floor. No reduction of arbitrary paired words to three runs
is known. The short fragment census lies inside an already excluded period
range, so it adds no whole-target cycle coverage.

## Integrality and controls

The useful consumer uses one positive ordinary source twice: first to pay
the full determinant, then to obtain an actual positive integer target
strictly below the least source minimum. A family of rational word-cycles
does not have those properties. Native examples always retain their forcing
$c=D/\gcd(D,\rho)$ when comparing states.

The controls include the positive $3x-1$ cycles through five and seventeen,
the $5x+1$ cycles through thirteen and seventeen, the negative ordinary
cycles through $-1,-5,-17$, and the base one. Their literal rows close in
the evidence. In particular, the multiplier-five minimum repair can raise
the maximum, and unit-forcing split monotonicity leaves proper fixed split
points in the signed controls. No argument here excludes those cycles.
