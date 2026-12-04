---
name: theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_proof
title: "A uniform cyclic-range height ceiling \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# A uniform cyclic-range height ceiling — proof

***

Put epsilon=A-rs and eta_i=log_2(1+1/(3x_i)). Multiplying the cycle
equations gives

    epsilon = sum_i eta_i > 0,
    epsilon < r/(3h ln(2)),
    log_2(x_j/x_i) = W_j-W_i + sum_(i<=t<j) eta_t.

Choose the forward arc, of length at most r, from a maximum to a minimum.
Its walk displacement is -log_2(M/h)-sum eta_t. Hence
log_2(M/h)<=Delta. In particular an extra epsilon loss is unnecessary.

[[theory/g1_tower/L328_rhin87_effective_measure/_index|The effective measure supplies |A/r-s|>1/(360 r^(143/10))]],
with its published-source qualification unchanged. Thus

    epsilon > 1/(360 r^(133/10)),
    h < (360/(3 ln(2))) r^(143/10),
    M < 174*2^Delta*r^(143/10).

The strict rational-series enclosure ln(2)>69/100>20/29 verifies
360/(3 ln(2))<174. This proof has no large-epsilon regime condition.

[[theory/models_computation/unit_return_trace/L8145_phase_height_separation/_index|Integer phase separation says a shared length-l factor forces an endpoint difference at least 2*3^l]].
At l=L0, 2*3^l>M, so distinct phases cannot share that factor. This uses
the fact that the phases are distinct ordinary odd integers. Rational
phases have no such nonzero integer spacing.

The range Delta bounds those factors only when l<=r. The same cycle can
be traversed several times, accumulating negative walk drift. To use a
longer factor, prove its range directly from the height identity instead.

## The anchored-cut limitation

The word (2,1,2) has the positive rational profile (29/5,23/5,37/5).
One anchored range is s-1, but the full cyclic range is 2(2-s), and
log_2(37/23)>s-1. Substitution of the anchored range into the stated
height bound is not licensed. The evidence reconstructs these quantities.
