---
name: theory/g0_cycles/L2577_unbounded_source_code_window/_proof
desc: "An explicit native descent family has exact minimum forward code width 5n-1 for its specified five-phase target."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2577_unbounded_source_code_window/_proof

***

The complete proof is in [[research/g0_cycles/higher_support_literal_descent/source_rules/height_codes|source-dependent finite codes]]. The original source is a primitive two-run binary word, with determinant 2^(8n)-3^(5n)>0 and carry 3^(5n)-2^(5n). Modulo 13 the determinant vanishes, whereas the carry is 9^n-6^n, nonzero when 4 does not divide n because 8 has order four. Thus the reduced source conductor contains 13. The target has primitive odd period 5 and maximum 557/13. For n>1 its period decreases; for n=1 the source maximum is 1121/13. These compare the original primitive cycles.

At width at most 5n-2, at least three consecutive source windows are all ones, forcing three equal consecutive output bits. The cyclic target parity 11011010 has no such run. At width 5n-1 only two windows are all ones; every mixed window is unique because its transition positions determine its origin, the width being shorter than the one-run and longer than the zero-run. Align the repeated pair with a target 11 and assign all other observed windows their required bits. Extend the code arbitrarily on unobserved windows. This attains the bound.

The source conductor is generally greater than one. The construction proves neither existence of a hypothetical ordinary source nor existence of a lower admitted target for every such source.
