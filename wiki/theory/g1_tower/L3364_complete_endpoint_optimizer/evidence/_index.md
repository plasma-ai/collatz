---
name: theory/g1_tower/L3364_complete_endpoint_optimizer/evidence
desc: "Exact re-runnable author evidence for L3364, with full source and primitive payment."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:17:06Z
---

# theory/g1_tower/L3364_complete_endpoint_optimizer/evidence

[[theory/g1_tower/L3364_complete_endpoint_optimizer/_index|..]]

[[theory/g1_tower/L3364_complete_endpoint_optimizer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3364_complete_endpoint_optimizer/evidence/main.py
```

endpoint.py compares 1,134 complete small oracles, twenty actual-bank value-coset minima through precision 596, the seed-27 window counterexample and the first-bit mismatch witness.

Arithmetic is exact Python integers, fractions and python-flint rational
matrices in the repository environment. The implementation lives in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence/_index|the shared ordered-block evidence]];
it reuses L3356's complete coefficient-kernel helper and, for the
endpoint comparison, L3360's separate value-coset optimizer. Every
entry point resolves paths from its file and uses explicit Checker
obligations which remain active under Python -O. It accepts no reduced
quick mode. Expected runtime is seconds to a few minutes on an ordinary
development machine. Disposable exact records go only to the shared
evidence/output directory and are not premises.

These are deterministic finite author checks. The owning written
proof supplies the all-order deduction; numerical logs do not certify
that deduction. Displayed logarithms are not used to decide signs.
Negative witness margins do not assert global one-norm optimality.
No independent verification or whole-target solution is asserted.
