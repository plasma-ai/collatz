---
name: theory/spine_potential/L1569_prefix_correction_prices/evidence
desc: Exact conductor, contact-module and original-source congruence checks, including positive and negative controls and inadmissible-source lattices.
tags: []
sources: []
created: 2026-10-29T10:22:00Z
updated: 2026-10-29T10:30:01Z
---

# theory/spine_potential/L1569_prefix_correction_prices/evidence

[[theory/spine_potential/L1569_prefix_correction_prices/_index|..]]

[[theory/spine_potential/L1569_prefix_correction_prices/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/spine_potential/L1569_prefix_correction_prices/evidence/main.py`.
The deterministic run normally takes under five seconds. It uses exact
integers and fractions, the standard library, the shared `Checker`, and
the retained polynomial arithmetic and source-bank helpers in
L1568's evidence. It requires no private input, external arithmetic
package, network resource or cached output.

The complete run checks 60 exact literal conductors, 120 formal
rational-correction minors, 80 evaluated-lattice panels and 12
inadmissible positive-source panels. Every intermediate integer bank is
checked. The formal module's contacts, determinant and shifted degree
sum are checked directly; Gauss reduction preserves the complete
integer lattice determinant and congruences. All nonzero minors retain
their full binary divisibility and real price. The program returns a
nonzero status on any failure, including under `python -O`.

These are the first tests and finite arithmetic checks in the owning
proof. They are not independent mathematical review, optimal lattice
height bounds, or evidence for an infinite source obtained by changing
finite cylinder representatives. No test establishes arbitrary-source
acquisition. All unbounded assertions rest on the written proof.
