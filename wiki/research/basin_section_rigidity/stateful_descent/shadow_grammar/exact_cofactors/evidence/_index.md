---
name: research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence
desc: "Integer and rational checks for exact cofactors, finite head decisions, affine lifts and boundary returns."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|..]]

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence/main.py|main.py]]: ...

***

All checks use integers or exact fractions. The helpers retain explicit exceptions under Python optimization; the driver uses tools.Checker. No cached success file is an input. The default command runs all legs:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence/main.py
```

Expected runtime is seconds to about one minute. The cofactor leg checks valuation fixtures, 24 arbitrary-second-run constructions and a 120-bit root. The ray leg checks all 256 pairs t,k<=15. The capture leg checks the exact head, 50 exponent representatives and 12 literal replays. The tail leg decides the six displayed completed inputs, including the four empty candidate sets. The lift leg checks seven members of the infinite affine production and its cutoff. The boundary leg checks 25047 literal productions, the five equal-unit cases, 22 finite base trajectories and 1040 two-row offset identities. The return leg checks 1536 unit-one boundary inputs, 6630 cofactor inputs, and 340014 stress inputs, with overlap stated explicitly; these finite tests do not prove the open return assertion. The probes leg replays the 32 complete smaller-smooth unions and searches the stated two-run contracting-tail box without a time cutoff. Uncompleted owner trajectories or exceeded search caps fail rather than receiving terminal labels.

Each claim entry point selects its corresponding leg. The written proofs carry the infinite deductions, exact parameter guards and limitations. The complete smaller-integer census belongs to the separate stateful-descent evidence owner and is not replaced by these restricted unions.
