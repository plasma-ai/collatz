---
name: research/models_computation/base_six_costs/argument
title: "Full base-six costs and the complete shortcut product"
desc: "The conditional natural-tuple descent and complete arithmetic product survive the additive obstruction; nonlinear universal payment remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:31:36Z
---

# Full base-six costs and the complete shortcut product

Standing: conditional convergence argument and exact fixed-table verifier at
author standing. No paying machine is held.
[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491 excludes the finite additive construction]].
The conditional implication and arithmetic interface below remain valid;
nonlinear register output is outside that obstruction.

## 1. The changed sufficient statement

Read the FULL canonical LSB-first base-six word of n, using a deterministic
finite table with nonnegative rational transition and terminal costs. Let
h(n) be the sum. The desired conditions are

    h(n)>=h(T(n)) for every n>1 with 3 not dividing n,
    h(n)>=h(T(n))+1 for every such odd n.                    (B6)

The unit margin loses no rational strictly paying solution, since a common
denominator scales every positive cost difference to a positive integer.
We do not normalize to odd parts: repeated division by two in base six
would require an additional unbounded relation, whereas ONE shortcut edge
has the finite relation below.

Given (B6), clear denominators and set

    G(n)=(1,0,n)       when 3 divides n,
    G(n)=(0,h(n),n)    otherwise.

These lie in N^3. On a nonunit even edge, n decreases and the first two
coordinates are fixed. On a nonunit odd edge, 3n+1 is not divisible by 3,
so the first coordinate drops. Units stay units. On their odd edges h
strictly drops; on their even edges h weakly drops and n strictly drops.
Thus every nonterminal edge decreases the ordinary lexicographic order on
N^3, which is irreflexive, transitive and well founded. An infinite halted
trajectory is impossible. This proves C CONDITIONALLY on (B6).

This repair does not rely on another bounded resolved hull. It pays 9->14
by the leading coordinate; 41->62 and every edge of the retained eight-odd
path remain actual unit-cost obligations. It strengthens the local payment
demand from just expanding odd-part edges to all odd shortcut edges, in
exchange for a finite exact arithmetic interface in the new representation.
Whether (B6) is necessary for C is unknown; no K is claimed.

## 2. Exact carry arithmetic and canonical guards

For a fixed source parity, a shortcut pair x,y satisfies

    2*y=a*x+b,

with (a,b)=(1,0) for even x, and (3,1) for odd x. The source's low base-six
digit fixes its parity. Let u_i,v_i be paired digits, padding beyond a word
with numerical zeros. Start c_0=b and update

    c_(i+1)=(a*u_i+c_i-2*v_i)/6.                            (C6)

Every numerator must be divisible by six, and the carry after both words
end must be zero. Telescoping gives exactly the displayed affine equation.
Conversely, its literal positive integer solution has these integral
carries. They stay in a fixed finite interval: c in [-2,a] is invariant
for a in {1,3,5}, once it contains the initial offset in {-1,0,1}.

An END letter, distinct from digit zero, may occur only just after a nonzero
digit; once ended, that track stays ended. No cost is charged for padding,
and the terminal cost is charged exactly once on that track's first END.
Both tracks must have consumed a digit. A three-valued source flag (zero,
exactly one, greater than one) excludes x=1. The unit guard is simply
u_0 not divisible by 3. All these flags are in the SAME paired product,
together with the source and target readout states.

This proves soundness and completeness for canonical finite words of one
positive ordinary integer and its actual successor. There are no
independently lifted suffixes, density guards or assumed abstract orbits.
The one-state unit product has 21 productive states. The unfiltered native
product has 23. A fixed readout is crossed with this finite arithmetic
relation and then trimmed to productive states.

## 3. Exact rational potential criterion

For a fixed readout table let d_e be the source cost minus target cost
charged on a product edge. Set a potential p(start)=0 and impose

    p(v)<=p(u)+d_e           on every productive edge u->v,
    p(u)+d_terminal>=eta    on each terminal edge,

where eta=1 on odd branches and 0 on even branches. Telescoping proves
(B6) on every accepted pair. Nonnegative cost variables and these potentials
form one rational linear feasibility problem.

Conversely, if costs satisfy (B6), there is no productive negative-weight
cycle: repeat it between a reaching prefix and an accepting suffix to get
a literal bad canonical pair. With no such cycle, shortest path costs from
the start are finite and give the required potentials, including every
terminal inequality. Thus infeasibility of the potential problem refutes
the specified transition table, not merely a convenient sufficient
certificate. Exact rational Farkas vectors certify the retained failures.

For concrete weights, `util/cegis.py` in L9490 evidence separates without floating point.
It finds a deficient terminal path or a negative cycle with an accepting
suffix, repeats the latter enough times, decodes the resulting single pair,
and checks its integer shortcut equation and cost violation directly. A
literal witness over 4096 columns is reported as an unresolved synthesis
interface with its cycle data; it is not silently turned into UNSAT.

## 4. Tests and the exact boundary of what failed

The complete products were calibrated against every literal pair with
2<=n<4096: 4094 edges without the unit filter, or 2729 with it. A separate
two-sided enumeration of ALL accepted pairs with at most four radix columns
agreed with integer arithmetic: 1078 native pairs, 719 native unit pairs,
1078 for 3n-1 and 905 for 5n+1. This tests both missing and spurious pairs.
The retained eight-odd path, 41->62 and 9->14 were replayed explicitly.

