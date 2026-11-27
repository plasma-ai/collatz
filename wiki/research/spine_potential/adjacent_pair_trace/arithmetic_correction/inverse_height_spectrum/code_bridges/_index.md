---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges
desc: Unit-domain completion, exact center bridges, adaptive mean counterexamples and a complete capped hard family isolate the remaining fixed-source gain.
tags: []
sources: []
created: 2026-10-27T04:06:00Z
updated: 2026-10-27T04:29:23Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/evidence/_index|evidence/]]: Exact standalone replay of unit bridges, all 4096 terminal words and 63 integer heads, adaptive residue selectors and map controls.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/table_comparison|table_comparison]]: Complete finite table arithmetic separates local binary incomparability from global prefix-freeness and keeps the exact Haar normalization.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/util/_index|util/]]: Exact word, potential, dyadic-head and Haar-measure computations shared by the local evidence entrypoint.

***

The target is convergence of every positive integer under the shortcut
map T(n)=n/2 at even n and (3n+1)/2 at odd n. The complete conditional
argument separates cycle exclusion from an improving predecessor on one
fixed divergent source. The results here repair the unit domain, refute an
adaptive averaging premise, construct entire binary cylinders with a unit
gain, and identify an exact all-length obstruction to their capped extension.
All new statements have author standing; no pillar or conjecture proof follows.

## Complete argument and the unresolved supplier

Put A_t=3^O_t/2^t along a literal orbit. The finite distinct-prefix
reciprocal estimate
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
gives, for a divergent source n,

```text
L(n)=lim_t T^t(n)/A_t
    =n product_(odd inputs x) (1+1/(3x)),
n<L(n)<=n exp(K/3),       K=8/(1-2^(-1/40)).
```

A divergent positive orbit has distinct states. A nondivergent positive
orbit repeats a value in a finite interval and enters a cycle. Thus C follows
if both of the following gaps are filled.

1. [GAP C] Exclude all positive cycles except 1,2.
2. [GAP S] On every hypothetical minimum-completion divergent unit source,
   supply an actual endpoint and a positive unit predecessor whose entire
   incoming clock exceeds the original incoming clock.

The second gap has the following complete consumer. Let U be the positive
integers not divisible by three. U is forward invariant and every positive
orbit eventually enters U. Among divergent sources in U, if there are any,
L has an attained minimum: a sublevel L(n)<=B contains only finitely many
integers n<B. Fix a minimizing source n and write y_t=T^t(n).
For a positive unit predecessor m of y_t with clock k,

```text
L(m)=(A_t/k)L(n).
```

All these sources have the same divergent tail. The maximum unit incoming
clock kappa_U(y_t) consequently equals A_t, since the original word attains
A_t and a larger clock would contradict minimality. The empty word implies
A_t>=1 at every t. In particular n is odd. A strict unit gain at any actual
endpoint contradicts the minimum. A smaller source tied in completion also
contradicts leastness if n is chosen least among the minimizers.

The full inverse guard of a chronological word v is
3^p dividing 2^s*y-C_v. It forces a positive integer source and all literal
intermediate parities. It does not force that source to be a unit. This is
why the consumer is minimized on U when the inverse code is pruned to units.
No independent probability law is imposed on the endpoints y_t.

The supplier is no-divergence-equivalent: its negation is witnessed by a
minimum divergent unit source, and if no divergent source exists its
universal counterorbit premise is empty. Strict weakness against C is not
established; GAP C remains separate. The intended tool is an arithmetic
construction retaining the fixed ordinary source, original clock and full
inverse conductor.

## Unit envelopes and source-height escape

Let kappa(y) be the unrestricted maximum incoming clock and put
h(y)=y/kappa(y), h_U(y)=y/kappa_U(y) for unit y. The maxima are attained by
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543's finite positive-source argument]],
which also applies to the unit subset. Then

```text
(2/3) kappa(y) <= kappa_U(y) <= kappa(y),
h(y) <= h_U(y) <= (3/2)h(y).
```

To prove the lower bound, take an attaining unrestricted path. If its source
is a nonunit, delete through its first odd step. The preceding all-even
steps and that odd step have clock at most 3/2, and the remaining source is
a unit. The loss is therefore at most 2/3. At y=5, the unrestricted maximum
is 3/2 from source 3, whereas the unit maximum is one: every better unit
source would be less than 5, and 1,2,4 stay in the 1,2 cycle. The factor is
sharp.

For a nonunit endpoint, every predecessor word is all even, so kappa(y)=1
and h(y)=y. Properness of h_U on U is therefore equivalent to properness
of h on all positive integers. It is also equivalent to no divergence.
Indeed a minimizing divergent unit source keeps h_U(y_t)=y_t/A_t bounded
while y_t tends to infinity. Conversely if all orbits eventually cycle,
a bounded h_U admits only finitely many attaining ordinary sources m<=h_U;
their finite forward orbits contain only finitely many endpoints.

