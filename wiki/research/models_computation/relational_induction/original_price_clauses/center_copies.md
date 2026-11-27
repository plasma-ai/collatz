---
name: research/models_computation/relational_induction/original_price_clauses/center_copies
desc: "Unbounded native center copies retain the original price; their complete first exit bank leaves an unbounded terminal co-orbit problem."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:29:51Z
---

# research/models_computation/relational_induction/original_price_clauses/center_copies

***

The target is a finite native co-orbit certificate from each positive
original n>1 to some actual 0<m<n. This semantic statement is
equivalent to Collatz convergence: convergence permits m=1, and
the converse follows by strong induction. No clock bound or chosen
grammar is part of that equivalence. The actual top-bit head
h=n-2^floor(log2 n) and its complete certificate remain available
under the outer induction.

The affine center identity V(x)+17=(3^7/2^11)(x+17) offers a
different copy from the 2x+1 companion. The latter cannot be carried
through one V by a fixed word of the same multiplier: it would require
a length-11, seven-odd word of carry 4587, absent from all 330 words
of that shape. In contrast,
[[theory/models_computation/relational_induction/L8271_guarded_center_copy/_index|L8271's guarded center commutation]]
copies arbitrarily many native V blocks using positive heads

    m_j=(9n+141)/2^(j+3)-17<n, 1<=j<=11r.

The positive-head condition must remain on general W guards. On
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|the full r=53 terminal family]],
all 583 such heads are positive. This solves the unbounded copying
step at the original price, but not their merger with the source.

## Complete first exits and the new open link

[[theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/_index|L8273]]
computes every one of these 583 copies and their canonical unbounded
exit macros. Two copies, j=4,14, give the pair

    X=3^(3q)-1, H=3^(2q)-7,
    q=e/3-1, q=q53 modulo 2*3^676, v3(q+1)=41.

The other 581 copies give 38 distinct pairs

    X=3^(e-3)-1, H=3^((e+c)/2)+delta,
    -925<=c<=33, delta in {1,2},

with the exact list and guards in that theorem. The cheaper j=14
copy reaches the cubic-square terminal at complete helper witness
clock e+1048; the source witness clock is e+1065. These are
displayed path lengths, not first meeting times.

Every terminal co-orbit assertion is C-implied: both entries are actual
positive integers. No claim is made that it is strictly weaker than C.
The finite rational constants enter disjoint cycles, excluding a fixed
word pair before the canonical exits. After those exits, the elementary
growth bound proves any merger needs a local clock at least e/3.
Thus a missing small suffix cannot complete this entire bank. A finite
list of fixed post-macro words also fails, since e is unbounded.
For the j=1 terminal 3^((e+23)/2)+1 the stronger exclusion is
max(i,j)>(e-31)/2.

The full r=53 original family is paid by
[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_index|L8274's incoming half-ladder prefix]],
which uses another head and avoids the isolated terminal-pair gap.
The lower bounds do not rule out long parameter-dependent mergers or
an earlier meeting by another clause. They concern local clocks after
the displayed macros and do not refute B2. The copy construction has
therefore moved its hard step to an unbounded co-orbit problem, rather
than established a global trace.

## Controls and repair choices

The 3x-1 control in L8271 has a positive paid copied head with an
actual finite certificate, while the source enters a disjoint cycle.
Copy commutation and a decreasing original head alone cannot justify
merger. The 3x+1 carry and the full source history must enter the
missing argument. The true top-bit pairs (5,1) and (17,1) also retain
disjoint cycles in both the 3x-1 and 5x+1 maps. No abstract finite
binary numeral argument closes those branches.

One surviving attempt is a further unbounded native rule for a terminal
pair above, preserving its full exponent congruence and original n.
Another is a direct transfer of the genuine head's complete finite
certificate, avoiding this terminal bank. The exact constant and price
data are now available to test either rule. The independent paid ladder
progressions remain usable; they do not supply universal coverage.
The [incoming analysis](incoming_repair.md) records the tested changes
of core and target phase, with their exact finite limitations.

The two outstanding obligations remain complete original-conditioned
guard coverage and a sound global decreasing trace. B2 is an optional
sufficient strengthening, with no known converse from C. The ordinary
GE_bin, E3 and E11 exclusions remain open. No other recognized external
open-problem implication is known here. All recorded local results are
author scope; there is no target proof or refutation.
