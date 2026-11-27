---
name: theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence
desc: "At fixed coprime totals, a positive valid-word carry supplier is equivalent to absence of ordinary unit cycles."
tags: []
sources: []
id: L12279
statement: >-
  Fix K>=2, A with gcd(A,K)=1 and D=2^A-3^K>0. Let W be the finite set of primitive positive-exponent words with these totals, each normalized to minimum depth, and let Cyc be its ordinary unit 3x+1 sources. For w in Cyc, a valid w-prime in W has integral carry f_w-f_wprime=(beta^A-3)Q if and only if w-prime is in Cyc. The statement that every w in Cyc admits a distinct such target with all Q_i>0 is equivalent to Cyc being empty. This equivalence does not rule out constructing a supplier by contradiction and asserts no noncoprime extension.
status: proved
tier: 0
depends_on: ["L12277"]
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:38:38Z
---

# theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_proof|_proof]]: At fixed coprime totals, a positive valid-word carry supplier is equivalent to absence of ordinary unit cycles.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated interface. It does not prove a uniform ordinary-source supplier
or the positive-cycle conjecture. No independent verification is claimed.

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/evidence/_index|The evidence specifies the finite test domains,
exact inputs, and their limitations]]. The proof supplies the universal
argument; the finite tests do not replace it.

## Roadmap

The stated interface has no open obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/positive_quadratic_selection/_index|The ordinary closed-source selection sketch]]
states the missing uniform implication and the scope of the controls.

**Dependency roles.** [[theory/g0_cycles/L12277_valid_word_carry_descent/_index|L12277 supplies the actual quotient coordinates and the conditional positive integer mass descent]].