A related language formulation makes the fixed-source gap explicit. Take
all positive unit realizers of words with every prefix clock at least one
and with every prefix optimal against unit donors whose odd count is at
most the incoming count. A minimum-completion divergent unit source belongs
to this class at every length. The least positive source of such words tends
to infinity with length if and only if no divergent positive orbit exists.
For the converse, each eventual positive cycle has clock below one, by its
positive additive term, so every fixed ordinary source eventually has a
contracting cumulative prefix; finitely many sources have a common exclusion
length. The statement includes the source bound, not just a formal infinite
word. It is another equivalent supplier, not a weaker keystone.

## What the exact code tests establish

[[theory/spine_potential/L1555_adaptive_inverse_mean_bound/_index|L1555]]
refutes the assertion that pointwise prefix-free selection has mean clock
at most one. The explicit full-Haar and pruned-unit singleton means are
25/24; a 162-cell pruned certificate with ones-ratio at least one third has
mean 77117/73728. Global binary prefix-freeness still proves the valid Kraft
bound. First-crossing words still give the inverse-clock tail bound, but its
application conditioned on an incoming binary word gives only the bound one.
Neither averaged conclusion selects a gain on a fixed ordinary source.

[[theory/spine_potential/L1553_negative_center_unit_bridges/_index|L1553]]
constructs unit gains without extra ternary refinement. A formal identity
F_R(-5)=F_Q(-1) converts a long 110 stem into a faster all-odd stem. Equal
odd counts make the dyadic joining source integral on the entire original
binary cylinder. Deleting its first odd step makes the donor a unit and
leaves a strict gain. A regular family works for every j>=8. The first
unreachable target 17/64 has two different repairs: append the actual
continuation 01, or reuse a different tail from the same center -5. The
second gives gain 16/3 at the original endpoint. Thus failure of one fixed
center menu does not prohibit exact arithmetic repair.

[[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|L1554]]
then gives a complete failure of the proposed universal capped repair.
For every j>=4096, every positive realization of (110)^j(10)^6 1 is optimal
against every predecessor word with at most 2j+7 odd steps, with no length
restriction. Its proof reduces the full guard to 63 integer heads at the
dyadic target 1631/4096. A rederived distinct-prefix reciprocal estimate
bounds transient negative heads; shifted potentials bound the two relevant
signed cycles. Every prefix of each full realizer is also capped-optimal.
These are finite ordinary words: the prefix (110)^j forces n+5 divisible
by 8^j, so the sources cannot stay fixed as j grows.

## Exact guarded refinements and their limits

[[theory/models_computation/pair_trace/L6026_unit_denominator_price/_index|L6026]]
gives the sharp price for cutting a provisional rational word at its first
positive unit state. Its optimized score equals the legal unit-clock envelope;
scalar relaxation supplies no additional gain. For a donor already supplied,
[[theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_index|L6027]]
constructs a monotone finite-code refinement by unrolling every old terminal
along the donor and keeping the siblings. A simple replacement can lose an
old accepted path. The monotone construction preserves all earlier paths and
is cofinal in the unit envelope at each fixed endpoint, without a uniform
stage or a moving-source supply theorem.

[[theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/_index|L6028]]
limits one unchanged-prefix gain-two construction under finite completion.
[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_index|L6029]]
certifies the five-map source seven through 20000 actual steps with all
incoming lengths covered at each tested endpoint. Its infinite extension
explicitly assumes unboundedness and completion below eight. The proposed
source-cap-drop supplier is refuted by
[[theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/_index|L6030]]:
inverse 01 takes unit 31 to 41 with cap 123/4<31, but available unit clock one
is below the required 4/3. These are exact scoped results; none supplies
an improving donor on every unresolved original source.

## Exact remaining gap and controls

The next supplier must construct either genuinely larger-conductor gains,
or paid continuations at later actual endpoints, or a source-height escape
bound for the surviving guarded language. It must work for one fixed source.
A construction whose first test searches for such an estimate is meaningful;
no estimate or impossibility theorem for these larger classes is proved here.
The finite bridge tests and their two repairs are complete. Enlarging a fixed
menu alone does not address the source-selection quantifier.

If a local rewrite is used after an earlier prefix with clock A_s, a local
relative gain greater than one is insufficient: it must exceed A_s to beat
the original clock. Every inverse-even step has an exact payment in the
budget k(z+1); an odd inverse preserves that budget. These constraints remain
part of the proposed construction.

The 3x-1 cycle 5,7,10 supplies the signed control. It follows 110 indefinitely
and need never take a repaired suffix. Its repeated paths have unbounded
reciprocal sum; only distinct transient paths use the estimate in L1554.
For 5x+1 the odd and 110 centers have persistent, different odd denominators,
so this particular cross-center identity is unavailable. The multiplier-three
counting threshold also fails for five. No control-map convergence claim is
made.

The [finite table comparison](table_comparison.md) retains the displayed
source rows and their exact means, including the normalization distinction.
It does not use a reported large certificate as a premise.

## Evidence

The [standalone entrypoint](evidence/_index.md) uses exact integers and
Fractions, regenerates all finite head classifications, checks ordinary
realizers and complete conductors, and runs both map controls. It has no
held-source or private-output dependency. The infinite statements rest on
the displayed proofs, not on the sampled large realizers.
