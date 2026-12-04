---
name: theory/g0_cycles/L8576_wrap_linear_common_factor
desc: "After coefficient-content removal, wrap polynomials have at most one simple rational nonzero common root."
tags: []
sources: []
id: "L8576"
statement: "For a once-unrolled three-label canonical wrap arc of length L with one formal closing divisor Q and nonclosing exponents in {1,3}, retain realized dyadic weight offsets of logarithmic height O(L) and the whole identity Q*T_raw=R(Q)X+C(Q). Remove polynomial common coefficient content. Away from Q, gcd(R,C) divides a nonzero linear polynomial Delta. Thus it has at most one simple nonzero rational root a/b, of logarithmic height O(L). The primitive joint ternary content at Q=2^k is at most C0(L+1)+v3(b*2^k-a), or C0(L+1) if there is no common root; evaluation requires a nonzero raw coefficient vector, and the finite-valuation bound excludes exact evaluation at that root. No classification of the root as dyadic is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8576_wrap_linear_common_factor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8576_wrap_linear_common_factor/_proof|_proof]]: After coefficient-content removal, wrap polynomials have at most one simple rational nonzero common root.

***

For a once-unrolled three-label canonical wrap arc of length L with one formal closing divisor Q and nonclosing exponents in {1,3}, retain realized dyadic weight offsets of logarithmic height O(L) and the whole identity Q*T_raw=R(Q)X+C(Q). Remove polynomial common coefficient content. Away from Q, gcd(R,C) divides a nonzero linear polynomial Delta. Thus it has at most one simple nonzero rational root a/b, of logarithmic height O(L). The primitive joint ternary content at Q=2^k is at most C0(L+1)+v3(b*2^k-a), or C0(L+1) if there is no common root; evaluation requires a nonzero raw coefficient vector, and the finite-valuation bound excludes exact evaluation at that root. No classification of the root as dyadic is asserted.

[[theory/g0_cycles/L8576_wrap_linear_common_factor/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```
