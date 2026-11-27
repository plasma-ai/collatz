---
name: research/record_depth_duality
desc: |
  An open bounded-orbit sketch through literal sub-record inverse depth
  and a complementary record-rate exclusion. Exact endpoint languages,
  narrow-strip pricing, wide-strip failures and guarded-block repairs.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-28T13:18:20Z
---

# research/record_depth_duality

[[research/_index|..]]

[[research/record_depth_duality/band_state|band_state]]: Full endpoint-preserving crossing state, harmonic denominator clearing,
and exact failures of per-crossing, per-excursion and lane-only charges.

[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic_hard_factors/]]: Complete open boundedness sketch using characteristic hard factors, actual recurrence, an aggregate path charge and a matching record-kernel FAST estimate.

[[research/record_depth_duality/escaping_images/_index|escaping_images/]]: Open boundedness routes through escaping images, signed dyadic deficits or cofinal cutoff windows, with matching FAST and exact native barriers.

[[research/record_depth_duality/evidence/_index|evidence/]]: Exact finite checks for native languages, odd-count and mechanical
windows, full guarded maps, gap autocorrelation, and pole resets.

[[research/record_depth_duality/fast|fast]]: The coefficient-three record-rate gap: parity tails do not control
one fixed start, and local residue or rational-pole drift potentials
encounter explicit native reset families.

[[research/record_depth_duality/fixed_blocks|fixed_blocks]]: Fixed-count forward blocks distinguish endpoint depth from lifetime. Exact interval overlap and native restricted-pole resets expose two failed FAST suppliers.

[[research/record_depth_duality/gap_returns|gap_returns]]: Bounded gap survival, exact phase-fibre obstructions, and a conditional
visit-count bridge with complete finite return and no-AA graph tests.

[[research/record_depth_duality/gap_survival|gap_survival]]: The open logarithmic survival supplier for coefficient-three native gap maps, its conditional restricted-depth bridge, and exact failures of local valuation charges.

[[research/record_depth_duality/guarded_blocks|guarded_blocks]]: Least-input growth for full guarded mechanical block maps is the
restricted arithmetic test for dense crossings. Exact finite minima,
zero-growth plateaus and the remaining renormalization inequality.

[[research/record_depth_duality/guarded_maps|guarded_maps]]: Full phase-dependent mechanical maps, exact correction polynomials and CRT concatenation, with ordered least-input queries that retain the original endpoint.

[[research/record_depth_duality/languages|languages]]: Exact prescribed-endpoint residues, left-extension pruning, harmonic
language guards and the weighted suffix-language rate. The missing
least-residue estimate remains separate from density.

***

The target is that every positive integer shortcut Collatz orbit is bounded.
The frame is record-time duality: the entire past of a new record is one
literal inverse path strictly below its prescribed endpoint. The two required
arithmetic estimates below are open. The available lemmas do not prove the
target, and neither estimate has been certified strictly weaker than it.

The endpoint-arithmetic context is
[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|L564's backward certificates]].
Its
[[research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/_index|minima-growth route]]
and
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/_index|walk-survival reformulation]]
separate backward census statements from forward exclusions. The
[[theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|square and rational-pole interface]]
provides context for the confined-word approach; the factor proof used here
does not consume its square lemma. All formulas needed below are re-derived
within this sketch or its supporting claims.

The
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]
develops an explicit factor family with linear recurrence, an open dyadic
survivor-floor condition and exact source-preserving composition certificates.
Its complete consumer keeps arbitrary-path coverage and matching FAST separate.

## Complete sketch

For $T(x)=x/2$ on even positive integers and $T(x)=(3x+1)/2$ on odd
ones, let $D(y)$ be the maximum length of a path
$x_0,\ldots,x_m=y$ with $0<x_j<y$ for $j<m$. Its values are distinct:
a repetition would make the subsequent endpoint a previously visited value.
Thus $D(y)\le y-1$. A record $R$ at time $\tau$ has $D(R)\ge\tau$.

An unbounded integer orbit tends to infinity. Otherwise some finite set
would be visited infinitely often, forcing a repeated value and hence an
eventually periodic, bounded orbit. Its record endpoints therefore also
have divergent forward orbits.

Fix one constant $C>0$. The full proposed implication is:

1. **Record bridge, proved:** $D(R_i)\ge\tau_i$ along the record sequence.
2. **Depth bound, open [GAP D]:** for every sufficiently large positive
   integer $y$ whose forward orbit diverges, $D(y)\le C\log_2 y$.
3. **Rate consequence, conditional:** GAP D forces
   $\liminf_i\log_2(R_i)/\tau_i\ge1/C$.
4. **FAST, open [GAP F]:** no divergent orbit has that record-rate lower
   bound, for the same $C$.
5. **Conclusion, conditional:** the previous statements exclude every
   unbounded orbit. Conversely boundedness makes both proposed estimates
   vacuous, so their conjunction is equivalent to the target.

No finite depth ratio places a necessary lower bound on an eventual $C$:
its threshold is unknown. Finite slope trends do not refute GAP D.

The cutoff can also be moved. For any prescribed nondecreasing function
$g$, split divergent orbits into those with $\tau_i>g(R_i)$ infinitely
often and those with $\tau_i\le g(R_i)$ eventually. Excluding both
classes is equivalent to boundedness. A depth bound $D(y)\le g(y)$
at sufficiently large divergent endpoints excludes the first class.
The eventual cutoff and the liminf definition of FAST above are distinct;
the latter is a sufficient stronger exclusion at $g(y)=C\log_2 y$.

