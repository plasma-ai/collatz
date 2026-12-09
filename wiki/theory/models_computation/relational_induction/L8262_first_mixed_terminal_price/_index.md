---
name: theory/models_computation/relational_induction/L8262_first_mixed_terminal_price
desc: "The first mixed-state contraction family pays its original source price before its companion can be 1 or 2."
id: L8262
statement: "In the full native family of L8261, retain r>=37, t>=1, original source n, original smaller head h, and the unpaid return (k,3k-1). Write k+1=2^s w with s>=2 and w odd. On the complementary guard u=(3^(s-1)w-1)/4 a positive integer, the source and head reach (9u+2,u). If u=4^j v, j>=0, their further native contraction words give (3^(j+2)v+2,v). One has v=2 modulo 3. If v=2, then 3^(j+2)v+2<n. Thus no unpaid state in this first contraction family has its head in {1,2}. The original price is not reset, and the conclusion is not asserted for later returns with different provenance."
status: proved
tier: 0
lean: Collatz.L8262.claim
depends_on: [L8242, L8258, L8261]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/relational_induction/L8262_first_mixed_terminal_price

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_proof|_proof]]: Native block divisibility bounds the coefficient, while a terminal head 2 forces a long contraction run.

[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence/_index|evidence/]]: Exact constants, carry identities, terminal inequalities under relaxed necessary conditions, and control cycles.

***

The [proof](_proof.md) uses the complete initial and repeated-block guards
to bound the accumulated coefficient in terms of the actual parameter k.
The terminal value v=2 then forces enough native contractions to pay n.
All variables in the theorem are ordinary positive integers.

**Dependency role.** [[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261 supplies the full original-source family, the unpaid return, and the complementary contraction identity]].
The Lean proof imports the Lean modules of L8261 for the family, the endpoint
identity and the carry certificates.
The original-price argument in
[[research/models_computation/relational_induction/guard_completion/_index|guard completion]]
uses this boundary for a proposed trace based on the known-convergent
original head. Coverage of all other exits and the boundary after further
returns remain open. No global trace or convergence theorem is asserted.

## Evidence and standing

The [evidence specification](evidence/_index.md) separates exact checks
of the inequalities from native integer witnesses. In particular, rational
tests of relaxed necessary conditions are not described as native orbits.

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence/main.py
```

The declaration named in the `lean:` field, `Collatz.L8262.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). Its module has no `Fidelity.lean`
pins, and no independent whole-statement fidelity audit of that declaration is
retained (no report, grade or decision record naming its subject date, paths,
scope and verdict), so the card is author-recorded (tier 0). No independent
review is claimed.

## Roadmap

The stated first mixed-state contraction original-price bound is closed at author standing (tier 0), with `Collatz.L8262.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Cover the remaining exits and post-return boundaries in [[research/models_computation/relational_induction/guard_completion/_index|the guard-completion sketch]].
