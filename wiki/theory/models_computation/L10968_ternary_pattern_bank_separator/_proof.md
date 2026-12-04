---
name: theory/models_computation/L10968_ternary_pattern_bank_separator/_proof
title: "The exact ternary separator and its limits"
desc: "Integer separation of the named bank and a scoped bounded-edit steering counterexample."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# The exact ternary separator and its limits

***

Let F_j be the 1561 features defined on the claim card and let a row
r have source n_r, target m_r and positive margin b_r. Put
A_(r,j)=F_j(n_r)-F_j(m_r). Payment by coefficients c_j>=0 requires
sum_j A_(r,j)c_j>=b_r for every row.

The retained integer dual selects zero-based row indices

    337,342,345,347,350,353,359,361,376,424,457,

with weight one on each. Exact replay gives sum_r b_r=14 and
sum_r A_(r,j)<=0 for every column j. The maximum column price is zero;
1510 columns have zero price. Multiplying the payment inequalities by
these weights and summing would give a nonpositive left side at least 14,
a contradiction. The evidence checks every intermediate odd unit on all
1294 paths, every feature definition and every one of these column prices.
The numerical search that found the dual is not a premise.

## A separate steering boundary

For odd L, n_L=(3^L-1)/2 is an ordinary positive odd unit, and its canonical
ternary word consists of L ones. To reach -1 modulo 3^t with 1<=t<=L,
the lowest t digits must all become two. A fixed-width block replacement
of width at most b changes at most b of these positions. Consequently at
least ceil(t/b) replacements are needed, even if every replacement is
allowed and the monoid is trivial. Allowing overlapping edits does not
improve this lower bound, since the union of changed positions has size
at most the sum of their widths.

This refutes a uniform bounded-number-of-bounded-width-edits rule for
arbitrary ternary target residues. It does not refute every preparatory
inverse strategy: this particular family can itself have favorable inverse
residues. Nor does it exclude a different reader or prove a ternary payer.
A large forward binary valuation does not supply the required lower bound
on a near-maximal descendant; payment only bounds that descendant from
above. No reverse inequality is used.

## Controls and scope

Complete shortcut cycles of 3x-1 are (5,7,10) and
(17,25,37,55,82,41,61,91,136,68,34). Complete shortcut cycles of 5x+1 are
(13,33,83,208,104,52,26) and (17,43,108,54,27,68,34). Their positive
odd-step margins are 2,7,3,3 while scalar differences telescope to zero.
All even vertices and the 5-map vertices divisible by three are retained.
Every full well-founded rank must therefore fail on a native cycle edge;
a partial binary block gate is not that control test.

The bank reads one source word only. No independent CRT realization,
ternary arithmetic-product closure or infinite-word orbit premise is used.
All broader representation and ordinary-survivor questions remain open.
