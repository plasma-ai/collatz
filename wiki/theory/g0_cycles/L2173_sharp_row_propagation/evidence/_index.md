---
name: theory/g0_cycles/L2173_sharp_row_propagation/evidence
desc: >-
  Exact propagation ranks, a sharp rational family, and literal affine integer controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:44:25Z
---

# theory/g0_cycles/L2173_sharp_row_propagation/evidence

[[theory/g0_cycles/L2173_sharp_row_propagation/_index|..]]

[[theory/g0_cycles/L2173_sharp_row_propagation/evidence/main.py|main.py]]: ...

***

The entry point main.py uses integers, Fraction, and modular rank lower bounds, in seconds to a minute. It checks all 8045 positive compositions with 2<=K<=8 and 3K/2<E<2K, ten sharp-family words J=3,...,12, and exact primitive divisions on the stated controls. It reads the literal word and offset-five control from `wiki/theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json`, reconstructing all values rather than reading cached success. Modular rank is a lower bound on rational rank. The proof, not a finite census, establishes the uniform theorem. Internal invariant failures use explicit exceptions and remain active under Python optimization.
