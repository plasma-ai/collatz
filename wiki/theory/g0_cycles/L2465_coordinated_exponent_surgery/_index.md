---
name: theory/g0_cycles/L2465_coordinated_exponent_surgery
desc: "Disjoint exponent transfers give an exact full-conductor guard and repair specified single-transfer failures."
tags: []
sources: []
id: L2465
statement: |
  For a positive ordinary odd cycle with exponents e_i and
  conductor Delta, transferring an integer d from e_t to e_i,
  i<t, changes its numerator by (2^d-1) sum_(i<j<=t)
  3^(K-1-j)2^(a_j), provided both new exponents remain positive.
  Corrections on disjoint index intervals add. If their sum is
  zero modulo Delta, the constructed complete same-count target word
  is an ordinary positive cycle. If the source presentation is one
  primitive period, a presented-exit saving, or no exit increase
  and a smaller minimum, gives primitive (exit count, minimum) descent;
  A<2K excludes a trivial target. The displayed formal K69 and K89
  sources admit no single full-gcd-preserving transfer, but each has
  disjoint double transfers with strict exit saving. This is a
  guarded construction, not a theorem that the guard occurs for
  every ordinary countercycle. Coprime formal two-exit rank traps
  obstruct a uniform same-count formal descent even with unlimited
  exponent edits.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2465_coordinated_exponent_surgery

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2465_coordinated_exponent_surgery/_proof|_proof]]: Complete author argument with its exact hypotheses, dependencies and controls.

[[theory/g0_cycles/L2465_coordinated_exponent_surgery/evidence/_index|evidence/]]: Deterministic exact evidence for the stated domain, with no cached-success premise.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
the complete argument and its limits. The [evidence](evidence/_index.md)
recomputes the declared exact checks. No independent review, Lean
verification or solution of L526 is claimed.

**Dependency roles.** All algebraic and finite assertions are derived here. The
[[theory/g0_cycles/L2460_presented_rank_target_obstructions/_index|formal
rank obstructions in L2460]] are related context; the explicit coprime
specialization used here has its own numerator proof and check.

The [[research/g0_cycles/integral_return_folding/closure_and_landing|closed-source
sketch]] uses the result only at its stated scope and retains the
missing ordinary-source coverage.

## Roadmap

The stated result has no remaining obligation at author standing.
The whole-source supplier remains open in the linked research account.
