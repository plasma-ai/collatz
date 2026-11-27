---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching
title: "Source-conditioned same-radius switching"
desc: "An open ordinary-cycle exclusion with complete neighboring sources, primitive-ray reconstruction and exact reference-cost controls."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T21:53:04Z
---

# Source-conditioned same-radius switching

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/arithmetic_selection|arithmetic_selection]]: The exact divisor split, feasible discrepancy profiles and full-prime controls separate proved arithmetic from the missing ordinary-source selector.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|escape_suppliers]]: Cycle range estimates and exact lift digits isolate the open lifetime estimate; narrow ordering does not survive general induced offsets.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence/]]: Replay inputs and explicit failure checks for adjacent sources, failed suppliers and complete rational control constructions.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/failed_suppliers|failed_suppliers]]: Exact reference, minimum-only, count and deletion counterexamples preserve the distinctions needed by an ordinary-source repair.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/fixed_source_scope|fixed_source_scope]]: Scaling, minimum counts, native coast embedding and rotation multiplicity have distinct logical scopes.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/_index|paid_sources/]]: A strict rank for one fixed block family, exact word cancellation and the open cost of changing normalization.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection|reference_selection]]: Exact failures of simple reference selectors retain both ordinary sources, complete futures and the unresolved closing case.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/source_lifetime|source_lifetime]]: A unique primitive lattice ray retains every adjacent source and future, but its conserved denominator leaves a uniform lifetime estimate open.

***

The open target is

\[
D(w)\nmid K_0 S(w),\qquad K_0=K/5,
\]

for every nonempty positive-closing binary word in the exact system below.
Equivalently, exclude an ordinary cycle at offset K whose every phase is
divisible by five. The full assertion \(D\nmid KS\) is stronger: it also
excludes the literal denominator-five branch and is only an auxiliary here.
The target is not proved or refuted.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/paid_sources/_index|full source-payment argument]]
gives a strict rank for a fixed adjacent-swap block family, a full gcd bound
for its two-run words, and exact source controls for changes of normalization.
It retains every induced offset and both complete contexts. Its unresolved
link is paying changes of multiplier and normalization on the actual
fixed-radius zero-source path; its finite asymmetric counterexamples do not
refute that domain.


Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.

## Source and scope

The common-coast return uses the same positive ordinary source

\[
Z=2^{17}(3^{82}u+N),\qquad u\equiv2\pmod{243},
\]

with

```text
N = 11839660693375499763094865902530833059878748532867040171455559530.
```

Its normal form has \(s=263+t,r=107+t\); the slice \(t=159,160\)
gives the two letters above. The affine change of variables conjugates

\[
R_t(u)=\frac{3^{107+t}}{2^{263+t}}
       \left(u+\frac{N}{3^{82}}\right)+\frac{50005}{2^{17}}
\]

to \(T_x^K\), using \(K=2^{17}N+50005\cdot3^{82}\).
Writing \(Y=Z/5\) is a scaling of this same source, with offset K/5.
Since \(5\mid N\), the condition \(5\mid Z\) is precisely \(5\mid u\).
The ordinary physical branch is kept separate from rational contexts.

The physical application requires the complete prescribed return rows,
positivity and the original residue. No conclusion here replaces those
rows by independent lifts. The algebraic exclusion sought above is enough
for that application; none of the rational controls is asserted to be an
ordinary physical return. Other common-coast exponents and other return
classes remain separate problems. The finite boundary reduction in
[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|L10115 provides the surrounding ordinary-return problem]],
not a proof of this remaining cycle exclusion.

## Current proof sketch

1. A hypothetical ordinary branch gives a closed positive word at offset
   K0 and a five-divisible actual-K source at every phase. The complete
   divisor is D=Q-P; its multiplicities are retained. One integer phase
   forces every rotation to be integer with the exact input valuations.
   This algebraic reduction is proved in [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]].
2. Pass to its primitive period m. The pure-A case is excluded because
   b-a>K, gcd(b,b-a)=1 and its fixed value is Cb/(b-a). A pure-B word
   is not positive-closing. Thus a remaining period has an A/B turn.
3. At radius j=m-1, every ordinary phase is its least complete context
   source, giving a closed all-zero-source itinerary. To see the size
   bound directly, S<=m Q beta^m and D>=1. Since
   m(3/(2b))^m<=3/(2b) and 9K<4b, one has
   KS<2PQ/3<=M_i=2PQ/3^(w_i). Ordinary context congruence therefore
   identifies Z_i with its least residue. Conversely a closed walk of
   actual zero edges, with every appended input followed by the same
   source, is an ordinary closed itinerary. This includes q=1 closure.
4. Retain both neighboring contexts and the qualified subset
   rho_K=5*rho_K0, equivalently rho_K0<M/5. The transition identity,
   source filter, adjacent denominator condition, and raw wrap coordinate
   DeltaZ/(2a) are proved by [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]].
5. Ordinary matching phases have a nonzero difference in M times the
   integers at offset K0, or 5M times the integers at offset K.
   [[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_index|L11909 gives a sufficient proper-square height payment]].
   [GAP 1] Force a proper matching-context pair with
   0<|Y_i-Y_j|<M(c), or prove another paid inequality using both actual
   adjacent integer coordinates and their least-source enclosures.
6. Alternatively, retain a complete path as one lattice region.
   [[theory/g0_cycles/shifted_gcd/L11919_complete_path_primitive_rays/_index|L11919 reduces every small-offset initial strip to at most one primitive ray]]
   and retains all intermediate height inequalities. Its primitive offset
   is conserved; the next future input is fixed by the same ordinary source.
   [GAP 2] Exclude indefinite qualified residence, or prove a sufficient
   bound on distinct-source zero paths. The
   [[theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape/_index|quantitative escape consumer]]
   has its range hypotheses supplied by
   [[theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_index|the repaired lifetime interface]];
   the actual-source lifetime bound remains unknown.
