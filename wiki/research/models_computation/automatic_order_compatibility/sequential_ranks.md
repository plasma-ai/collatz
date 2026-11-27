---
name: research/models_computation/automatic_order_compatibility/sequential_ranks
title: "Sequential and tropical ranks with exact integer guards"
desc: "Complete path synthesis handles arbitrary finite tuple length on a fixed word machine; an exact guarded feature balance excludes the tested structure."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T15:49:09Z
---

# Sequential and tropical ranks with exact integer guards

***


The target is that every ordinary positive integer reaches one under the
halted shortcut \(3x+1\) map. The construction seeks a finite tuple of
natural-valued word functions strictly decreasing on every literal edge.
No such tuple is known. The held implications, certificate method and scoped
obstructions below are author-recorded; none is a whole-target proof.

## Full path from a word rank to the target

The [[research/models_computation/automatic_order_compatibility/ternary_comparison|canonical handoff]]
reduces the dynamics to \(U=\{n\ge1:3\nmid n\}\). Let
\(F=(F_1,\ldots,F_d):U\to\mathbb N^d\), with a fixed finite \(d\),
strictly decrease lexicographically on every unit edge with source greater
than one. Lexicographic order on \(\mathbb N^d\) is well founded, so every
unit reaches one. For a nonunit set
\(e(n)=(3\operatorname{oddpart}(n)+1)/2\) and
\(\tau(n)=v_2(n)+1\); for a unit use \(e(n)=n,\tau(n)=0\).
The key \((F(e(n)),\tau(n))\) decreases on every halted edge and gives
a strict transitive well-founded comparison on all positive integers.
No synchronous binary presentation of this lifted key is asserted.

**Gap 1:** construct the finite tuple with all-input descent. A successful
finite edge sample does not discharge this obligation. A scalar rank paying
one parity also suffices, since any infinite positive orbit would have
infinitely many edges of each parity. Later tuple coordinates, however, may
reset when an earlier coordinate decreases.

## The exact graph for a sequential word machine

Fix a finite deterministic machine with start \(q_0\) and trit transitions
\(\delta(q,d)\). A scalar component sums natural transition weights along
the canonical most-significant-first word and adds a natural final-state
weight. Override the value at one by zero; retain the ordinary state after
reading a leading one for longer words. Different coordinates may choose
different weights on the same transitions.

The source/quotient graph tracks both machine states, the division carry
\(c\in\{0,1\}\), whether the quotient has begun, the input length capped
at two, and its final digit. Reading \(d\) emits
\(e=\lfloor(3c+d)/2\rfloor\), updates \(c\) to \((3c+d)\bmod2\),
and drops only the initial quotient zero. An internal cost is the source
transition weight minus the emitted quotient transition weight. A final
even input adds the difference of final-state weights. A final odd input
subtracts the quotient's appended-two transition and uses its resulting
final-state weight. Accept final edges only at input length at least two
and nonzero last trit. Handle the one-digit input \(2\to1\) literally,
with the terminal override. There is no edge out of one.

Every complete graph path therefore denotes one ordinary unit integer and
its actual image. Its total cost is exactly \(F(n)-F(T(n))\). Conversely
each such integer has a path. Loops in this graph represent families of
input words; they are not being identified with integer orbit loops.

[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_index|Complete lexicographic path synthesis]]
decides whether any finite tuple of weights works on this fixed machine.
At each stage scalar potentials make all current reduced costs nonnegative;
the next coordinate sees only zero-cost complete paths. Maximizing the set
of payable edges loses no possible later solution. Each successful stage
removes an edge, so tuple dimension need not be guessed. This closes the
fixed-machine verification and dimension obligations.

**Gap 2:** find a transition structure that passes this exact test. Changing
weights or adding tuple coordinates cannot repair a structure for which the
maximal-payment procedure stalls with a complete path remaining.

Uniform lexicographically nonnegative internal edge potentials are too
strong: the completed costs \((1,-k)\), from a paid first edge and a
\((0,-1)\) loop, are all positive. The layered certificate permits this
reset. Its exact finite tests are retained with L7708.

## Finite projective presentations of tropical series