## What the depth argument holds

The [[research/record_depth_duality/languages|endpoint-language calculation]]
is exact, including least-residue lifts, the harmonic outer language and
the distinction between literal and pure suffix-positive paths. It uses
one prescribed positive integer throughout; density alone cannot supply
that endpoint.

[[theory/models_computation/L7950_subrecord_word_complexity/_index|L7950]]
proves $m\le q+p_w(q)-1$ at binary precision $2^q\ge y$.
A pure-height range below $\log_2 a$ yields $m\le2\lceil\log_2 y\rceil$;
$\chi$ crossings of fixed bands yield
$m\le2(\chi+1)\lceil\log_2 y\rceil+\chi$.
This closes the confined-piece estimate. The dense-crossing total remains
open. No square-factor lemma is needed for this result.

The [[research/record_depth_duality/band_state|full band state]] retains
ordered crossings, additive corrections and all native guards. Individual
crossings and even complete excursions can cost zero least-residue growth.
[[theory/models_computation/L7951_wider_strip_entropy/_index|L7951]]
shows that a slightly wider strip already has positive word entropy, so
uniform linear factor complexity cannot supply the missing total.

[[theory/models_computation/L7954_odd_window_depth_bound/_index|L7954]]
proves the pointwise bound
$D_a^c(y)=O_a(y^{H(1/\log_2 a)}\sqrt{\log(y+1)}+\log^2(y+1))$
for every odd multiplier at least three and either sign. It uses
injective fixed-odd-count windows at the endpoint precision, including
all crossings and small minima. It is a proved power-scale supplier,
but leaves GAP D open. At this proved cutoff the remaining eventual
FAST exclusion is equivalent to the boundedness target.

A direct recursion on odd-step quotient values does not preserve the
same native map. In $3x+1$, successive odd-step endpoints $41,62,47$
on the orbit through 27 have quotients $(y-2)/3=13,20,15$, but
$T(20)=10$. With $e$ intervening even steps the exact induced update
is $h'=(3h+2-2^e)/2^{e+1}$. Any recursive repair must retain those
return exponents and translations.

The current restricted arithmetic test is
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]]:
one-odd mechanical blocks give a deterministic guarded rounding process
at a fixed input. Their exact class density is exponentially small, but
the least literal endpoint has no proved exponential lower bound.
The [[research/record_depth_duality/guarded_maps|complete guarded-map construction]]
retains phase, original endpoint, every correction and exact CRT lifts.
[[theory/models_computation/L7955_mechanical_window_depth/_index|L7955]]
proves a stronger power bound within this family and a valid restricted
large-minimum consequence. Its logarithmic improvement remains open.
[[theory/models_computation/L7956_native_gap_duality/_index|L7956]]
gives a conditional route through the exact difference dynamics:
the open [[theory/models_computation/L7957_mechanical_gap_survival/_index|L7957]]
would supply that restricted logarithmic bound. The
[[research/record_depth_duality/gap_survival|all-phase first test and local reset analysis]]
leave this supplier live. No coverage theorem for all wide paths follows.

## What the rate argument lacks

The [[research/record_depth_duality/fast|FAST calculation]] identifies the
coefficient-three distinction: positive record rate requires an odd density
strictly above $1/\log_2 3>1/2$, whereas coefficient five has
$1/\log_2 5<1/2$. The binomial rarity over a full parity period does
not imply extinction at one fixed starting integer.

Finite residue potentials, a single unbounded odd-run counter, finite
rational-pole lists, and the bounded-real all-pole height family do not
provide the proposed uniform local drift. The last two failures are proved
in [[theory/models_computation/L7953_pole_height_obstruction/_index|L7953]].
The same finite-pole class also fails uniformly across consecutive records
by [[theory/models_computation/L7962_first_record_pole_resets/_index|L7962]].
FAST itself remains open; compatibility along one fixed divergent orbit
would require a new justified inequality.

The [[research/record_depth_duality/fixed_blocks|fixed-count forward analysis]]
also separates elementary endpoint bounds from harder lifetime bounds.
Its full expanding five-step offset set is an interval, so real
confinement modulo one loses the constraint. Restricting pole credits to
that expanding family still permits the native resets proved in
[[theory/models_computation/L7958_restricted_periodic_pole_resets/_index|L7958]].
Neither repair supplies the original-integer FAST input.

The [[research/record_depth_duality/gap_returns|gap-return continuation]]
proves the bounded case through L7959 and gives L7960's conditional
visit-count bound. The open no-$AA$ cycle exclusion L7963 would give
qualitative positive-gap termination, still short of logarithmic survival.
L7961 rules out substituting arbitrary bounded-height drivers for critical
mechanical ones. Neither result closes the all-wide coverage gap.

## Standing and evidence

The supporting claims have author-recorded proofs. No whole-target proof,
independent review, or formal verification is claimed. The
[[research/record_depth_duality/evidence/_index|executable evidence]]
retains exact finite language comparisons, complete block censuses and
counterexamples to the local charges. All three maps, $3x+1$, $3x-1$ and
$5x+1$, are checked with their native guards. Cycle words are not treated
as strict record paths. A finite $5x+1$ counterexample to a proposed
inequality does not assert an unbounded $5x+1$ orbit.
