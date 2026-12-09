---
name: theory/g0_cycles/L2304_five_label_rounding
desc: "A proper rational source with 11 and an exponent two or three has an unbounded-coefficient strict certificate on at most five labels."
tags: []
sources: []
id: "L2304"
statement: "Let a primitive positive literal rational 3x+1 odd cycle have minimum above one, common reduced denominator d>1, consecutive exponents a_i=a_{i+1}=1, and some a_j in {2,3}. For H=max floor(log2 x_k), l_k=2^{H-floor(log2 x_k)}, and u_k=l_k x_k, there is a primitive integer vector c supported on at most five labels with sum c_k=sum c_k l_k=0 and 0<N(sum c_k u_k)<1, where N(z)=|z||z|_2|z|_3 for nonzero z. No coefficient bound is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T07:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2304_five_label_rounding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2304_five_label_rounding/_proof|_proof]]: A proper rational source with 11 and an exponent two or three has an unbounded-coefficient strict certificate on at most five labels.

[[theory/g0_cycles/L2304_five_label_rounding/evidence/_index|evidence/]]: Exact executable evidence for the stated selector claim.

***

Proper rational cycles with a consecutive-one pair and an exponent two
or three admit an explicit strict annular certificate on at most five labels.
The coefficients are unbounded and the construction returns zero on the
corresponding integer case.

The complete argument is in [[theory/g0_cycles/L2304_five_label_rounding/_proof|proof]]. Its standing
is author-recorded, tier 0. No independent examination or integer-cycle
proof is claimed. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|selector analysis]] explains its place in the
whole-target sketch and the remaining gap.

## Verification

Run the exact replay from the repository root:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2304_five_label_rounding/evidence/main.py
```

The replay reconstructs literal sources and coefficient vectors. Exact zero
is retained as zero, never counted as a strict norm certificate.

## Roadmap

The stated five-label strict annular certificate on proper rational cycles is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining a nonvanishing selector on integer cycles in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|the selector analysis]] remains open.
