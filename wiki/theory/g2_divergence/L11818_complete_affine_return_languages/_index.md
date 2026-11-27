---
name: theory/g2_divergence/L11818_complete_affine_return_languages
title: "Complete affine-return languages give smaller nonjoining H2 outputs"
desc: "Two explicit complete parity languages recode one unchanged ordinary source into a fixed strictly smaller divergent H2 output with full envelope at most thirty-nine or nine."
tags: []
sources: []
id: L11818
statement: "For positive shortcut T, let d(x)=v2(x+1), D(x)=sup_{h>=0}(3d(T^h(x))-2h), and call D(x)=3d(x) present-dominated. Consider either (i) c=1 and input blocks U_R=1^R101000000011 with output blocks V_R=1^R000111010000, R in {12,13}, or (ii) c=5 and input/output pairs (110,110) and (11001110110,11101110010). If one positive integer n>c has its entire parity tape tiled by the input blocks, then m=(n-c)/2 is one positive integer below n whose entire actual tape is tiled by the corresponding output blocks. At every block boundary t, T^t(m)=(T^t(n)-c)/2. Both orbits diverge. The output has D(T^s(m))<=39 in (i), or <=9 in (ii), for every s, and cofinal present-dominated clocks of depth at most 13 or 3, respectively. The two orbits do not join at any clock alignment. Consequently a globally least divergent H2 original cannot realize either complete input language. Neither an ordinary infinite realizer nor arbitrary-H2 coverage is asserted."
status: proved
tier: 0
depends_on: ["L11819"]
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T18:41:09Z
---

# Complete affine-return languages give smaller nonjoining H2 outputs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11818_complete_affine_return_languages/_proof|_proof]]: Two explicit complete parity languages recode one unchanged ordinary source into a fixed strictly smaller divergent H2 output with full envelope at most thirty-nine or nine.

[[theory/g2_divergence/L11818_complete_affine_return_languages/evidence/_index|evidence/]]: Local entry point for the exact retained finite witnesses and their scoped checks.

[[theory/g2_divergence/L11818_complete_affine_return_languages/identity_edges|identity_edges]]: Exact positive finite identity blocks show why arbitrary recodings cannot inherit the special complete-language envelope bound; pure output bursts retain their finite scope.

***

**Statement.** For positive shortcut T, let d(x)=v2(x+1), D(x)=sup_{h>=0}(3d(T^h(x))-2h), and call D(x)=3d(x) present-dominated. Consider either (i) c=1 and input blocks U_R=1^R101000000011 with output blocks V_R=1^R000111010000, R in {12,13}, or (ii) c=5 and input/output pairs (110,110) and (11001110110,11101110010). If one positive integer n>c has its entire parity tape tiled by the input blocks, then m=(n-c)/2 is one positive integer below n whose entire actual tape is tiled by the corresponding output blocks. At every block boundary t, T^t(m)=(T^t(n)-c)/2. Both orbits diverge. The output has D(T^s(m))<=39 in (i), or <=9 in (ii), for every s, and cofinal present-dominated clocks of depth at most 13 or 3, respectively. The two orbits do not join at any clock alignment. Consequently a globally least divergent H2 original cannot realize either complete input language. Neither an ordinary infinite realizer nor arbitrary-H2 coverage is asserted.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
supplies the stated scope. No independent review or formal verification
is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/_index|The affine-return sketch]]
distinguishes complete conditional outputs from the missing unchanged-source
acquisition theorem. This claim does not construct an ordinary divergent source.

**Finite scope.** [[theory/g2_divergence/L11818_complete_affine_return_languages/identity_edges|Exact finite identity edges]] show that the envelope bound nine does not extend to arbitrary identity recodings. Their ordinary sources converge; no divergent H2 counterexample is asserted.

## Roadmap

The stated proposition is proved at author standing. The linked research
retains the separate common-future, output-envelope and arbitrary-H2 obligations.

**Dependency role.** [[theory/g2_divergence/L11819_synchronous_half_affine_nonjoining/_index|L11819 excludes a common future for the cofinal synchronous half-affine outputs]].


## How to verify

Read the proof and run the [[theory/g2_divergence/L11818_complete_affine_return_languages/evidence/_index|exact finite checks]]
from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11818_complete_affine_return_languages/evidence/main.py
```
The infinite conclusions use the proof, not extrapolation of these tests.
