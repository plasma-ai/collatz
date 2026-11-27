---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components
title: "Complete components and the external-excursion gap"
desc: "Exact finite component exclusion, failed global state-bound templates and the full-domain continuation."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:33:19Z
---

# Complete components and the external-excursion gap

***

The open task is to control every complete ordinary return to a selected
crossing root, including all excursions outside a finite graph. Local
shadow bounds and finite recurrent-component exclusions supply useful
links but do not provide that uniform return theorem.

## Complete finite components

In cell (3,5), canonical S(l,a) represents (u,8^l*u-a), with both values
ordinary positive. The exact row maps and full input cylinders are those
of [[theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound/_index|the local signed-shadow theorem]].
For each nonzero carry C=21a-5(8^l-1), its first rejecting signed shadows
give a finite exhaustive list of possible exponent pairs. This is local
finiteness, not global finite-state coverage.

[[theory/g0_cycles/shifted_gcd/L2775_finite_return_components/_index|The finite-component theorem]]
excludes periodic ordinary itineraries confined to the retained graphs
with 834 and five states. Exact potentials satisfy

    V_target>=lambda*V_source+1, V_source>0,
    B_target>=lambda*B_source+mu.

The first makes internal closed walks contract. The second bounds their
periodic coordinates. The resulting finite ordinary graphs, with 12320
and twelve vertices, are acyclic. All local rows, external exits,
potentials and 830 rejecting shadows are retained in
`evidence/assets/component_certificate.json`; the 160000-state discovery
graph is unnecessary for the proof.

The 834-state component contains S(5,11176), with B=1 and only the
continuing row (e_P,e_Q)=(1,1), requiring even ordinary u>=2. It contains
a full 118-row formal return of slope 3^118/2^280 and a rational fixed
coordinate between zero and one. Its full input cylinder is retained in
`evidence/assets/root_loop.json` and recomputed from adjacent rows.
Neither the rational return nor the component proves a global exclusion
of that root. In particular a path may exit the graph and later return.

## Carry identities and the zero-shadow limitation

Put J=C/8^l. For a row with raw next level L=l+k_P-k_Q>0 and positive
canonical target level, direct substitution gives

    J_next=lambda_low*J+(5/2)(1-8^(-L)).

The sibling reduction (l,a)->(l-2,(a-15)/64) preserves J: it divides C
and 8^l by the same factor. A positive-J closed walk without an
orientation switch therefore contracts. This is another scoped
contraction argument; it supplies no margin uniform over an infinite
graph and leaves low-level switches open.

Divisibility 5|a is invariant in both directions under these row
operations and sibling normalization. The three roots 8048,10472,11176
are not divisible by five. An ordinary shifted shadow starting at -a
and reaching zero would force 5|a, since each numerator row reduces to
an invertible multiplication modulo five. Therefore that zero-shadow
construction cannot occur in this reachable residue class. Nonzero
shadows and other complete-return constructions remain possible.

## Two exact failures of global state bounds

A possible repair is a global formula B(l,a) satisfying
B_target>=lambda*B_source+mu on every edge. Any contracting closed
itinerary then has coordinate at most B at each state, by composing the
inequalities around the cycle. Thus such a formula, combined with an
ordinary domain floor, would be a sufficient consumer.

For a positive ordinary periodic canonical itinerary, applying one
physical step to both coordinates removes the sibling-predecessor
ambiguity. Indeed sibling replacement preserves that next image, and
simultaneous advance commutes with taking it. The unordered pair of
physical images therefore repeats; each physical path closes after the
same number of rows or twice that number if the roles exchange. Its
multiplier is the product of 3n/(3n+5), strictly below one. The local
affine image map has nonzero slope, so the canonical return multiplier
(or its square in the exchanged case) agrees with the physical return
multiplier. This justifies contraction for the ordinary periodic
consumer. It does not assert contraction of every formal closed walk.

The first tested formula is affine in r=a/8^l and x=8^(-l), with separate
coefficients by level zero, level one, or level at least two, and by the
sign of C. At levels zero and one x is constant and is absorbed into the
constant coefficient. At canonical level zero only the negative carry
piece occurs. The resulting template has twelve coefficients.
Eight exact edge inequalities have nonnegative rational weights summing
to one; their coefficients cancel and their right sides sum to

    -207919549599163514658584245853/
      3315193943421700128151154037498 <0.

Since each edge gives lambda*B_source-B_target<=-mu, the weighted sum
would say zero is at most this negative number. No formula in that
class satisfies all edge inequalities, even without prescribing a root
bound. `evidence/assets/template_bound.json` retains the eight rows and
weights; `util/complete_component_checks.py` re-derives their exact maps.

The tested repair additionally separates the parity of a and adds the
features

    max(0,r-(5/14)(1-x)),
    max(0,(5/21)(1-x)-r)

independently on each piece. This gives 44 coefficients. Thirteen
retained exact rows and weights in `template_parity_hinge.json` yield
the contradictory right side

    -60368719592053726338512661475675/
      966709621960173671556686324424582 <0.

Both are exact dual certificates; no optimizer status is used as proof.
They refute these two formula classes only. They do not rule out bounds
depending on the input cylinder, nonlinear features outside those
classes, or inequalities on complete returns alone.

## Why the full domains remain essential

Inverse affine contraction alone does not force an admissible periodic
orbit. Abstract maps A(u)=(3u+1)/2 on u=1 modulo four and
B(u)=(3u+1)/8 on u=5 modulo sixteen have positive intercepts and slopes
on opposite sides of one. Every allowed input is odd and every output
even. There is no two-edge admissible walk. This countermodel rejects
discarding domains, not the stronger structure of the actual cell graph.

The actual compiled rows instead have low map (3u+c)/2^beta, beta>=1,
with full domain u=-c/3 modulo 2^beta. Their inverse maps every 2-adic
integer into that domain. That extra structure survives this countermodel,
but it still supplies no ordinary periodic closing value.

## Remaining complete-return construction

The focused open link is a bound or rank for every ordinary complete
return to S(5,8048), S(5,10472), or S(5,11176), after certified
absorptions and allowing new intermediate crossing signatures.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded-return sketch]]
retains the other new crossing heads and their full domains. The
component theorem closes an internal portion of that link; all external
excursions remain to be controlled. The other sixteen fifth-level roots,
higher cells and crossing-free ordinary heights are additional gaps.

The tested continuation is to use complete return blocks together with
their exact ordinary domains. A small all-length instance works in
[[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_index|the paired-block interval theorem]]:
a common interval for complete contracting maps lies below their
ordinary valuation floors, despite large raw cancellation. Generalizing
it requires a symbolic cover of the remaining return language or a bound
on complete excursions. A longer finite prefix list alone supplies neither.

The sign-changed and multiplier-five controls are preserved because the
specific positive forcing, multipliers and ordinary floors are used here.
The q13/q47 controls and the nonclosed q5 path
169->32->48->72->108->162->243 remain distinct from ordinary closure.
All assertions here have author standing; the shifted-gcd target and its
further all-cycle bridge remain open.
