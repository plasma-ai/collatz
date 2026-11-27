---
name: theory/g1_tower/L3314_critical_clock_pair/evidence
desc: Exact cancellation, full prices, valuation bounds and preserved cyclic roots for the critical clock.
created: 2026-10-27T23:58:49Z
updated: 2026-10-28T00:14:53Z
---

# theory/g1_tower/L3314_critical_clock_pair/evidence

[[theory/g1_tower/L3314_critical_clock_pair/_index|..]]

[[theory/g1_tower/L3314_critical_clock_pair/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g1_tower/L3314_critical_clock_pair/evidence/main.py

The full finite domain is j=5,...,64 and j=96,128. The script
reconstructs sparse integer polynomials, checks every coefficient
between the claimed degree and contact, evaluates the original
image, charges all coefficients, and compares exact integer squares
for the saving greater than j/2+5. The real finite-sum identity and
the bound on weighted source terms are also checked. No floating
point value enters a guard.

Separate exact controls retain the seed-seven root Y=8, the minus
cycle's root Y=4 and the plus-five cycle's root Y=4. The last fails
the decreasing-term test at its own evaluation point. The proof,
not the finite range, establishes formal H1 and the cofinal saving.
The driver uses the shared Checker, has no quick mode or cached
inputs, and completes in seconds. Its author checks confer no
independent verification standing.
