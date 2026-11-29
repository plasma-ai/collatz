---
name: theory/models_computation/relational_induction/L8258_even_departure_run_mergers
desc: "Unbounded even-departure mergers with the original smaller head."
id: L8258
statement: "For the native pair (3Y-17,4Y-17), the two prefix pairs and complete guards specified in the proof reduce to x and y with y+1=(9/2)(x+1) or 3(x+1). Put epsilon=1 or 0 respectively, s=v2(x+1), w=(x+1)/2^s. Whenever w=3^(s+1) mod4, native tails O^s EO and O^(s-epsilon) EE merge. The disjoint terminal families have combined natural density 1/4096 in Y. For every r>=37,t>=1, they compose with the original smaller head of L8242 through B^(7t); the source never first descends below its original n on these paths."
status: proved
tier: 0
lean: Collatz.L8258.claim
depends_on: [L8242]
created: 2026-10-28T04:55:00Z
updated: 2026-11-29T00:56:32Z
---

# theory/models_computation/relational_induction/L8258_even_departure_run_mergers

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_proof|_proof]]: Two complete prefix guards and arbitrary odd-run tails close even refill departures while retaining the original smaller head.

***

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L8258.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). Its module has no `Fidelity.lean` pins, and no
independent whole-statement fidelity audit of that declaration is retained (no
report, grade or decision record naming its subject date, paths, scope and
verdict), so the card is author-recorded (tier 0). The Lean statement is
narrower than this card in its last clause: for each r>=37, t>=1, s and bound
M it gives one witness w>M, where w is the Lean statement's parameter of the
source n, whose path never first descends below n; the statement above says
"on these paths", and the [proof](_proof.md) argues the whole family. No
independent verification or solution of the Collatz conjecture is claimed.

**Dependency roles.** [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|L8242 supplies the original-priced companion and its full native carry certificate]]. The Lean proof imports the Lean modules of L8242 for its words, its carry certificate and its original-price lemmas.

**Use and limitation.** [[research/models_computation/relational_induction/guard_completion/_index|The guarded completion sketch]]
uses this proposition at its stated scope and keeps universal arithmetic
coverage and a global decreasing trace open.

## Evidence

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/guard_completion/evidence/main.py
```

[[research/models_computation/relational_induction/guard_completion/evidence/_index|The evidence specification]] separates exact
finite checks from the mathematical arguments carrying infinite quantifiers.

## Roadmap

This proposition is complete at author standing. The linked research retains
the remaining coverage and original-price trace obligations.
