---
name: research/models_computation/automatic_order_compatibility/invariants_and_budgets
title: "Regular invariants and coupled divisibility budgets"
desc: "Exact unary comparisons and dense readout balances isolate the open state-dependent budget construction."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T21:49:15Z
---

# Regular invariants and coupled divisibility budgets

[[research/models_computation/automatic_order_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/_index|evidence/]]: Portable integer witnesses, complete finite products, solver cores and rational rank failures.

***

The target is global halted shortcut descent on one ordinary positive
integer. A synchronous strict transitive well-founded comparison containing
every edge would suffice. A total natural tuple strictly decreasing on
all ternary-unit edges also suffices: units are forward invariant, and
a nonunit reaches its first unit after v2(n)+1 steps. Prepend that finite
exit clock to the unit rank evaluated at the exit. No such global rank
or comparison is constructed.

## Regular separation and bounded levels

[[theory/models_computation/L7713_regular_level_and_reachability_bounds/_index|Bounded-level fooling pairs and exact reachability distortion]]
provide two distinct restrictions. For every finite h>=r, an NFA between
L_r and L_h requires at least 2*3^(r-1) states. Exact forward reachability
is not synchronous regular, using explicit terminating inputs only.
The retained 170-prefix clique is a finite LSB-first DFA separator bound;
it is not an unbounded state lower bound. Reversal makes separator
existence equivalent for LSB right padding and MSB left padding; it does
not preserve deterministic state counts.

A hypothetical strict transitive all-edge comparison S gives regular
forward-invariant downsets D(n)={m:n S m} that exclude n and its ancestors.
For a Q-state LSB recognizer, fixing the source requires at most
Q*(bit_length(n)+1) states, with canonical guards included. Such a downset
need not lie inside any bounded odd-step level. The one-track fooling
construction cannot be transferred to pairs merely by pairing with one:
21,5,9,11 all reach one, including both cross words.

For equal-length pair-prefixes (x,y),(x',y') of length L, a shared tail
(a,b) and two literal affine blocks must solve

    h=(3^o*x+C-2^k*y)/2^L,
    g=(3^o'*y'+C'-2^k'*x')/2^L,
    Delta=2^(k+k')-3^(o+o'),
    a=(3^o'*h+2^k*g)/Delta,
    b=(2^k'*h+3^o*g)/Delta.

The numerators must give integer positive tails and the two actual paths
must satisfy parity and halt guards. A primitive-root calculation alone
does not supply those joint conditions. An unbounded family of genuine
positive/negative conflicts remains unknown. Two diagonal prefixes cannot
be distinguished by a diagonal negative completion, though a reversed
orbit completion can still distinguish them.

## Exact unary invariants and attempted costs

[[theory/models_computation/L7714_regular_invariant_partial_comparison/_index|The seven-state invariant U and its partial comparison]]
provide an all-input construction, failing edge inclusion at 9->14.
Its weak Boolean coordinate is valid, even though bounded. A natural
leading coordinate cannot drop infinitely often on a fixed infinite
path; it would stabilize, leaving the zero-drop paths for later
coordinates. Regularity of a zero language alone does not construct
those later payments.

A second invariant V consists of powers-of-two multiples of the odd
values on the resolved orbit of 62. The retained 58-state DFA contains
62, excludes 41 and is forward invariant on all integers. Every one-pair
congruence merge fails invariance or exclusion; that is not a general
minimization theorem. Ten-state saturated synthesis was undecided in
two bounded searches. The portable synthesis helper retains its exact
all-input product obligation. Building V used the resolved orbit of 62;
assuming all such spines finite would assume the target.

Minimum same-length Hamming distance to U, with the highest bit fixed
at one, fails weak descent: F(41)=1<F(62)=2. With fixed costs alpha for
0->1 and beta for 1->0, F(41)<=beta, whereas F(62)=2*beta. The admissible
six-bit integers are 32,34,40,42,44,45,48,52,53, each requiring at least
two deletions from 62 and some exactly two. If beta=0, deleting lower
ones makes the cost identically zero.

Allowing each of the seven U states its own positive substitution cost
still fails weak descent on the actual eight-odd-step path

    51978239 -> 77967359 -> 116951039 -> 175426559 -> 263139839
    -> 394709759 -> 592064639 -> 888096959 -> 1332145439.

The initial v2(n+1)=13 pays eight, leaving five. A replayable exact integer
SMT encoding is UNSAT on these eight sources. This is an author-recorded
solver result, without a separate proof object. Both U and V Boolean
coordinates are constant along this path, so prepending them cannot repair
it. Allowing zero substitution costs was also tested: weak descent with
F(7)>=1 has a 22-source UNSAT core; weak descent with strict payment at
41->62 has a 17-source core. All three cores are rebuilt by the evidence.
Other state graphs, paying edges and coordinate structures remain open.

## Dense readouts and a coupled budget repair

[[theory/models_computation/L7715_dense_word_readout_balances/_index|An exact 85-edge balance]]
excludes every finite signed linear lexicographic readout on L7710's
20916-state dense joint machine. Appending exact v2(n), v2(n+1), v2(n+10)
and binary length breaks that identity, but a 115-edge balance excludes
the enlarged cone when the v2(n) coefficient is nonnegative. This settles
the specified dense readout problem; enumerating its complete comparison
graph is unnecessary. No general sequential or synchronous exclusion follows.

The tested repair couples budgets to the final word state q(n):

    Psi(n)=(Phi(n),bit_length(n),
            (1_{q(n)=q}*v2(n+a))_{q,a in {0,1,10}}), n>1;
    Psi(1)=0.

Here q ranges over all 20916 states; a ranges over {0,1,10}. Nonnegative
rational coefficients give a total natural scalar after clearing
denominators. The exact divisibility depth is not truncated. Four concrete
fits pass respectively 475,483,491,499 literal source constraints, including
the entire 191-source block packet. Their first failed unit edges are
514->257, 560->280, 517->776 and 523->785. All coefficients and eight failed
edges per candidate are retained and exactly replayed. The final failure
has ranks 4937/35 and 1271/7. Adding failures can change which earlier
untested source fails; no monotone improvement is asserted.

[[theory/models_computation/L7717_sequential_tuple_obstruction/_index|The finite sequential tuple obstruction]]
excludes a bounded-below discrete tuple in this coupled class, even with
rational signed weights. Its proof counts inside one positive integer's
parity progression and exhausts bounded zero-rate endpoint coordinates;
it does not independently pump binary and ternary states. This is an
author-recorded argument, not an independent examination. The finite fits
and their exact failures remain useful calibration inputs.

**Remaining link:** construct a sparse whole-source invariant outside that
sequential class. The
[[research/models_computation/automatic_order_compatibility/joint_word_costs/sparse_construction|reset/counter construction with missing final paths]]
has an unknown cost-four finite instance. Its output and quotient must
still be observations of the same integer; a finite fit alone would not
supply uniform all-input payment.

Q=EOO satisfies y+10=9*(x+10)/8 and spends three units of v2(n+10).
Its positive centre never vanishes. For signed ternary Q, x-10 vanishes
at the actual Q cycle x=10. Quinary Q instead has
17*y+14=25*(17*x+14)/8, also a finite positive budget for Q alone.
Thus local positive centres do not solve compatibility between different
blocks. The literal signed and quinary cycles are rebuilt in the evidence
and have zero total feature difference for every proposed function.

[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|Whole-source-cone propagation]]
and [[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_index|restriction to zero-cost complete paths]]
remain usable sufficient tools. The changes of representation above do
not supply their missing ternary payment conditions.
