---
name: theory/g1_tower/L10744_reset_transport_norm_two_ceiling
desc: "Full rational norm-two reset transport preserves the primitive original polynomial, and its unrestricted positive-source gain has supremum M squared."
tags: []
sources: []
id: L10744
statement: |
  For U=aX+b with nonzero rational a and Q nonzero rational, the family
  of primitive integer polynomials proportional to
  (uU+vQ)^2+2w^2 U^2, with rational u,v,w, is invariant under
  Uprime=R U+Q and Qprime=lambda Q for nonzero rational R,lambda,
  after full rational clearing and content division. The subfamily w=v
  need not be invariant. For each positive integer M, the supremum of
  2^v2(P(M))/||P||_1 over the strictly positive real quadratics in the
  enlarged family is M^2. The same supremum holds for every fixed U,Q.
  The result imposes no word-dependent constraint on the rational parameters.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10744_reset_transport_norm_two_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10744_reset_transport_norm_two_ceiling/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
