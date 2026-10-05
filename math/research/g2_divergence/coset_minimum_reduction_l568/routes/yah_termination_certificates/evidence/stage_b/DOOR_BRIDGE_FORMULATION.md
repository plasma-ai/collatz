---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/DOOR_BRIDGE_FORMULATION
title: Pre-registered semantic-bridge deepening
desc: |
  Pre-registration for the bridge-scope analysis — the quota-sign
  question, the exact integer comparison to certify, and the scope
  boundaries of the soundness implication.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# Pre-registered semantic-bridge deepening

***

**Lead language only.** Before the exact arithmetic check, test the following one-way implication, which is the only direction a termination certificate needs:

> If the 223-rule exact-string system terminates on all finite strings, then there is no infinite plus-lane, all-odd, low-lift corner word whose every sufficiently late endpoint is supercritical and whose depth letters lie in `{1,2}`.

Sharpening.  Let `k_2(n)` count the depth-2 quota updates among the first `n` post-onset rounds and let

    Q_n = 581 k_2(n) - 1419(n-k_2(n))
        = 2000 k_2(n) - 1419 n.

Use the filed M2 lower bound on `p_n=k_2(n)/n`, allowing the bounded one-letter endpoint/index shift explicitly.  The decisive arithmetic question is whether its limiting threshold

    p*=(2-log_2(3))/(log_2(3)-1)

strictly exceeds `1419/2000`.  Certify that sign by the exact integer-power comparison equivalent to it, not floating point.  If positive, the cumulative quota is bounded below, so one finite initial capital turns such a tail into an infinite typed rewrite; termination then excludes it.  Record separately that the converse all-string factoring claim is unnecessary for this soundness direction, and that the conclusion lands only the E-prime corner criterion, not L568 or L528 in full.

Falsifier: `p* <= 1419/2000`, failure of a legal macro-step to expand to a nonempty local rewrite, or a quantifier mismatch showing that filed supercriticality does not apply at all sufficiently late endpoints.