A max-plus series evolves a vector by \(V(3x+d)=M_d\otimes V(x)\),
from two leading seeds, and takes a max-plus linear output. All finite
weights are natural; absent runs have value minus infinity. Normalize a
nonempty vector by subtracting its largest finite coordinate, retaining
absent support. If the reachable normalized vectors are finite in number,
their transition closure is a deterministic word machine. Record the change
in the maximum at each transition and the normalized final output. These
values telescope to the original function.

The increments can be signed. Their accumulated value on every canonical
prefix is the maximum of runs with nonnegative finite weights, so a
reachable negative-increment cycle is impossible. Let \(d(q)\) be the
shortest prefix increment to state \(q\), with a separate start of potential
zero. Reweight a transition \(q\to r\) by
\(c(q,d)+d(q)-d(r)\), and its final output by \(o(q)+d(q)\).
The transitions are nonnegative by shortest paths. The final weight is the
original natural output on a shortest prefix reaching \(q\), and is also
nonnegative. This gives an exact natural sequential presentation.

If every matrix entry is finite in \([0,W]\), after one digit each normalized
coordinate lies in \([-W,0]\). For \(K\) states there are at most
\((W+1)^K-W^K\) such normalized vectors, plus initial seeds. More generally,
if every product of a fixed length \(r\) has all entries finite, the same
argument gives range \([-rW,0]\), with finitely many shorter prefixes.

Absent transitions can instead give an infinite projective orbit. Take two
diagonal states, increments \((1,0),(0,1),(0,0)\) on trits zero, one, two,
respectively, with absent off-diagonal entries, both seeds \((0,0)\), and
maximum output. The canonical unit words \(10^k2\) have normalized vector
\((0,-k)\). This is a scope example, not a rank: both 5 and 8 have output
zero. No finite-sequential reduction of arbitrary sparse tropical series
has been proved. An infinite raw orbit alone is also insufficient to prove
that the scalar series is nonsequential:
[[theory/models_computation/L7710_exact_minplus_word_quotients/_index|two explicit sparse min-plus series have infinite raw orbits and finite exact scalar presentations]].
Their suffix-cost invariants justify clipping; the min-plus and max-plus
cases must retain their respective inequalities.

## A constructed finite model and its exact obstruction

An explicit two-coordinate, three-state tropical model with weights zero
through two passes all 25 unit-source edges below 40. It fails first at
\(43\to65\), with tuples \((7,3)\to(8,7)\). Its exact matrices, eight
counterexamples and projective closures are in
[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/_index|the retained integer replay]].
The two normalized closures have 15 and 21 states including their starts;
their joint reachable machine has 44 states.

Refining by the exact residue \(n\bmod8\), with update
\(r\mapsto3r+d\pmod8\), gives 230 reachable states. This retains the full
source residue for \(Q=EOO\), whose literal equation is \(8y=9x+10\).
The 920 features are its 690 state/trit transition counts and 230 final-state
indicators, with the terminal override at one.

[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/_index|A positive 228-edge integer combination balances all 920 features to zero]].
It excludes every finite lexicographic tuple of arbitrary signed real
linear forms in these features, including every reweighting of the two
original machines and their joint projection. Thus neither greater weights,
more coordinates, nor this three-bit refinement repairs this structure.
The finite balance is not an integer orbit cycle. It excludes this function
class and gives no counterexample to the target.

The [[research/models_computation/automatic_order_compatibility/search_inputs/_index|retained construction inputs]]
keep two genuinely undecided max-plus templates: two coordinates/two states
with weights at most four, and two coordinates/three states with weights at
most two after adding all eight failed edges. A timeout is an open instance.
Their different projective transition structures are not excluded by the
fixed-machine witness.

The separate
[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|min-plus construction]]
has total three-state candidates on 41 edges and a guarded 191-source
packet, with exact failed edges at 55 to 83 and 80 to 40. Its 50-state
word product fails complete reweighting, whereas its different 20916-state
product remains open. L7711 excludes the specified run and budget readouts;
it does not exclude other transitions or nonlinear couplings.

## A correlated-cone alternative for nonsequential series

Generatorwise strict lexicographic payment is not preserved by componentwise
maxima. Indeed \((1,1)>_{\rm lex}(1,0)\) and
\((1,2)>_{\rm lex}(0,100)\), but their maxima give
\((1,2)<_{\rm lex}(1,100)\).

