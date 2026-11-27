---
name: research/models_computation/automatic_order_compatibility/return_compatibility/sparse_policies
title: "Sparse policies and literal composition constraints"
desc: "Exact selected-path and threshold encodings expose necessary cuts and a failed support, while the support-changing all-input construction remains open."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Sparse policies and literal composition constraints

***

This is a finite construction method and its exact interface to the
whole-C sketch. It does not infer universal payment from a finite fit.

The fixed instance has 43 unit sources (all units from two through 64 and source 80), two coordinates,
two active states per coordinate, a permanent zero reference with missing
final path, and an isolated fallback of cost nine per ternary digit. Every
active seed, transition, reset and final cost is absent or in {0,1,2,3,4}.
The value at one is separately zero. At least one active final is present.

## Selected-path dual form

For a fixed finite input n, enumerate every active path, including paths
which reset from the reference after any digit, and the fallback path.
Its output F(n) is the minimum of finitely many linear cost expressions.
On this packet, replace an absent cost by 100: every fallback is less
than 100, so a path using any absent edge cannot attain the minimum.
This sentinel is a finite-instance encoding, not the universal semantics.

For two finite sets of path costs A and B and delta>=0,

    min A >= min B + delta
      iff there exists b in B such that every a in A satisfies a>=b+delta.

The forward direction chooses a minimizing target path. The reverse
direction uses min B<=b. Consequently a selected target path gives a
sufficient linear policy, and allowing every target selection is exact.
No assumption is made that the selected path is minimal after parameters
are reoptimized. The sufficient implication remains valid regardless.

For a lexicographic pair, require weak first-coordinate payment on every
edge and either strict first-coordinate or strict second-coordinate
payment. The second alternative need not impose first-coordinate equality:
weak first payment and strict second payment already suffice. The combined
formula is equivalent to ordinary strict lexicographic payment.

## Exact threshold encoding

`evidence/util/thresholds.py` represents a path value v by the Boolean thresholds [v<=k].
An absent parameter has all its thresholds false; a present parameter c
has exactly the thresholds k>=c true. Monotonicity clauses give exactly
the five finite choices and absence. A prefix of length l has each finite
active value at most 4l, so values above that threshold mean absence.

For an active path and a parameter p,

    [v+p<=k] iff OR_(c=0,...,4) ([p<=c] AND [v<=k-c]).

A minimum is the disjunction of its path thresholds. Adding the fallback
makes output thresholds true at and above nine times word length. These
identities are exact with missing paths; they neither wrap arithmetic nor
replace infinity by a finite path in the mathematical model.

Weak payment a>=b is the conjunction, over all thresholds, of
[a<=k] implies [b<=k]. Strict payment a>b replaces k on the right by k-1.
The last finite fallback threshold is included. Together these clauses
give an exact finite Boolean encoding of the cost-four construction.
Every SAT assignment is decoded and replayed through ordinary integer
min-plus evaluation before it is used.

## Conflict-guided lexicographic synthesis

Fix a weak first coordinate f, and let E be the sources on which
f(n)=f(T(n)). A second coordinate must pay all edges in E strictly.
If no allowed scalar coordinate can pay some C subset E, then every
feasible lexicographic pair must satisfy

    OR_(n in C) (f(n)>f(T(n))).

This is a necessary cut on the first-coordinate construction. It remains
valid for all first-coordinate costs and support patterns. It is stronger
than discarding one numeric parameter assignment. The proof is immediate:
if f were equal on every edge of C, its second coordinate would pay an
infeasible scalar instance. The argument requires a complete scalar
infeasibility test; a fixed-policy UNSAT or timeout does not supply a cut.



The exact retained cores have respectively 12 and 18 sources. The first is

```text
23,31,35,38,41,43,46,47,53,62,64,80.
```

It is not asserted minimal: two deletion attempts were unresolved. The
second is in `scalar_cores.json`. Complete scalar infeasibility for each
is rerun by the full evidence entry point, using the exact threshold
encoding and Kissat. There is no independent solver proof object. These
give necessary first-coordinate cuts, not an exhaustion of all possible
weak first coordinates. Thirty-one retained weak-coordinate assignments
are replayed; their equality packets remain available for further cuts.
The two-active-state cost-four pair on the original 43 sources is open.