7. A paid pair in GAP 1 would contradict the preceding divisibility and exclude
   the hypothetical cycle. This last implication is proved; the witness
   supplier in GAP 1 is unknown. Its strength against the target is not
   certified as strictly weaker, and no keystone status is asserted.

## What the failures decide

[[theory/g0_cycles/shifted_gcd/L11907_geometric_matching_counterfamily/_index|L11907 disproves a height-only witness supplier]]
from count congruences, high minimum, high factor complexity, a small
reciprocal sum, and common-height phase packing. Its complete primitive
rational words have denominator divisible by seven. Every matching-context
pair has max(z_i,z_j)>2^45049 M(c), for both offsets simultaneously.
They do not satisfy the two ordinary integer-coordinate obligations.
A polynomial-rank argument over all graph edges, or a fine-zero projection,
would also lose the retained-source restriction.

One tested repair retains the actual difference of two large values.
[[theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_index|L11908 supplies complete rational controls with a paid difference at arbitrarily large relative height]].
For every H1>=2 it gives phases sharing the whole future V with
z>=H1 M>zprime>H1 M/2 and 0<z-zprime<M/4. Its exact compressed example
at H1=2^64 passes. This shows a capability absent from a height-only test;
it proves neither universal coverage nor a new arbitrary-switch exclusion.

The difference route needs a source-conditioned near-return selection
lemma. It must use one actual least source, both integer neighboring
coordinates, the unchanged K and the full future. The raw coordinates
sum to zero, so a strict rank cannot follow from their signed sum alone.
A nonlinear payment would have to supply its own inequality. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/failed_suppliers|failed suppliers and their exact repairs]]
record the obstructions that any such argument must avoid.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/fixed_source_scope|fixed-source scope analysis]]
preserves an important restriction on scaling arguments: a supplier implies
the stronger floor D/gcd(D,S)>K0 only when its hypotheses include the
appropriately scaled ordinary cycles. Least-source equality and both integer
reference coordinates need not survive that scaling. They remain legitimate
inputs to GAP 1. Minimum-cut counts and finite Fourier diagnostics also have
their narrower scopes stated there.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection|complete-reference analysis]]
tests a second repair of GAP 1. Its
[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|exact interchange law]]
retains the full D and both source coordinates: for a residual numerator
H prime to six, the remaining unit is C*H/gcd(D,C*H). One interchange
has H equal to plus or minus one; several can produce additional
cancellation. A bound on that unit together with payment for changing
references around the itinerary is still missing.
[[theory/g0_cycles/shifted_gcd/L11911_repeated_reference_cost/_index|Repeated completions can shrink real error while increasing integer cost]],
so real approximation alone is insufficient. The shortest compatible
reference at period radius is the actual primitive word and retains the
unresolved q=1 case.

[[theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_index|The native coast embedding]]
identifies the offset-one necessary instance as an explicit positive
Collatz cycle class. Its exclusion and the converse to the fixed-offset
target remain open; the embedding is not a solution of GAP 1.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/arithmetic_selection|fixed-offset arithmetic analysis]]
retains the exact 32-divisor split of C and a complete rational word
passing all five C-prime filters. It also proves the low-jump discrepancy
classification and identifies the missing noncoprime-count coverage.
These results do not supply the ordinary-source selector.

The [[theory/g0_cycles/shifted_gcd/L11916_minimum_reference_continuation_control/_index|global minimum-cost controls]]
show that minimizing over all compatible references need not preserve
the next full future, even with both ordinary least sources retained at
changed offsets. The actual-C restriction remains open.
[[theory/g0_cycles/shifted_gcd/L11917_localized_repetition_changes/_index|A full-divisor bound excludes nontrivial localized changes of w cubed]]
at the actual C, but leaves the unmodified q=1 source untouched.
GAP 1 therefore still requires a paid actual-phase difference or a
reference inequality that accounts for every change around the itinerary.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/source_lifetime|complete-source lifetime route]]
keeps a different exact reduction. A complete initial strip has one primitive
ray at most, and all eligible offsets are its odd scales. At the actual C
only its one prescribed scale is allowed. Continued-fraction denominators
are conserved under future extension and phase shift, so their growth cannot
pay for switching. The finite transient rays have exact next-input exit
certificates, but a radius-uniform residence bound is unknown.
[[theory/g0_cycles/shifted_gcd/L11918_source_residual_compatibility/_index|Nested and non-nested compatibility identities]]
preserve the same full closing gcd and supply no additional divisor by
themselves. A histogram on unreachable context edges does not refute an
invariant on the actual reachable subset. These failures do not exhaust
source-conditioned selection or rank constructions.

## Integrality and controls

All new claims are author-recorded, tier 0. Rational words are used only
to refute the specified suppliers or to test a stronger payment. The
ordinary contradiction is exactly the lower bound for a nonzero integer
multiple of the full context modulus; no density or 2-adic point supplies
it. No claim here proves ordinary cycle exclusion for 3x−1 or 5x+1.
Their native cycles satisfy the same algebraic identities and are retained
in the executable controls. The actual positive-three slopes and small
K enter the quantitative bounds, but a further arithmetic selection
argument is still missing.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|local exact evidence]]
replays every retained computational input. The symbolic existence proofs
and the small expanded control have explicitly different scopes.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers|escape-supplier argument]]
states the exact remaining estimate. Its denominator bound excludes the
three-jump profile class, and its ordering argument excludes narrow cycles.
The complete actual-K first-return witness prevents a common-offset
simplification of arbitrary high excursions. None excludes all switching.
