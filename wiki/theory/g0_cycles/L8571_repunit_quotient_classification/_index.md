---
name: theory/g0_cycles/L8571_repunit_quotient_classification
desc: "Elementary classification of geometric repunit quotients that are powers of three."
tags: []
sources: []
id: "L8571"
statement: "For a|n and b|m, Q(n,a)=(2^n-1)/(2^a-1), a quotient Q(n,a)/Q(m,b) which is a power of three has exponent of absolute value at most two. Apart from identical parameters, the possibilities are two values one; one and Q(2,1)=3 or Q(6,3)=9; equal lengths with denominator-exponent pair {1,2} or {3,6}; or unequal nontrivial lengths among {3,9} or {Q(3,1)=7,Q(6,2)=21,Q(6,1)=63}. Only admissible divisor pairs are included. For two nontrivial values of unequal lengths, the exact finite reduction is n,m<=63."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8571_repunit_quotient_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8571_repunit_quotient_classification/_proof|_proof]]: Elementary classification of geometric repunit quotients that are powers of three.

***

For a|n and b|m, Q(n,a)=(2^n-1)/(2^a-1), a quotient Q(n,a)/Q(m,b) which is a power of three has exponent of absolute value at most two. Apart from identical parameters, the possibilities are two values one; one and Q(2,1)=3 or Q(6,3)=9; equal lengths with denominator-exponent pair {1,2} or {3,6}; or unequal nontrivial lengths among {3,9} or {Q(3,1)=7,Q(6,2)=21,Q(6,1)=63}. Only admissible divisor pairs are included. For two nontrivial values of unequal lengths, the exact finite reduction is n,m<=63.

[[theory/g0_cycles/L8571_repunit_quotient_classification/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```
