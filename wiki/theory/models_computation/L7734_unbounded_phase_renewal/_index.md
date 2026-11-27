---
name: theory/models_computation/L7734_unbounded_phase_renewal
title: "A short literal phase renews arbitrarily long later phases"
desc: "A single ordinary integer realizes maximal phase lengths (1,1) followed by any prescribed (r,s), while the renewal itself decreases numerically."
tags: []
sources: []
id: "L7734"
statement: "For every r,s>=1, the positive-top g,h subsystem of L7732 has a literal same-source path with successive maximal g/h phase lengths (1,1) and (r,s). If A is the first source and C the second phase source, then g(A)=2C and C<A. Thus no finite bound on the next two phase lengths depends only on the preceding two lengths, even though this reset admits numerical payment."
status: "proved"
tier: 0
depends_on: ["L7732"]
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# A short literal phase renews arbitrarily long later phases

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7734_unbounded_phase_renewal/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

***

The [author proof](_proof.md) establishes the exact frontmatter statement
at tier 0. No independent review or formal verification is claimed.

[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732 supplies the guarded top maps and their exact maximal-run identity]].

**Evidence.** [[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/_index|The shared exact replay]]
checks the finite witnesses, native guards and control cases. Its finite
tests do not independently certify the general argument.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|The construction toward an all-edge comparison]]
retains the missing renewal and coverage steps; the Collatz target remains open.