A sufficient repair uses finitely many correlated source/quotient cones,
with all component vectors retained together. For each digit choose one
target cone for the whole source cone and prove membership of every image
generator in that cone. Choosing separate target cones per generator is
insufficient. At each allowed final transition choose one payment index
for the entire cone: every earlier output is weak on every generator and
the selected output pays at least one on every generator. No condition is
needed on later coordinates. Max-plus linearity preserves these uniform
coordinate inequalities under all tropical combinations, since
\(X_i\ge Y_i+1\) for every \(i\) implies
\(\max_i(a_i+X_i)\ge\max_i(a_i+Y_i)+1\).

With canonical seeds, exact carry transitions, unit final guards, finite
outputs, terminal override and direct short cases, induction proves all-input
tuple descent. **Gap 3:** no paying tuple and finite correlated cover have
been constructed. This is sufficient, not a necessary representation theorem.
General nonnegative ordinary matrix cones remain an additional alternative.
[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|The min-plus source/quotient theorem]]
provides explicit sufficient matrix inequalities, exact two-digit seeds
and a finite-union repair with whole-cone transitions. Its paying Collatz
instance is still unconstructed.

## Calibration, controls and limits

Actual parity-block paths telescope at their actual shared integer. Final
integrality of a composed literal affine record supplies all parity guards;
halting remains a separate condition. The unequal-clock and equal-clock
meeting paths are separate incoming paths, and do not order their heads.
The precision trap does not license copying a terminal tail to an unguarded
source. The seven exact calibration paths and four native cycles remain in
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|the literal arithmetic replay]].

For \(3x-1\) the odd append trit is one; for \(5x+1\) the base-five append
digit is three. Each actual control cycle telescopes to zero for every rank,
so no strict tuple certificate can pass those complete edge sets. The target
uses append trit two and has positive expanding-block offsets, but no
constructed invariant yet turns that distinction into global payment.

The [[theory/models_computation/L7706_fixed_window_coboundary_rigidity/_index|all-width additive-window obstruction]]
does not classify max-plus run maxima. The
[[theory/models_computation/L7707_automatic_finite_height_cut/_index|sparse finite-height theorem]]
shows that a hypothetical least-significant-first, right-padded automatic
well-founded comparison has ordinal
height at least omega on a density-one set; it does not rule out such a
comparison. Six- and eight-state comparison-core inputs are retained and
undecided. No model has reached the global transitivity and comb checks.

For integers \(k,m\ge1\) with \(2^k m-1>1\), the all-odd block has the literal states
\(n_j=3^j2^{k-j}m-1\), \(0\le j\le k\). If its source is a unit,
so is every state. In particular odd \(k\ge3\), \(m=1\), gives the
unit path \(2^k-1\to3^k-1\) in \(k\) odd steps. A scalar weak rank
with uniform two-sided bounds \(a n^\alpha\le F(n)\le b n^\alpha\),
where \(a,b,\alpha>0\), is impossible: the endpoint ratio grows like
\((3/2)^k\), contradicting weak descent and those bounds. This excludes
that numerical-growth class, not matrices whose values collapse on special
word families.

A natural scalar rank paying one on every odd edge dominates the actual
odd stopping count \(\sigma_{\rm odd}(n)\), up to its terminal value.
More precisely \(F-\sigma_{\rm odd}\) is weak on every edge. The even
analogue holds as well. These facts follow by telescoping after the rank
has proved termination; they do not assume termination as an unproved
premise in the sufficient-rank argument.

A scalar tropical rank bounded by \(W\operatorname{len}_3(n)+c\) and
paying one parity would give a uniform logarithmic bound on that parity's
stopping count. On the resolved trajectory from 1564063 there are 197 odd
and 136 even steps, with ternary length 13. For odd payment this yields only
\(197+F(1)\le13W+c\). An unrestricted \(c\) prevents deducing a lower
bound on \(W\) from that single trajectory. No analogous scalar stopping
bound follows merely from a finite lexicographic tuple with resets.

The surviving next construction is a new state-transition structure that
passes complete path synthesis, or a nonsequential matrix invariant with
its correlated cover. The unrestricted synchronous relation remains open
as well. These are precise missing inputs, not conclusions that the target
or the whole finite-comparison mechanism is false.
