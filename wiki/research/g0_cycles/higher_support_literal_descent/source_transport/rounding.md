---
name: research/g0_cycles/higher_support_literal_descent/source_transport/rounding
desc: "Source-lattice spacing corrects a false rounding test and leaves the ordinary approximation input open."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/rounding

***

The elementary separation lemma is true: if z has reduced denominator at
most q, L is an **integer**, and `|z-L|<1/q`, then z=L. But an integer
combination of rational source phases is not generally an integer.

For a normalized unit source of conductor Q_w, its actual phase numerators
generate the whole integer lattice: a common divisor divides Q_w by an
incident unit row, and is coprime to Q_w because the phases are reduced.
Thus integer combinations of all phases give `(1/Q_w) Z`, not Z. If z has
denominator q, the generally valid separation threshold is
`1/(q*Q_w)`, and a strict inequality forces equality with that lattice.
An explicit proposed-test false positive on the coprime seven-source is

    w=(1,1,1,1,1,6,2), Q_w=6005,
    four cuts (0,1,2,3), opposite kept-arc choice,
    target root z=707/1805,
    nearest source-lattice point L=2352/6005,
    |z-L|=7/433561 < 1/1805,
    |z-L| > 1/(1805*6005).

Both target arcs are actual source arcs, and the test verifies the full
four-boundary formula with target determinant 1805. The displayed strict
inequality with the wrong threshold does not make the target integral.

The repaired first test enumerated every pair of proper disjoint kept
shortcut arcs of the two specified coprime sources, requiring positive target
determinant and `1<k<K`. Duplicate cuts and repeated trivial targets are
included; these counts are arithmetic tests, not counts of rank-admitted
cycles or of independent samples.

| source counts | tested arc choices | noninteger unit targets | pass wrong 1/q | pass correct 1/(q Q_w) |
| --- | ---: | ---: | ---: | ---: |
| 7,13 | 813 | 803 | 813 | 63 |
| 17,32 | 45666 | 45607 | 45666 | 398 |

Every correct strict pass is exactly an equality with the source lattice,
equivalently an already admitted target after native scaling by Q_w. For
each source the closest nonzero difference **attains** `1/(q Q_w)` on an
actual two-arc target. Thus no uniform improvement of that separation gap
can be asserted for this family. At native scaling the source is ordinary;
the strict `1/q_native` test is exactly the existing target-integrality
predicate. It supplies no independent estimate forcing that predicate.

There is also a false inequality in the proposed precision budget. In
general

    2^A/3^K - 1 <= K/(3*m_w)

does not follow from the logarithmic product identity. The ordinary repeated
trivial word (2,2) gives 7/9 on the left and 2/3 on the right. This is a
counterexample to the asserted general estimate, not a primitive nontrivial
cycle counterexample. The correct bounds are

    ln(2^A/3^K) < K/(3*m_w),
    2^A/3^K - 1 <= (1+1/(3*m_w))^K - 1 < exp(K/(3*m_w))-1.

No useful `q <= about m_w/K` conclusion is established without the missing
approximation estimate and a regime in which that exponential error is
controlled. Moreover, if the comparison integer L is an actual source phase,
exact equality returns to the same deterministic cycle and cannot by itself
produce a lower original primitive period. A useful approximation would have
to land at a genuinely different source-derived integer and prove its whole
literal return. That input remains unknown on ordinary unit sources.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/_index|finite replay]] checks every stated two-arc choice and the exact inequalities. The [[research/g0_cycles/higher_support_literal_descent/source_transport/_index|ordinary supplier]] is still missing.
