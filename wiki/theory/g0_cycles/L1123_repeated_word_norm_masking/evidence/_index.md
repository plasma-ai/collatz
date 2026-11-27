---
name: theory/g0_cycles/L1123_repeated_word_norm_masking/evidence
desc: "Exact repeated-word arithmetic, monic integral relation and product-order checks for the norm obstruction."
tags: []
sources: []
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# theory/g0_cycles/L1123_repeated_word_norm_masking/evidence

[[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|..]]

[[theory/g0_cycles/L1123_repeated_word_norm_masking/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1123_repeated_word_norm_masking/evidence/main.py
```

The check takes seconds and uses the standard library, `python-flint` exact
rational polynomials and `tools.Checker`. Its full input is the explicit word
$(1,2,2)^5$. It recomputes the conductor and gcd, verifies every coefficient
of the monic relation is integral, substitutes the exact algebra element into
that relation, and checks the separate product-order divisibility and rational
orbit. No cached output or private input is needed. Failures exit nonzero
under optimized Python as well.

The computation verifies this instance. The proof's finite free overorder
argument supplies the conclusion about every additive representative and the
general sufficient condition; it is not inferred from a search.
