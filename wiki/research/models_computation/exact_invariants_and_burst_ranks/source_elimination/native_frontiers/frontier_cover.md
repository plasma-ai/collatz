---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/frontier_cover
title: "Failure of fixed-residue continuation covers"
desc: "A complete15-state frontier loses every originally cheaper continuation when only three minima per ternary residue are retained, even with unlimited later clocks."
tags: []
sources: []
created: "2026-10-30T11:13:50Z"
updated: "2026-10-30T11:13:50Z"
---

# Failure of fixed-residue continuation covers

***

For a positive original n and a complete inverse frontier F, the proposed
selector retains only the s smallest ordinary states in each residue modulo3^M.
It asks to preserve a donor below n, allowing entirely different continuations.
[[theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure/_index|The complete-frontier counterexample refutes this assertion for M=1 and s=1,2,3, with unlimited later clocks]].
Its canonical proof constructs the15-state layer at original59273317,
retains9 states, and checks that every smaller positive original avoids them.
The discarded branch pays15400959 at total inverse clock25. No inverse payer
has been found before the pruning cut8; the example is not a late deletion
of a previously found cheap head.

[[theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_index|The same-continuation obstruction alone leaves alternative-word minima open]];
the complete finite ordinary induction supplies that additional conclusion
for this fixture. It does not refute every precision/width pair or all
source-specific adaptive selectors.

## Bounded-odd-depth repair

The following repair is valid. Suppose x<y are positive integers and
x=y mod3^D. For **every** native inverse word w from y with at most D odd
letters, the same word is native from x and has a strictly smaller positive
endpoint. There is no bound on the number of E letters in this statement.

Proof: after a prefix of length r with k odd letters, the endpoint difference
is

    2^r*(y-x)/3^k.

Before every required O, k<D, so the difference is divisible by3 and the two
inputs satisfy the same native congruence. Induction makes every prefix
integral. A native inverse O maps a positive integer at least2 to a positive
odd integer; E preserves positivity. The final difference is strictly
positive. Thus one smallest state in each residue modulo3^D preserves every
original-price payer whose remaining odd depth is at most D, with the same
literal continuation. This proves the bounded-odd-depth cover, including
unbounded even waits; it is not merely a successful finite test.

The repair's exact failure point is supplying D for an unrestricted cheap
continuation. L5264 bounds exponents at fixed remaining odd depth and shows
why its safe normalization periods become inactive at large depth. It gives
no bound on that depth. The two-wait family here has w<N and v<=4702, so one
can select an enormous finite precision for that restricted language, but
this does not give a useful compressed graph or a bound on the general
native-word supplier. No conclusion about all words follows by extrapolating
a finite successful cover.

## Source-specific finite profiles

The following separate panels use the prescribed ordinary input, not the compact counterexample.
Starting at the same first fractional ordinary entry

    y=(16384*X-29567)/3^8, X=2^N,
    n=(512*X-1129)/729,

complete affine frontiers at cuts8,12,16,20 were expanded through16 further
clocks, with all native choices and the entire actual denominator retained.
Their sizes are11,35,111,346; the largest final layer has34241 states. The
whole affine order is exact: cross-multiplied constant differences have at
most141 bits, whereas the actual exponent N itself has7451 bits. Thus a
nonzero leading coefficient determines the actual sign; ties are settled by
the exact constant. This is an ordinary Archimedean comparison, not a floating
score or a small substituted source. All reported witnesses separately replay
the raw affine native guard.

Present-value pruning fails even to preserve the minimum at a specified
remaining clock on this actual source:

- At cut12, retaining one state per residue modulo3 first changes the exact
  minimum after4 further clocks. The full witness is
  EOEEOEEEEEOOOOEO, with state
  (1073741824*X-2105644829)/3^15. The pruned minimum is
  (1073741824*X-2119993736)/3^14.
- At cut16, the same rule first fails after4 further clocks.
- At cut20, one state per residue modulo3 first fails after5 clocks;
  three per residue modulo3 and one per residue modulo9 both first fail
  after13 clocks. The full witness there is
  EOEEEEOEEOOEOEOEEOEEOEEOEOOEOOOOO, with state
  (140737488355328*X-272126789231425)/3^24. The corresponding reduced
  minima have denominator3^23.

Every one of these endpoints is still above the unchanged n. The minima over
all lengths up to16 happened to agree because an earlier endpoint was
smaller. This is explicitly NOT a counterexample to source-specific *payer*
coverage at arbitrary length. It is a counterexample to the stronger
exact-depth-minimum preservation one might use to justify that coverage.

Precision16, sufficient by the proved bounded-depth lemma, preserves every
exact-depth minimum in all four panels. It keeps all11,35,111,346 frontier
states: there are no collisions to compress at that precision. Three ternary
digits also happen to preserve the tested profiles, but no all-depth theorem
is inferred. The repair therefore has a proved finite-odd-depth guarantee and
an exact missing input, a useful source-dependent odd-depth bound or a new
all-depth relation between alternative continuations. No such relation is established here. Merely widening a beam would not supply it.



## Controls, integrality and current verification

The bounded-depth lemma also holds with inverse(2x-c)/a for
(a,c)=(3,-1),(5,1), replacing3^D by a^D. It does not prove acquisition.
For original5, the3x-1 future is{5,7,10}, disjoint from the combined smaller
futures{1,2,3,4}. For5x+1 the future is5 followed by the cycle through13,
disjoint from the smaller futures{1,2,3,4,8}. Thus the controls retain a
failure of universal acquisition even though their local dominance lemma holds.

Every inverse guard, every integer q in the finite induction and every
actual-source affine divisor refers to one ordinary positive integer. No
rational, adic or density substitution pays the original price. The proof
bridge and complete Python cover are author-recorded. The scalar implementation
is an optional independent computational method by the same author, not an
independent review or a new verification tier. The retained controls and literal
fixture checks exercise9175 obligations. The universal acquisition and
arbitrary-original transport gaps remain open.
