---
name: theory/g0_cycles/L2927_paired_exponent_normalizer/evidence
desc: "Exact identities, closed rational transports, ordinary controls and cyclic carry repairs."
tags: []
sources: []
created: 2026-10-27T09:11:36Z
updated: 2026-10-27T09:11:36Z
---

# theory/g0_cycles/L2927_paired_exponent_normalizer/evidence

[[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|..]]

[[theory/g0_cycles/L2927_paired_exponent_normalizer/evidence/main.py|main.py]]: ...

***

The entry point is `main.py`; run it from the repository root with

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2927_paired_exponent_normalizer/evidence/main.py
```

It checks the full affine identity for k=2,...,12, s=0,...,8 and
r=0,...,12, with native multipliers three and five and both forcing
signs. Complete bounded positive macro lists check literal closure,
denominator transport and block rank. These finite checks support the
universal algebraic proof; they do not replace it.

The source words in `assets/rotation_guards.json` are explicit primitive
rational cycles. Their positive minima, totals, full gcds, both source
prime conditions and changed target conductors are recomputed. All
one-position changes, all two-position changes, and the stated
three-position repair are checked at their complete finite scopes.
The unbounded two-change obstruction at prime 71 is proved in the
linked research argument using quadratic residues.

The replay also checks the odd carry recurrence on residue-zero paired
twos, its exact height bounds, ordinary open-path adaptive repairs, the
failure of unmodified minimal-target seam closure, and the native
integer control cycles. None is an ordinary nontrivial 3x+1 countercycle.

The two-choice target counts use an exact residue dynamic program over
the complete source gcd, checking that each row counts all 2^i choices.
It verifies the closing counts, minimum edit counts and explicit literal
witnesses at moduli 91 and 497. These counts retain all prime powers;
they provide no nonvanishing theorem for an unbounded ordinary conductor.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|The research argument]]
states the residual coverage and the first-test outcomes. No independent
verification tier is inferred from this author evidence.