## Changed support and a composed-path failure

Allowing three active states per coordinate, plus reference and fallback,
produces the exact five-state tuple of
[[theory/models_computation/L7726_sparse_residual_collision/_index|L7726]].
It pays all 43 sources, but fails 66 of the full 191 literal edges. Its
first numerical unit failure is \(71\to107\), with tuples \((4,0)\)
and \((4,6)\). Its terminal-row identity also forces equal outputs on
the native eight-step path \(263\to^+251\).

Keeping precisely this support and allowing every present cost to vary
independently through zero to four is infeasible on the complete literal
packet. A 38-source core is retained. Every source in that packet is a
ternary unit, so this is a necessary instance for the unit-rank construction.

The raw composition \(297\to^+425\) requires a domain distinction.
Its source is divisible by three. It is a valid mandatory edge for a
comparison on all positive integers, but the raw inequality
\(F(297)>F(425)\) is not necessary for a rank defined only on ternary
units. The lift in L7723 compares \((F(446),1)\) at 297 with
\((F(425),0)\) at 425, because 446 is the actual unit entry.
The correct unit-path constraint is \(F(446)>F(425)\), supplied by
the eight remaining native steps. Their affine block is
\(256y=243x+422\), with \(x\equiv190\pmod{256}\).

The corrected finite test consists of the 43 native unit edges plus the
three paths \(263\to^+251\), \(446\to^+425\), and
\(500\to^+244\). Every intermediate value is a unit. For the same
fixed support and cost bound it is infeasible: a retained 27-source core
contains only \(263\to^+251\) among the added paths. Its full replay
contains no fixed minimizing-policy assumption. Thus merely retuning this
support cannot pay even that genuine unit composition together with the
retained native edges.

The separate stronger test with \(297\to^+425\) also has a retained
29-source infeasibility core. Its verdict is true at that stronger scope;
it cannot be used as a necessary obstruction to a unit-only rank. The
evidence keeps both inputs distinct. All three support tests are bounded
author solver results without independent proof objects; different supports,
larger costs and additional states are not excluded.

## Tested support repair and full path to the target

Permitting the three-active-state support itself to change yields a second
exact tuple, retained as `unit_composition_parameters.json`. It pays all
43 native unit edges and all three corrected unit compositions. It removes
the first tuple's terminal-row equality, but is still not an all-edge rank:
\(67\to101\) has equal tuples \((6,0)\), and 70 of the 191 literal
calibration edges fail. L7726 records both fits and their exact failures.
The failure at 67 is the first unit failure in numerical order.

The original two-active-state cost-four instance remains unresolved. The
stronger freely changing three-active-state test with the raw nonunit
constraint also remains unresolved; it is no longer the required unit test.
The shared-prefix bit-vector and integer-linear time limits certify no
infeasibility. `evidence/produce.py` defaults to the corrected unit packet;
`--packet raw_compositions` explicitly selects the stronger alternative.

The next construction must control the minimizing paths and relative costs
at the remaining failed unit edges while retaining the successful literal
compositions. The selected-path dual form and scalar conflict cuts expose
those obligations. The second fit is a tested repair of a compatibility
failure, not a certificate obtained by expanding a finite sample.

A passing assignment must next pay all 191 literal calibration sources.
Then the substantive universal step is to construct the actual paired
source/quotient invariant cover of
[[theory/models_computation/L7723_missing_boundary_minplus_certificate/_index|L7723]].
Whole-cone propagation and one uniform paying coordinate per final cone
must hold for every digit and ordinary source. Missing final paths cannot
be replaced by finite prices. A larger finite fit does not discharge this
step, nor imply transitivity for a different comparison.

The signed and quinary cycles obstruct every actual all-edge natural tuple.
The construction has not yet identified a ternary positive-offset feature
that resolves all these obligations. The native append-two boundary,
unlike the halving positive control, remains unpaid universally.
