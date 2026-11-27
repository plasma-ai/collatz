---
name: theory/g0_cycles/unit_support/L10154_pell_quartic_denominators
desc: |
  Fundamental proportional junctions use distinct quadratic fields; their norm and quartic identities expose an explicit rational correspondence that leaks denominator primes.
tags: []
sources: []
id: L10154
statement: |
  Suppose positive fundamental unit-3 rows have an outgoing input
  u=g^s and incoming output v=g^r, where g>1 and r,s are odd positive
  integers, and the incoming exponent is a>=1. The norm-one units with
  real parts 6u+1 and 2^(a+1)v-1 lie in distinct real quadratic fields.
  Any literal common odd-index lift obeys the exact logarithmic condition
  (P1) and the two-Pell and cubic identities (P2)-(P5) in the proof;
  the signed-conjugate norm product is (2^a+3)^2.
  At matched bases, the rational triple (P6) satisfies both Pell equations.
  For every odd u>=3 with A=3u,B=2u, its t-coordinate has in its reduced
  denominator a prime not dividing 6u(3u+1)(2u-1), and u*t^2 is nonintegral.
  For the unrestricted two-Pell family A=1,B=11, the integral common point
  (t,R,S)=(41,29,43) has the two translations by +/-2P displayed in the
  proof; both have smaller positive t and are nonintegral. This last control
  is not a dyadic unit-3 junction. No integral-point classification or
  source-restricted descent theorem is asserted.
status: proved
tier: 0
depends_on: [L7884, L7890]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# theory/g0_cycles/unit_support/L10154_pell_quartic_denominators

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10154_pell_quartic_denominators/_proof|_proof]]: Exact field, norm, quartic and denominator calculations with literal sign and multiplier controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
checks are retained; no independent review or whole-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|L7884 supplies the fundamental unit and literal factorization]]. [[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_index|L7890 supplies the remaining proportional-endpoint system to which the reduction applies]].

**How to verify.** Read the proof and run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py

The shared entry point checks the literal witnesses and the finite domains
declared by its evidence page. It does not assume a complete S-unit list or
invoke an external integral-point theorem.

## Roadmap

Exact integral points, admissible Pell indices and all cyclic constraints remain open in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|the junction-separation sketch]].
