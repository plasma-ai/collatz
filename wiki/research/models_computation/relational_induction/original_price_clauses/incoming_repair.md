---
name: research/models_computation/relational_induction/original_price_clauses/incoming_repair
desc: "Prepending, advancing and replacing the fixed incoming core have exact limited failures; unrestricted original-conditioned incoming clauses remain open."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/models_computation/relational_induction/original_price_clauses/incoming_repair

***

These tests concern the full native r=53,t=1 boundary, with its
unchanged original price n. They complement
[[theory/models_computation/relational_induction/L8270_fixed_core_price_region/_index|L8270's exact fixed-core price region]]
and the [paid terminal ladder](terminal_ladders.md). A finite inverse
window is not a complete co-orbit calculus.

## Prepending or advancing the selected core

Put H=(OOE)^16 G, with G the fixed length-74 word in L8270.
For every full original, its ancestor of 2k+1 is
M=(2^122*(2k+1)-C_H)/3^79. The final B^7 P suffix determines
k modulo 3^82 and gives 3|M. Every positive ancestor of a multiple
of 3 is a doubling, so prepending more native steps cannot lower M.
This excludes that precise repair, not other ancestors of 2k+1.

For the full r=53 terminal exponent class, advancing M by its first
191 shadow-selected native letters reaches 3*2^(e-4)-1. Every
one of these prefixes remains larger than the original n; the retained
checks compare each exact coefficient and constant at the full exponent
threshold. The following odd run increases to the same terminal
3^(e-3)-1 as the source. It supplies a merger with an overpriced
head, not a paid substitution.

## An exhaustive inverse window on an actual hard original

Let n be the least positive multiple of 9 native on

    OOE V^53 B^7 P OOEO (OEO)^20.

This exact input is reproducible from the affine parity residue and
CRT; its top-bit exponent is 1067. It remains above n throughout
the common prefix with its genuine h=n-2^1067, and that prefix has
677 odd letters. Its actual h reaches 2 in 6599 steps and then 1
in one more step. No generic or freely chosen head replaces h.

Enumerate all positive ancestors of 2k+1 inside the peak window
z<=1024*(2k+1), using inverse E: z -> 2z and, when z=2 modulo 3,
inverse O: z -> (2z-1)/3. At a multiple of 3 already above n,
all further ancestors are larger doublings, so that branch can be
discarded. Deduplication by integer value is sound because the remaining
ancestor possibilities depend only on that value. Thus emptying the
finite queue proves exhaustion within the specified window.

The search generates 158516 integers and expands 135939 nonterminal
ones, exhausting the window without a head below n. Its minimum is
exactly M from the existing H, with M/n approximately 1.04915322927.
This is a finite-window counterexample with a complete genuine-head
certificate present. It says nothing about larger peaks, different
target phases or all r=53 originals.

## Target-phase synthesis tests

For the symbolic family let e53 and AN,BN,DN be defined in
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272's full terminal constructor]].
Define a finite surrogate X as the least positive solution of

    X=2^e53 modulo 3^678, X=0 modulo 2^1000,
    price=(AN*X+BN)/DN.

The surrogate preserves the available ternary digits and the required
binary divisibility; it is not asserted to be a pure power of 2. Search
the five targets below with peak windows of 64 times each target.

| Target | Expanded nonterminal vertices |
| --- | --- |
| X-6 | 290908 |
| (X-6)/2 | 142059 |
| (3X-16)/4 | 217936 |
| (3X-16)/8 | 106500 |
| (3X-16)/16 | 52404 |

All five windows exhaust. Each minimum is the original surrogate price,
so no cheaper candidate is found. These are exact synthesis tests on
the stated finite surrogate, not uniform failures on the actual
exponential family. Any discovered word would still need full-class
integrality and original-price checks before becoming a clause.

The [evidence specification](evidence/_index.md) reruns all these windows
and the original-head certificate from formulas, without cached search
output. Limits are explicit and exhaustion is required; a cap hit would
fail the check. No absence outside the finite window is inferred.

## Remaining route

The fixed core's price failure has thus been tested against prepending,
advancement, another incoming word, another target phase and a different
copied relation. Only their stated scopes have been ruled out. The
[center-copy construction](center_copies.md) has native unbounded exits
but still requires an unbounded merger; unrestricted incoming synthesis
and genuine-head certificate transfer remain open alternatives. None
of these finite failures resolves the full conjecture or its global trace.
