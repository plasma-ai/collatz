---
name: theory/models_computation/L7741_progression_parser_basin/_proof
title: "A terminating progression parser and its rank patch: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A terminating progression parser and its rank patch: proof

***

This proves [[theory/models_computation/L7741_progression_parser_basin/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

Write $H=g^3h,J=g^4h$. Define $L$ at the phase level as words with
an arbitrary initial $J$ segment, followed, if present, by an $H$;
the complete positive $J$ gaps between subsequent $H$ markers form
one arithmetic progression. Its common difference can have either sign
or be zero. A finite word may end before a predicted nonpositive gap.
Also allow the first and last phases to be partial. Equivalently retain
all finite factors of these phase words. The free initial segment is
essential: a residual gap after a cut is not a complete progression term.
Taking a factor retains a residual initial segment and the same progression
or a tail of it. Thus $L$ is prefix and factor closed.

## Exact parser

At the first $h$, keep at most two interpretations, an $H$ suffix or a
$J$ suffix. Subsequent complete phases must have exactly three or four
$g$ letters, so they are uniquely $H$ or $J$. For each interpretation
store whether an $H$ has been seen, the current $J$ count, the last
complete gap, and the common difference after two gaps have fixed it.
An $H$ after the first one requires a positive gap; later complete gaps
must equal the preceding gap plus the difference. A partial final phase
survives precisely when some $H/J$ completion is compatible with the
stored state. These rules also reject an initial run longer than four
$g$ letters. This is a finite program with unbounded integer counters.

Follow the actual source path while its growing word is accepted. If
this continued forever, one of the at most two initial interpretations
would survive forever. It would have finitely many $H$ markers, giving
an eventual $J^\infty$ tail, or infinitely many $H$ markers. The first
case is impossible by the finite positive-offset valuation budget for $J$.
In the second case, two complete gaps determine a fixed difference.
A negative difference eventually demands a nonpositive gap; zero gives
an expanding positive-offset periodic word; positive difference gives
the forbidden ladder of
[[theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_index|L7740]].
Hence the actual parser always stops. This does not assume termination
of the underlying subsystem beyond the accepted language.

## Basin and payment

Include $B$ itself. Strip initial halvings, find the last accepted prefix,
and admit the source if that endpoint lies in $B$. Add the stripped
halvings and prefix length to the exact clock of $B$.
For an admitted source, a suffix of its accepted prefix remains in $L$.
The successor's maximal prefix therefore reaches at least the previous
endpoint; if it goes farther, forward closure of $B$ applies. Stripping
extra halvings is covered by the same argument. This proves forward
closure, halving-ancestor closure and exactness of the clocks.
The patch theorem of
[[theory/models_computation/L7736_periodic_predecessor_closure/_index|L7736]]
preserves the old paid edges. Constant positive gaps include every
cyclic $HJ^m$ prefix, so this basin contains the adaptive periodic basin.

For $B=B_4$, exact positive sources with codes $HHHJHJHJ$ and
$JHHJHJHJ$ still lie outside the basin. So do the retained irregular
gap list $(1,2,4)^5$ and Fibonacci gap list $(1,2,3,5,8,13,21,34)$.
Their tested periodic, nested and rapid-growth repairs are described in
[[research/models_computation/automatic_order_compatibility/pattern_budgets/failures|the remaining failures]].
Neither these examples nor this parser exhaust all possible repairs.
