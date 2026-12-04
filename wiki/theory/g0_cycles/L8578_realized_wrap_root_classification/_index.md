---
name: theory/g0_cycles/L8578_realized_wrap_root_classification
desc: "Open classification of common wrap roots compatible with actual one-drop heights."
tags: []
sources: []
id: "L8578"
statement: "For every wrap arc of length L<k/8192 in a sufficiently large one-drop source, using its realized height offsets and removing polynomial coefficient content as in L8576, any nonzero common root of R and C is either not a ternary unit or is a signed power of two."
status: "open"
depends_on: ["L8569", "L8576"]
created: "2026-10-28T02:15:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8578_realized_wrap_root_classification

[[theory/g0_cycles/_index|..]]

***

For every wrap arc of length L<k/8192 in a sufficiently large one-drop source, using its realized height offsets and removing polynomial coefficient content as in L8576, any nonzero common root of R and C is either not a ternary unit or is a signed power of two.

Standing: open. The linear determinant reduction is proved at author scope, but neither positivity nor finite root tests classify every realized root. Unrestricted-weight coprimality is false; its Q-8 example is not a counterexample to this realized-height assertion.

## Roadmap

Resolve the realized height constraints at the explicit linear root, or bound the root evaluation directly.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]]; [[theory/g0_cycles/L8576_wrap_linear_common_factor/_index|L8576 supplies the exact linear wrap-factor reduction]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/root_geometry|Fixed-point coincidence and weight pinning]] describe the remaining deterministic classification. [[theory/g0_cycles/L8584_mixed_wrap_content/_index|Randomizing the closing exponent pays the analogous content input on BOD]] without resolving this UOD statement. [[theory/g0_cycles/L8588_bounded_wrap_root_classification/_index|A non-dyadic ternary-unit bounded-member root]] refutes only an extension to the larger family, not this three-label claim.
