---
name: theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs/_proof
desc: |
  Author argument with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs/_proof

***

For the first arc, cancellation of intermediate states gives
$\prod_{i\in[j,j+d)}\rho_i=2^{A_{j,d}}n_{j+d}/(m^d n_j)$.
The quotient of the two arc products is therefore

\[
 \frac{2^{A_{j,d}}n_{j'}n_{j+d}}
 {2^{A_{j',d}}n_j n_{j'+d}}.
\]

The odd factors on opposite sides are coprime. A cross-side equality
of indices would make the starts equal or the arc a full period;
both are excluded. An equality on one side can produce a square and
does not affect coprimality across the two sides. Thus the entire
common divisor is $2^{\min(A_{j,d},A_{j',d})}$.

Before reduction the numerator minus denominator is

\[
 n_{j'}(m^d n_j+c_{j,d})-n_j(m^d n_{j'}+c_{j',d})
 =n_{j'}c_{j,d}-n_jc_{j',d}.
\]

Division by exactly that common power of two proves the criterion.
For $d=1$, both additive terms equal $c$, giving the stated twin law.
The two arc indicators have the same weight. All remaining factors
are states and powers of two, prime to $m$, so the resulting neighbors
cannot have multiplier valuation $-1$ as an eligible ordinary row does.

The terminal successor belongs to the path's coprimality hypothesis.
Dropping that state can introduce uncancelled common factors and makes
the displayed criterion unwarranted. All sign and multiplier controls
satisfying the hypotheses are preserved; this is an exact reduction,
not a supplier of accepted arc pairs or positive ordinary cycles.
