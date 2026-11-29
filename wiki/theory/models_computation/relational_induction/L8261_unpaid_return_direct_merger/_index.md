---
name: theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger
desc: "Unbounded direct mergers close one eighth of the native unpaid-return cylinder at the unchanged original price."
id: L8261
statement: "In the full original-source family of L8258 with r>=37, t>=1 and terminal Y=4804 modulo 65536, the actual source n and its original smaller head h=(8n+27)/9 reach k and 3k-1, respectively, with k>n. Put s=v2(k+1) and w=(k+1)/2^s. If s>=2 and w=3^s modulo 4, the native tails O^s EE and EE O^(s-2) EO meet at (3^s w-1)/4. Their total clocks differ by three. These disjoint guards have relative natural density 1/8 in each fixed r,t source progression. For r>=38 every nonempty source prefix through the meeting remains above n. No induction call at k is used."
status: proved
tier: 0
lean: Collatz.L8261.claim
depends_on: [L8258, L8242]
created: 2026-10-28T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_proof|_proof]]: An explicit odd-run merger composes with the unpaid native return without invoking its oversized induction parameter.

[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence/_index|evidence/]]: Exact local word identities, complete guards, original-source replays, prefix margins and native cycle controls.

***

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L8261.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). Its module has no `Fidelity.lean` pins, and no
independent whole-statement fidelity audit of that declaration is retained (no
report, grade or decision record naming its subject date, paths, scope and
verdict), so the card is author-recorded (tier 0). The source and head are
ordinary positive integers, and every letter has its native guard. No
independent verification or solution of the Collatz conjecture is claimed.

**Dependency role.** [[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_index|L8258 supplies the original smaller head, the full source progression, and the exact unpaid return to (k,3k-1)]].
The Lean proof imports the Lean modules of L8258 and, through them, those of L8242 for the words, the carry certificate and the residue counting.
The result closes further guards in
[[research/models_computation/relational_induction/guard_completion/_index|the original-price guard-completion argument]].
The remaining seven eighths are not declared permanently uncovered.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes the finite
arithmetic checks from the arguments proving the unbounded quantifiers.

## Roadmap

The stated clause is complete at author standing. Universal coverage of
the complementary guards and a sound global decreasing trace remain open
in the linked research argument.