Fixed native unit tables with exact Farkas failures:

| State structure | Readout states | Productive states | Product edges |
| --- | ---: | ---: | ---: |
| one state | 1 | 21 | 120 |
| last base-six digit | 6 | 46 | 258 |
| last two base-six digits | 36 | 256 | 1413 |
| remember the initial digit | 7 | 69 | 384 |
| residue modulo 5 | 5 | 85 | 472 |
| residue modulo 7, with positional phase | 14 | 231 | 1276 |
| residue modulo 9, with positional phase | 16 | 110 | 599 |

The residue-state counts should be read directly from the retained tables;
the construction tracks both value residue and the current power of six.
No claim about all modular machines is made by these seven failures.

The unrestricted two-state census checks all 4032 tables in which state one
is reachable from initial state zero. The omitted 64 tables never leave
zero and are covered by the exact one-state failure. All 4032 full products
have exact nonnegative Farkas vectors; there are no UNKNOWNs in this census.
The compressed record retains each transition-table code and its vector.

An unrestricted three-state symbolic COMPLETE-product search timed out at
180 seconds; that result is UNKNOWN. A smaller symbolic search over sixty
literal unit edges (n<80 plus the retained path) reports UNSAT. This is a solver report, not the separately replayed two-state
census. The full-product encoding has therefore not set the best practical
search boundary.

A four-state finite-sample candidate did satisfy those sixty edges. The
complete separator then produced the actual even unit edge

    110 -> 55,  h(110)-h(55)=-12861,

which falsifies it. Adding that edge left the next symbolic search UNKNOWN
at its sixty-second timeout. The candidate, exact weights and counterexample
are retained with L9490 as `evidence/assets/four_state_candidate.json`. This failure selects a concrete
repair: constrain the halving branches before asking a table to fit more odd
payments. It does not exclude all four-state costs or the full class.

That refinement has also received its first test. The universal halving
subproduct has seven productive arithmetic states and 36 edges. It was
imposed symbolically, together with the sixty literal sample constraints,
for four-state and six-state readouts. Both searches timed out at ninety
seconds without a model: UNKNOWN. Separate searches with every weight at
most 128 and 92 literal obligations also timed out for four and six states.
These results are computational limits, not infeasibility certificates.
Both halving encodings passed a nontrivial positive control: the one-state
cost h(n)=base-six length(n) satisfies all weak halving inequalities. The
fixed-table LP retained exact rational potentials, and the symbolic table
encoding accepted these fixed costs too. Odd payment is still absent.

## 5. Controls and the remaining construction

With the native control formulas 3n-1 and 5n+1, the finite products reject
the last-digit costs by exact Farkas vectors. More decisively, their actual
shortcut cycles through 5,17 and 13,17 were all decoded through the product.
Summing each cycle's source-minus-target coefficients gives zero, whereas
the sum of its strict odd margins is respectively 2,7,3,3. Thus no all-edge
cost of ANY representation can meet these control obligations.

Why the previous two barriers do not decide (B6): the binary proof needs
long balanced periodic tails with denominator 3^d in a radix coprime to 3.
But 3 is not a unit modulo 6^L: the reduced centres -C/3^d, with 3 not
dividing C, are not 6-adic integers and have no LSB 6-adic expansion. The
balanced binary-tail premise therefore does not transfer. The
parity proof needs the special word transfer 1^r 0^E 1^s between fixed-length
parity windows. It is not a statement about base-six digit words. Neither
proof can be transferred by renaming its alphabet.

The finite additive construction is excluded by
[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491's component-mean and AP-window argument]],
which also excludes binary-plus-ternary additive sums. This does not
reclassify timeout reports as solver refutations. The construction gap
therefore lies outside the specified additive classes.

A concrete open replacement uses natural-valued matrix readouts. For
nonnegative integer digit matrices M_d and vectors v,o, put
h(n)=o M_(last digit)...M_(first digit) v. A canonical END may freeze the
register vector. Cross two copies of the registers with the same complete
carry product and a constant coordinate. Seek a rational polyhedral cone
K_s at every product state: the initial vector belongs to K_start; every
paired linear update maps K_s into its target cone; and the terminal linear
form h(source)-h(target)-eta is nonnegative on K_s, where eta is one on
odd sources and zero on even sources. Homogenizing eta with the constant
coordinate makes every condition a cone inclusion or a linear inequality.

For fixed matrices and finitely generated rational cones, these are finite
exact rational checks, by checking their generators. Induction over a
complete canonical path proves unit payment, and h is a natural number.
The tuple argument in section 1 therefore applies. These conditions are
sufficient; no completeness or synthesis decidability is asserted. The
missing objects are a paying matrix readout and its correlated cones.
The [register analysis](registers.md) gives the necessary properness condition,
the expanding/positive/diagonal class obstructions, and exact finite tests.
Those obstructions leave general sparse non-diagonal register dynamics open.

## Retained arguments and standing

The bounded census is [[theory/models_computation/L9490_base_six_cost_census/_index|L9490]], with the complete product, exact duals and discovery interface in its evidence. The two arbitrary-state obstructions are [[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|L9488 for normalized binary costs]] and [[theory/models_computation/L9489_parity_window_cost_obstruction/_index|L9489 for parity-window costs]]. All are author-recorded. L9491 excludes the base-six additive sufficient condition without deciding arbitrary nonlinear readouts. Its necessity for convergence is unknown.
