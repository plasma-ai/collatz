---
name: research/g0_cycles/primitive_parity_bridge/selection_limits
desc: "Exact reach, signed transport, size and normalizer conditions that leave ordinary-source selection open."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# research/g0_cycles/primitive_parity_bridge/selection_limits

***

The omitted-parity bridge needs a source-conditioned construction or an
exclusion of a globally least ordinary source. Several exact constraints
locate that missing implication, but their union is not a theorem excluding
every possible construction.

## Reach and its scope

For a rational source of reduced denominator q,
[[theory/g0_cycles/L2389_quadratic_coordinate_reach/_index|the full quadratic reach theorem]]
gives L=O+O*S_0, L intersect sigma(L)=O and
L+sigma(L)=q^(-1)O. At q=1 the reach is O for every ordinary source.
This makes unrestricted membership insufficient: it says nothing about
which element closes as an actual target. It does not make a selector
independent of the source. Its forcing, word, values, ordering and
valuations can still determine the choice.

The [[theory/g0_cycles/L2381_rational_half_return_rank/_index|rational-function rank obstruction]]
applies to its independent-variable intertwining identity. The formal
mass-one transport slope obstruction likewise retains its transport
hypotheses. Neither includes every piecewise choice based on an actual
word or a literal-return test. A rational-source counterexample cannot
refute a statement assumed only for ordinary sources.

## Signed periodic transport

[[theory/g0_cycles/L2391_signed_transport_modes/_index|The exact transport theorem]]
solves the full K-row mass system when it is invertible. For t dividing K,
return by t has t separate orbits on the source phases. Coefficient signs
are constant on each orbit, not across all of them. The source
(2,2,2,1,2,1,2,2,1) and target (1,1,3) give the formally period-three
mass-one vector

```text
(-2,-1,7,-4,-1,7,-2,-1,7)/10.
```

Its three orbit signs are negative, negative and positive. The source
denominator is 2617; the target denominator is five. Formal periodicity
therefore permits signs but supplies no ordinary integrality transfer.
This does not contradict the nonnegative hypotheses of
[[theory/g0_cycles/L2901_support_cover_obstruction/_index|the support-cover obstruction]].

The local criterion is a full prime-power condition on every source
mode. Under its one-nonunit-mode hypothesis it is
v_q(rho_V(lambda_q))>=v_q(rho_e(lambda_q)), not merely
q dividing rho_V(3). The fixed (18,30) source in L2391 has source
valuation two at five; 30 of the 120 primitive (6,10) target words
defeat the first-order replacement. Without simplicity all modes matter;
primes dividing K require a different local argument.

One finite variable-mass test selects the first eight primitive
lexicographically least (9,15) necklaces with unequal odd trace masses
and a phase triple of exponent ones. The first is (1^7,2,6), with masses
(21,21,11). Each full matrix is invertible; none of its six (3,5) target
solutions is nonnegative. These examples lie outside the relevant maximum
hypothesis of L2901. They are a negative supply test, not an extension of
that theorem to every variable-mass word.

## Size and normalization

[[theory/g0_cycles/L2390_nonproportional_cycle_minima/_index|The nonproportional minimum bound]]
forces a small target minimum when the source counts are coprime and its
minimum is sufficiently large. It excludes a whole target whose phases
are nonnegative source averages. It does not exclude a single target
value in the source's convex hull: the exact (41,65) versus (19,31)
witness in that proof satisfies the strict size hypothesis and still
has such a phase.

For constant odd trace mass c and target determinant D, the held bound
is den(target) dividing gcd(c,D). The
[[theory/g0_cycles/L2388_constant_mass_normalization/_index|mass-five counterexample]]
already has every source phase integral at five, because its reduced
denominator is 2617. Yet its trace (19,31,49) normalizes to
(19,31,49)/5. Local integrality at the bad normalizer prime alone
therefore does not repair the implication. A proof conditioned on full
ordinary source integrality would need joint information about the same
word at the other conductor components, or a global property of that word.
That stronger implication remains open.

These restrictions motivate the
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|literal phase-gap construction]],
which uses ordinary integrality at seed formation and then checks actual
map rows. Its unresolved obligation is existence of an admitted return.
The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|retained evidence]]
checks the exact witnesses and declared finite domains above.

The [[research/g0_cycles/trace_integrality/_index|full trace-integrality analysis]]
gives a Smith-form criterion including singular modes and all prime powers,
and a scalar criterion that allows cancellation between signed coefficients.
Neither supplies an ordinary target. Its complete changed-forcing rank
controls delimit stronger descent claims, while a proper source window with
a free closing exponent gives a finite literal-return test that can change
density. Forcing a nontrivial successful window from one least ordinary
source remains open.
