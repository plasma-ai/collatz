---
name: theory/models_computation/source_elimination/L5510_double_packet_companion
desc: "A changed negative-five companion cancels two independent long runs and returns to a proved merger head."
tags: []
sources: []
id: L5510
statement: "Let ell>=2,h>=5,K,u be positive integers with u odd, 9^ell*K=3+2^(h+1)*u and 3 dividing n=8^ell*K-5. Put R=n+1,m=(n-35)/8,V=3^(h-4)*u. The literal prefixes in the proof reach (81V-1,V-1) at clocks3ell+h+1 and3ell+h-2, and rho(m)<R. If V=67948220347 modulo2^38, the displayed38-letter tails meet at clocks3ell+h+39 and3ell+h+36; every earlier source rank is at least R when ell>=10,h>=27. Alternatively V=4620828016635 modulo2^43 gives a native20-letter return to the L5508 head and a merger at clocks3ell+h+44 and3ell+h+41. Each guarded family has infinitely many positive originals for every allowed ell,h."
status: proved
tier: 0
lean: Collatz.L5510.claim
depends_on: ["L5508"]
created: 2026-10-27T22:50:25Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/source_elimination/L5510_double_packet_companion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5510_double_packet_companion/_proof|_proof]]: A changed negative-five companion cancels two independent long runs and returns to a proved merger head.

[[theory/models_computation/source_elimination/L5510_double_packet_companion/_qualification|_qualification]]: Exact scopes of fixed-pair, same-core, cofactor and inverse-pruning failures.

[[theory/models_computation/source_elimination/L5510_double_packet_companion/evidence/_index|evidence/]]: Exact native words, rank inequalities, original labels and complete positive control cycles.

***

Let ell>=2,h>=5,K,u be positive integers with u odd, 9^ell*K=3+2^(h+1)*u and 3 dividing n=8^ell*K-5. Put R=n+1,m=(n-35)/8,V=3^(h-4)*u. The literal prefixes in the proof reach (81V-1,V-1) at clocks3ell+h+1 and3ell+h-2, and rho(m)<R. If V=67948220347 modulo2^38, the displayed38-letter tails meet at clocks3ell+h+39 and3ell+h+36; every earlier source rank is at least R when ell>=10,h>=27. Alternatively V=4620828016635 modulo2^43 gives a native20-letter return to the L5508 head and a merger at clocks3ell+h+44 and3ell+h+41. Each guarded family has infinitely many positive originals for every allowed ell,h.

The [proof](_proof.md) gives the complete argument; [executable evidence](evidence/_index.md) checks exact affine coefficients, guards and stated finite witnesses. Standing is author-recorded only (tier 0): the declaration named in the `lean:`
field, `Collatz.L5510.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

**Dependency role.** [[theory/models_computation/source_elimination/L5508_uniform_packet_merger/_index|L5508 supplies the native head construction used in the proof]]. The Lean proof uses the Lean modules of L5508 for its packet, odd-run and head-merger lemmas.

The [[research/models_computation/recursive_source_guards/_coverage_compiler|whole-source coverage sketch]] states the remaining global input and the scopes of the failed repairs.

The [qualification](_qualification.md) gives complete fixed-pair and
same-core counterexamples and the exact scopes of the failed cofactor and
value-pruning shortcuts. It also preserves positive complementary word
certificates. These failures motivate changing the companion and meeting.
