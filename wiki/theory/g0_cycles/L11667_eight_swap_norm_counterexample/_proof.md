---
name: theory/g0_cycles/L11667_eight_swap_norm_counterexample/_proof
desc: "Exact argument and limitations of L11667."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11667_eight_swap_norm_counterexample/_proof

***

The eight positions are disjoint occurrences of 12. Their defect exponents
s=K-1-((i+1)A mod K) are 40,24,33,1,32,12,37,18. Thus

    R=1+sum_s(tau^(s+1)-tau^s).

The exact integer resultant Res(z^101-2,1+sum_s(z^(s+1)-z^s)) has the
magnitude in the statement. The replay constructs the word from its counts
and positions, checks every swap and exponent, evaluates the resultant with
integer arithmetic, and compares it to 3^101 and D. It also verifies that
the word has conductor exactly D, so the witness is not ordinary.

This refutes the stated all-order uniform norm bound. It does not refute an
eventual estimate with exceptions or a prefactor, an exclusion using more
arithmetic, or a different defect-reducing transformation. The one- and
two-swap conditional exclusion retains its own hypotheses.
