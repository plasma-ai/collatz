---
name: theory/models_computation/L9683_exceptional_native_order_criteria
title: "L9683: exceptional native order criteria"
desc: "Exact divisor tests and parity restrictions for the two canonical renewal equalities; no all-parameter exclusion is asserted."
tags: []
sources: []
id: L9683
statement: "Let n>=3, n<=E<2n, p=3^n, D=2^E-p>1 and b=ord_D(2). Then b divides E if and only if D divides p-1, if and only if gcd(2^E-1,p-1)=D, if and only if (k+1)p-k*2^E=1 for an integer k>=1. In this case k=(p-1)/D, v2(k)=v2(p-1), E is the least integer with 2^E>p, and n+E is odd. If r>=1 and D'=2^(E-r)-p>0, then b>E and b=2E-r if and only if D divides p^2-2^r, if and only if the least nonnegative residue of p^2 modulo D is 2^r. In this second case (p^2-2^r)/D is a positive odd integer; if r is odd, n is even."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# L9683: exceptional native order criteria

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9683_exceptional_native_order_criteria/_proof|_proof]]: Divisor equivalences, a quadratic descent for equal even parities, and the lower-conductor order bound.

***

These are all-parameter equivalences, not a classification of the parameters
that actually satisfy them. In particular, the remaining mixed-parity cases
of the first criterion are not excluded.

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L9683_exceptional_native_order_criteria/_proof|elementary proof]]
uses no assumption that a positive integer cycle exists. No independent or
formal verification is asserted.

The criteria concern the exceptional equalities in
[[research/models_computation/native_seam_return/renewal_repairs|canonical native renewal]].
They do not supply the positive target-word decoder or any height bound.

## Verification

Read the proof. The finite arithmetic cross-checks share the entry point
documented in
[[research/models_computation/native_offset_descent/evidence/_index|the exact evidence coverage]]:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

## Roadmap

No author-proof obligation remains for the stated criteria. The
[[research/models_computation/native_offset_descent/_index|cycle-descent sketch]]
still needs source coverage; an empty exceptional domain would not establish it.
