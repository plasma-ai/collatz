---
name: research/g0_cycles/nonaffine_words/quotient_images/terminal_anchors
desc: "Trivial block closure, exact boundary-window costs, source-only ratio failures and an instance-specific adaptive repair."
tags: []
sources: []
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# research/g0_cycles/nonaffine_words/quotient_images/terminal_anchors

***

[[theory/g0_cycles/L2802_terminal_circuit_inference/_index|L2802 refutes the changed-forcing terminal/circuit inference]].
For a nontrivial positive ordinary cycle, odd shortcut steps increase and
even steps decrease, so the accelerated-word block count is exactly
m=#{i:e_i>=2}, with boundary set B={i:e_(i-1)>=2}. No block-count
base theorem is needed for the constructions or counterexamples here.
The complete ordinary supplier remains open.

## Weak closure always supplies the forbidden fixed point


Suppose a proposed preliminary step asks only that some cyclic subsequence of block-boundary
phases close under actual 3Y+1, leaving nonconstancy to the nontriviality step.
This is always possible without the fixed-point equation D|C_w.

For any positive integer source coordinates Q_i, take p=1, R=1 and a
power of two q>2 max_i Q_i. Then the centered residue is r_i^0=Q_i.
The allowed lift z=-1 gives

    r_i=Q_i-q,  V_i=(Q_i-r_i)/q=1,  Y_i=1.

It closes literally since 3*1+1=4*1. At any chosen block index the
inverse is (q+r_i)/P_i=Q_i/P_i=X_i. The whole denominator is one.
A singleton is a valid cyclic subsequence. A positive periodic source
has at least one block boundary. This proves the weak closure statement.

This construction is rejected by the required nontriviality filter.
Consequently the weak closure step by itself supplies no progress on L526, and the
implication "positive literal closed output implies accepted descent"
is false, with Y=1 as its exact counterexample. the nontriviality step contains the
essential missing mathematics, including simultaneous choice of the
parameters; the witnesses for two separately existential properties cannot
be silently identified.

The script checks the row and inverse on the ordinary fixed source and on
the signed, multiplier-five and forcing-295 integral controls. On negative
unit sources the output changes sign and is rejected. On 3x-1 it is again
the excluded fixed 1. On 5x+1 or 3x+295 the value 1 is not a fixed point.
Thus no control cycle is excluded. Integrality is actually used, but it
only certifies the forbidden output.

## Block-boundary-only repair — tested and worse on the retained instance

For the forcing-295 source

    w=(1,1,2,2,1,3),
    X=(977,1613,2567,1999,1573,2507),
    Q=(1954,1613,2567,1999,1573,2507),

the block-boundary indices are B=(0,3,4). Restricting every selected source
index to B and applying the exact all-scale matcher yields:

| Target word | Minimum error | Least radius | Original source indices | Optimal scale |
| --- | --- | ---: | --- | --- |
| (1,1,3) | 23699/67 | 354 | (3,4,0) | 87/67 |
| (1,2,2) | 17297/67 | 258 | (4,0,3) | 66/67 |

The selected binary centers are (2242,1829,2891) and
(1357,2183,1711), respectively. These are exact global errors over
all positive scales, all cyclic embeddings in B and all binary target
lifts, using L2799's normalization and interval pruning. They yield
the least radii by floor(error+1/2). With every source phase allowed,
both targets already have least radius eleven. The other nonconstant
lower-rank target has primitive period six and cannot embed in three
distinct boundary indices. Thus the least block-only nonconstant radius
on this complete forcing-295 target census is 258.

There is also a direct cardinality failure: 5x+1 through 13 has just one
block, so no nonconstant target embeds into its boundary set, despite
the retained valid descent to the two-cycle (1,3). This does not refute
the ordinary many-block conjecture, but prevents a control-uniform
claim that boundaries alone always suffice.

Post-mortem: restricting the image vertices discards useful phases and
increases the arithmetic approximation burden. Use boundaries only to
choose scales, while keeping all original indices eligible. That repair
has the following first test.

## Source-only ratio anchors and adaptive repair — exact failures and conditional success

A source-only ratio rule is

    alpha=(X_a/X_b)/2^t,  a,b in B,  t>=0.

For integral sources this has positive odd numerator in lowest terms.
When its denominator is one, represent alpha as (3 alpha)/3. No target
word or target value enters this rule. Keep all original phases, build
the actual quotient-image graph, and use the full acceptance filters.

On forcing 295 the first test enumerates 119 distinct scales for
0<=t<=16. At radii 11,16 and 32 it finds no nonconstant descent.
For the entire t>=0 family at R<=32 this is an exact failure, not a
truncated binary-tail inference. Every eligible target has minimum at
least 1121, whereas for t>=3 every positive candidate V, hence its odd
part, is strictly below

    (1999/977)*2567/8 + 65/2 = 5385453/7816 < 1121.

The remaining t=0,1,2 were exhausted by the graph test. Positive dyadic
enlargements of the anchor ratios are outside this declared family; no
failure for those untested parameters is asserted.

Repair: double the residue radius while preserving the same source-only
anchors and all source phases. R=64 still finds none in the declared
119 scales; R=128 succeeds. One exact certificate is

    p=1573, q=1954, alpha=X_4/(2 X_0),
    selected source indices=(1,2,3),
    target=(1357,2183,1711), word=(1,2,2),
    residues=(-114329,-227691,-198867).

Its literal rows, inverse rows, conductor pair (1,1), and strict original
rank decrease (6,2567) to (3,2183) all pass. A second certificate at
alpha=1, represented by p=q=3, reduces (6,2567) to (6,2471), using the
known period-six target. The minimum successful radius of this anchor
family is not computed or claimed.

The same anchor rule at radius zero retains nonconstant descents on both
5x+1 sources through 13 and 17 and the 3x-1 source through 17. The
least nonconstant controls correctly cannot produce a smaller nonconstant
target. The full-conductor rational example is retained separately; the
ratio rule itself has no claimed rational coverage.

The adaptive mechanism is therefore not refuted on its claimed ordinary
domain. But it does not make uniform existence easier: the family includes
alpha=1, and with unrestricted R it can represent any already existing
integer target of period at most K at chosen distinct indices. Indeed,
with p=q=3 take r_i=3(Q_i-Y_i), so V_i=Y_i. For a fixed finite target
some finite R includes every row. Conversely every accepted image is an
actual target. Hence adaptive termination at an accepted image is again
equivalent to existence of a lower-rank nonconstant target. The exact
remaining input is a unit-forcing ordinary theorem that supplies such a
target or contradicts the source, not an estimate of how long to search.

Post-mortem: ratio anchors are a concrete cheaper candidate list that
passes the small native controls and misses the sharp forcing-295 cell.
Larger radii repair this instance, but broadening radii alone reverts to
the already known representation theorem. No uniform improvement has
been proved. This is a tested conditional constructor, with no strictly weaker keystone established.
