---
name: research/models_computation/automatic_order_compatibility/pattern_budgets/failures
title: "Exact failures and tested repairs"
desc: "Suffix losses, finite catalogues, additive height drift and changing code cursors identify distinct missing inputs without excluding general comparisons."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Exact failures and tested repairs

***

The relevant target is the all-edge construction in
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|the current proof sketch]].
The failures below concern specific proposed extensions. None is a
counterexample to the Collatz conjecture.

## Valuation transfer does not bound cancellation renewal

For distinct two-adic centres $\rho_u,\rho_v$, write
$\delta=v_2(\rho_u-\rho_v)$ and $\ell=v_2(y-\rho_v)$.
Then $v_2(y-\rho_u)=\min(\delta,\ell)$ when $\ell\ne\delta$.
When they are equal, cancellation can raise the new valuation without
that upper bound. This follows directly by adding the two differences.

In the subsystem coordinates $A=64k+15$, one has
$17A+65=64(17k+5)$. A move with at least one halving after $g$
has $s=v_2(81k+20)\ge1$, so $k$ is even and $17k+5$ is odd.
At its next odd top $A'$,

\[
17A'+65=\frac{81(17k+5)+65(2^s-1)}{2^s}.
\]

Both terms in the numerator are odd. The actual switch is therefore
in the cancellation case, precisely where a new large budget can be
created. This disproves the proposed noncancellation upper bound on
actual renewal; it does not exclude richer source-and-carry guards.
[[theory/models_computation/L7734_unbounded_phase_renewal/_index|Arbitrary later phase lengths]]
remain compatible with a numerical decrease at the reset.

## Basin boundaries and finite catalogues

The exact source $33884033962703$ for $H^2$ loses its first edge under
the naive depth-one whole-phase parser. Its target is $42884480484047$
and its raw exit is $34814918785537$.
[[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|Initial suffix closure]]
repairs the same edge with clocks $8\to7$. Alternating $(HJ)^j$
families still defeat fixed compressed depth.
[[theory/models_computation/L7736_periodic_predecessor_closure/_index|The $HJ$ predecessor closure]]
pays that whole family, including incoming halvings. It misses retained
$(HJJ)^3$ and $(HJJ)^8$ witnesses, with respectively two and twenty-seven
unpaid $g$ edges; an additional $HJJ$ closure pays them all.

Every fixed finite period catalogue with finitely many closure layers
has a noncommensurate $HJ^m$ family outside it. This argument does not
apply to the
[[theory/models_computation/L7737_adaptive_period_selector/_index|finite source selector for unbounded $m$]],
whose prefix-dominance proof repairs that restriction. The resulting
$B_4$-based union nevertheless misses the literal codes $HHHJHJHJ$
and $JHHJHJHJ$. The nested closure $E_J(E_H(B))$ repairs these two
sources, for either the adaptive or the progression basin $B$.

## Nonperiodic repairs and their limits

The arithmetic-progression basin contains arbitrarily many different
run lengths, but misses the explicit lists $(1,2,4)^5$ and
$(1,2,3,5,8,13,21,34)$. These are not evidence against all varying-run
certificates. Closing the progression basin under the single word
$JH J^2H J^4H$ pays the retained repetitions for counts $3,5,12$,
including every macro edge and six incoming halvings. The Fibonacci
list is paid at successive rung boundaries by
[[theory/models_computation/L7738_rapid_run_height_budget/_index|the rapid-change height rank]],
with values

\[
2333,2309,2286,2239,2169,2052,1864,1560.
\]

The same height formula does not pay every additive increment. Exact
positive sources with $m=67\to68$ give equality $1835\to1835$;
$m=80\to81$ gives an increase $2173\to2178$. A quadratic penalty
also fails to stay nonnegative on all enabled $J^m$ sources, whose
binary length can be only linear in $m$. The progression-series
argument is the tested repair for additive drift; it is not an
extension of that failed height inequality.

Positive sources for sixteen and thirty-two blocks of the Thue-Morse
$HJ/JH$ code remain outside the progression basin, the $(1,2,4)$
periodic extension, and the tested nested repair.
[[theory/models_computation/L7742_thue_morse_divisibility_bound/_index|A product approximant]]
gives a finite clock for each fixed code cursor. The missing input is
payment for resetting that cursor, or a total parser for a larger
factor language. The infinite union over all fixed shifts need not be
closed under limits of changing shifts; excluding every fixed shift
alone leaves that possibility open.

## Status of the hardest link

The tested repairs establish actual finite arithmetic rank patches.
Their union has not been shown to cover every subsystem orbit, and no
well-founded cost of switching between all these descriptions is known.
This is an open construction problem, not a proved universal barrier.
Beyond it, every native edge outside this restricted subsystem still
requires payment. Neither a formal path nor a family of positive CRT
prefixes certifies one infinite ordinary-integer path.
