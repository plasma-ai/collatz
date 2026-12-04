---
name: theory/models_computation/L8430_paired_word_winding_obstruction/_proof
desc: "A move would place opposite bits a whole number of source periods apart."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:12:00Z
---

# theory/models_computation/L8430_paired_word_winding_obstruction/_proof

***

Write N=length(w), and suppose a cyclic phase of w^h could be
written QR0^(2j). Replacing w by that cyclic phase keeps its length N.
The common core length would be

    p=(h*N-2j)/2,
    p+j=h*N/2.

Number positions from zero. At the beginning i of a move token,
the grammar requires

    Q_i=1,
    R_(i+j)=0.

The second index lies inside that move because it has 2j+1 letters.
In the whole source word these positions differ by p+j. If h is
even, that difference is an integer multiple of N, so periodicity
forces the two bits to be equal. This contradicts the grammar.

If the primitive period N is odd, the total length of QR0^(2j) is
even, so any whole traversal count h would have to be even. The
preceding contradiction excludes every h and every phase.

No multiplier, offset, numerical value, integrality condition or
negative-core assumption entered this argument. Its scope is exactly
the consecutive layout Q followed by R and the final zero block.
It makes no assertion about independently overlapping phases of the
same actual source cycle.

## Literal controls and the missing unit input

At offset five the ordinary cycle 19,31,49,76,38 has primitive word
11100. At unit offset it corresponds to the rational cycle through
19/5. Its odd period excludes it from the grammar at every winding,
not merely in a finite search. This refutes a word-only universal
occurrence assertion for positive-offset or compatible rational cycles.
It does not refute an additional theorem using literal unit integrality.

Native shortcut 3x-1 cycles through 5 and 17 have primitive periods
3 and 11. Native shortcut 5x+1 cycles through 13 and 17 both have
period 7. They are also excluded from this grammar at every winding.
Their existence is consistent with the conditional surgery theorem.

The rational unit cycle through 5/7 has period four and is not covered
by the odd-period conclusion. A triple winding matches the grammar
with j=1, Q=11001, R=10011 and S=10101; however A=27<B=32, outside
the negative-core range required by L8429, and its rows are rational.
Terminal repeats have no two consecutive zeros, whereas every move
would require such zeros inside Q and R. These remain separate checks
on the hypotheses, not a claim that all controls are ruled out by the
same argument.

Universal source selection for L8429 remains open and cannot be
obtained simply by repeating a source cycle. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/cycle_averaging|overlapping-phase first test]]
gives a different layout outside this obstruction's hypotheses.
