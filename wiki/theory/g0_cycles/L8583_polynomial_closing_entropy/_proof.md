---
name: theory/g0_cycles/L8583_polynomial_closing_entropy/_proof
desc: "A degree bound on highly resonant closing-exponent counts."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8583_polynomial_closing_entropy/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

**Proved, author.** Let P in Z[Q] be nonzero of degree at most d, let v be
the minimum ternary valuation of its coefficients, and let A be a ternary
unit. For integer B>=1 and

    n > v+d*(1+floor(log3 B)),

there are at most d integers t in [0,B] for which
v3(P(A*4^t))>=n. Consequently, for a binomial T with B fair trials,

    Pr(v3(P(A*4^T))>=n) <= d/sqrt(B+1).             (PCE)

If d+1 such t existed, interpolate P at q_i=A*4^t_i. Each interpolation
denominator has valuation

    sum_(j!=i) v3(q_i-q_j)
      = sum_(j!=i) [1+v3(t_i-t_j)]
      <= d*(1+floor(log3 B)).

All numerator polynomials have ternary-integral coefficients. Hence every
coefficient of P would have valuation strictly greater than v, a
contradiction. This works even for repeated roots and does not require a
classification of p-adic or rational roots. For d=0 the event is empty.
Clearing fixed rational coefficient denominators gives the corresponding
rational-polynomial statement with the actual valuation shift retained.
