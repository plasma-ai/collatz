---
name: research/models_computation/automatic_order_compatibility/minplus_construction
title: "Min-plus construction with literal source and quotient guards"
desc: "Exact finite presentations, failed natural rank candidates, and a surviving finite-cover construction for global Collatz descent."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T17:43:54Z
---

# Min-plus construction with literal source and quotient guards

[[research/models_computation/automatic_order_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/minplus_construction/evidence/_index|evidence/]]: Portable exact failures, literal calibration inputs, a path certificate and finite min-plus construction programs.

[[research/models_computation/automatic_order_compatibility/minplus_construction/representation_limits|representation_limits]]: Exact counterexamples separate scalar conservation, later lexicographic coordinates, automatic orders and literal block tails.

***

The target is that every positive integer reaches one under the halted
shortcut Collatz map. A finite natural lexicographic tuple decreasing on
all unit edges, where a unit satisfies \(3\nmid n\), would suffice.
No such tuple is constructed here. The live link is compatible global
payment across different literal parity blocks, not termination of the
finite searches described below.

The [evidence](evidence/_index.md) retains small defining models, their
exact failures, a complete 191-source literal input packet, and portable
construction programs. All mathematical standing here is author-recorded.
The source packet is a necessary finite test, never an all-input proof.

## Complete route and present standing

1. Canonical source words and division by two retain one ordinary integer.
   The quotient transducer emits \(\lfloor(3c+d)/2\rfloor\), updates
   the carry modulo two, and appends two at an odd complete boundary.
   Initial zero suppression, short inputs, the unit condition and the halt
   at one are explicit. This semantics is proved.
2. Natural min-plus series can define a finite natural tuple. Totality
   follows from nonempty seeds, outgoing support for every state/digit and
   finite final costs, or from the bounded-cost completion below. A strict
   tuple comparison is irreflexive, transitive and well founded. This
   sufficient route avoids any assumption that its comparison has a
   synchronous binary presentation.
3. [[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|The finite source/quotient certificate]]
   gives sufficient whole-cone conditions for every unit edge and an exact
   nonunit lift \((F(e(n)),\tau(n))\). The implication to global
   termination is proved. **Open:** construct a paying ternary instance,
   allowing a finite union of compatible cones.
4. [[theory/models_computation/L7710_exact_minplus_word_quotients/_index|Future-cost clipping and weighted quotients]]
   give exact finite word presentations for the specified models. Where
   available, they expose the complete source/quotient path problem to
   [[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_index|the fixed-machine synthesis criterion]].
   **Open:** choose a structure passing it. The 50-state example fails;
   the 20916-state dense example also fails, by
   [[theory/models_computation/L7715_dense_word_readout_balances/_index|an exact 85-edge signed-readout balance]].
5. The original synchronous alternative also remains open: construct an
   irreflexive, transitive all-edge comparison satisfying the retained
   comb criterion. The finite-centre and endpoint-window barriers do not
   exclude arbitrary synchronous comparisons. The failures in
   [representation limits](representation_limits.md) block proposed
   shortcuts to a general obstruction, not this alternative.

## Literal candidates and exact failed edges

All coordinates read most-significant-first ternary words, with a seed
for each leading digit, three min-plus digit matrices and a final row.
The terminal tuple is overridden by zero at one. Stored negative costs
denote absence, not negative arithmetic weights.

| Model in `evidence/assets/models.json` | Finite input | First failed unit edge | Source and target tuples |
| --- | --- | --- | --- |
| `bounded` | 25 sources below 40 | 43 to 65 | (8,7) to (8,7) |
| `sparse` | 33 retained sources | 41 to 62 | (5,3) to (5,4) |
| `dense` | 41 retained sources | 55 to 83 | (115,115) to (115,117) |
| `policy` | the same 41 sources | 80 to 40 | (96,24) to (116,76) |

The sparse model has costs at most two and three states per coordinate.
It is partial: the first coordinate is undefined at 58, and the second
has empty support at the word \(121121_3=448\). The exact completion
below makes it total while preserving every finite value. Its failure
at 41 remains. The dense and policy models are total already. They have
respectively 65 and 68 failed edges in the full 191-source packet;
the sparse model has 75, counting undefined outputs as failures. A later
first small failure is therefore not a uniform improvement on the literal
calibration.

The sparse model's failure is already the distinct-block calibration
\(54\to27\to41\to62\), with \(8\cdot62=9\cdot54+10\).
Its lifted endpoint tuples are \((5,3,2)\) and \((5,4,0)\).
The binary depth \(v_2(n+10)\) drops from six to three without paying
the rank. The dense model pays this block, but fails on the all-odd path
\(55\to83\to125\to188\), whose centre is \(-1\).
The policy model pays 55 to 83 but fails on an even handoff. These are
actual integer transitions; no incompatibly pumped residues are involved.

## Two exact completion reductions

