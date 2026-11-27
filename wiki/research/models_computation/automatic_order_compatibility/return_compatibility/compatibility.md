---
name: research/models_computation/automatic_order_compatibility/return_compatibility/compatibility
title: "Composition obligations beyond pair separation"
desc: "Ending flags, higher cycles, exact weighted residuals and a failed zero-prefix pump delimit the unfinished comparison."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Composition obligations beyond pair separation

***

A diagonal state reached by a common low prefix controls all comparisons
of positive tops. L7721 proves that transfer and supplies a replayed
eighteen-state lower bound. The omitted end cases matter: \((1,3)\) has
common low prefix `1` followed by an empty first track. Retaining only two
positive tops cannot define every canonical input pair.

Every merged-state return graph must be acyclic. The concrete
[[theory/models_computation/L7722_return_cycle_compatibility/_index|three-way conflict]]
shows why more opposed-pair constraints alone do not enforce that condition.
Its middle literal block is

\[
512y=729x+1087,\qquad x\equiv297\pmod{512}.
\]

At \(x=297\) its nine actual steps end at 425. The source congruence
keeps every native parity, rather than allowing an abstract affine edge
to repeat without its precision budget. This all-positive comparison
constraint must not be imposed as a necessary raw inequality on a
unit-only rank: 297 enters the unit domain at 446. The latter construction
uses the remaining path 446->+425 and its exact exit-clock lift.
Higher-cycle clauses can be
added to synthesis, but no finite complete cycle family, cross-level
transitivity proof or comb certificate is supplied.

## A failed zero-prefix pumping attempt

Suppose actual halted paths give \(x\to^+y\) and
\(2^py\to^+2^px\), with \(x\ne y\) and \(p\ge1\).
The latter path begins with \(p\) legal halvings. If it ends within
those halvings, at step \(j\), then \(x=y/2^j\); hence \(y\) reaches
\(x\) by halving. Otherwise it passes through \(y\), then reaches
\(2^px\), from which \(p\) further halvings reach \(x\).
In either case \(x\) and \(y\) lie on an actual positive nonterminal
cycle. Therefore opposed returns obtained merely by adding low zero
prefixes would already require such a cycle. Periodicity of a diagonal
zero transition alone cannot provide an unconditional conflict proof.
This does not rule out irregular word-dependent returns or mixed loops.

## Weighted transfer with the correct radix and direction

For an LSB-first weighted word evaluator in base \(b\), projectively equal
forward vectors after low words give the same comparisons on every common
positive top. Additive shifts in min/max-plus, or positive factors in
ordinary nonnegative evaluation, cancel in comparisons within one residual.
For a finite tuple the shift or positive factor may differ by coordinate.

For an MSB-first evaluator the corresponding object is the terminal row
\(r_w=oM_{d_0}\cdots M_{d_{m-1}}\), where the low word is written
LSB first. The identity \(F(W+b^mA)=r_wv(A)\) proves transfer.
Reference, fallback and absent paths remain part of the row.
[[theory/models_computation/L7726_sparse_residual_collision/_index|Two exact ternary row collisions]]
refute the displayed fixed candidates using one actual integer path each.
Binary low-word constraints do not directly apply to ternary matrices.

Reversing a single weighted word series by transposing matrices is valid;
arbitrary synchronous right-padded two-tape relations have no such general
separate-word reversal closure. Reversing a convolution reverses its padding.
For example, prefix is right-padded regular, whereas its separately reversed
suffix relation intersects \((1,0)^*(\mathrm{pad},1)^*\) in
\((1,0)^a(\mathrm{pad},1)^c\) with \(c\ge a\), a nonregular language.
Consequently neither an unchanged deterministic state count nor arbitrary
two-tape regularity follows from reversing the input convention.

The next comparison construction must carry finite and infinite merged-return
compatibility together with end flags. These are obligations, not a claim
that a finite satisfying comparison exists.