If every finite seed, transition and end cost is at most \(W\), an old
finite output on a word of length \(L\) is at most \((L+1)W\).
Add one disjoint state with seed and every digit-loop cost \(2W+1\),
and end cost zero. Its output is \((2W+1)L>(L+1)W\) for \(L\geq1\).
It preserves every finite old value on every word and fills every hole.
For the sparse model the fallback is \(5L\), giving \(F(58)=(20,6)\).
This is a global completion with one extra state per coordinate.

A different reduction keeps the state count on a finite sample only.
For nonnegative costs and finitely many words with finite old outputs,
replace every absent parameter by an integer \(H\) larger than every
old sampled output. Every newly admitted path pays at least \(H\),
while an old minimizer remains. All sampled values are preserved.
Consequently unbounded all-finite templates cover arbitrary sparse
templates of the same dimensions on finite input with finite scores.
This does not give a global dense representation of every sparse series.

## Exact representations and scoped obstructions

The bounded model has infinite raw projective orbits, but future-cost
clipping gives exact 16-state and 22-state sequential presentations.
Their reachable product has 50 states. Complete path synthesis builds
276 comparison states and 989 edges. The retained exact primal/dual
certificate has two stages and leaves 988 residual edges, including
the complete literal edge 4 to 2. It excludes every finite tuple of
nonnegative transition and end weights on that particular word structure.

Adding residue modulo eight gives 312 word states. Appending the exact
binary and ternary depths at
\(-1,-5,-23/11,-73/49,-251/115,-10\) gives 1260 features.
[[theory/models_computation/L7711_run_and_budget_feature_balances/_index|The 519-edge positive balance]]
excludes every finite signed linear tuple on this strengthened readout.
The same claim retains a 19-edge obstruction for the 21 run features and
a 297-edge obstruction coupling them to the separate 230-state structure.
None excludes nonlinear coupling or budget-dependent state transitions.

The dense model has exact raw closures of 251 and 978 states. Weighted
future-function quotients reduce them to 187 and 529 states, with all
3687 transition and 1229 final identities checked. The complete word
product has 20916 states. A smaller enumeration cap is not an obstruction:
the product is fully closed. L7715's separate 85-edge certificate excludes
every finite additive lexicographic readout on it, even with signed weights.
State-dependent valuation readouts remain outside this exclusion.

## Tested repairs and unresolved finite inputs

The sparse pair's fixed two supports, with all end costs finite and all
other finite parameters arbitrary nonnegative integers, are infeasible
on `extended_sources.json` (41 unit edges). Four total-support repairs
fill the second coordinate's empty column for digit one: add an edge to
state zero, one, two, or all three. Each remains infeasible with unbounded
nonnegative costs. These are exact finite solver outcomes for those
supports. They do not exclude all three-state series: the retained dense
41-source model is an explicit counterexample to that extension.

Fixing the minimizing predecessor and final choice at every sampled word
prefix gives another guarded repair. Every choice is accompanied by all
linear inequalities proving it is a minimizer. The dense anchor's choices
on the 49-source input are infeasible. Its choices on 41 sources admit
the policy model: an exact rational solution with largest cost 92,
scaled by two to natural costs at most 184. That model's actual choices
on the full packet are infeasible. Different minimizing-path patterns
are not excluded.

The unrestricted dense three-state, two-coordinate problem, with
unbounded costs, is unresolved on both the 49-source and 191-source
inputs. The bounded first tests returned unknown, not infeasibility.
The latter packet contains every unit source in all seven retained
outside calibration paths and in the tested finite \(EOO\) chains,
plus the candidate counterexamples; its largest source is 10115979434.

For constant-cone synthesis with two coordinates and two states, natural
costs at most one and finite bounds in \([-2,2]\) or infinity are
infeasible. The cost-four/bound-eight self-loop template and the
cost-two/bound-four arbitrary total-support template are unresolved.
The halving control passes the complete certificate. A finite union
repairs the exact two-target-state counterexample in L7712, but no
paying ternary union has been constructed.

## Controls, post-mortem and next construction

Every proposed all-edge rank is calibrated against the literal signed
cycles beginning at 5 and 17 and quinary cycles beginning at 13 and 17.
Their native odd append digits are one and three respectively; the
ternary positive-offset boundary appends two. The controls forbid a
universal paying rank by actual cyclic descent. The candidate failures
remain entirely within the ordinary positive ternary map.

Fixed readout reweighting failed at exact feature balances. Support
changes escaped those balances and produced total candidates, but the
literal budget handoff still fails. Infinite projective orbit also did
not certify a new class: the future-cost quotient collapsed it exactly.
The next attempt should therefore use the full 191-source packet and
either choose different minimizing-path cells, construct a finite union
of source/quotient cones with whole-cone transitions, or solve a factored
complete path problem for the new dense structure. Each has a concrete
first test already defined here; no finite fit alone supplies the missing
all-input implication. General ordinary matrix cones and synchronous
ordinal comparisons remain alternatives outside these scoped failures.

[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/_index|The dense readout balance and coupled-budget repair]]
settle arbitrary finite additive readouts on the 20916-state transition
product. The exact state-dependent valuation replacement remains open.
