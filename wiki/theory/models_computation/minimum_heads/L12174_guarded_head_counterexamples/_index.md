---
name: theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples
desc: "Two native profitable heads, including a high ternary zero-cell example."
tags: []
sources: []
id: L12174
statement: |
  For shortcut Collatz, every positive integer n with prefix 1101 and
  n=60 modulo 81 has the positive donor b=(64n-33)/81<n with literal head
  1111011100 into T^4(n). Every positive integer n with prefix
  111111101001100 and n=0 modulo 81 has the positive donor b=64n/81-1<n
  with literal head 111111011011000101101 into T^15(n). Both complete
  original prices are 64/81. The second input word has every prefix clock
  at least one but no profitable head with at most its own odd count.
  Its least admitted source and donor are 1820799 and 1438655.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:23:46Z
updated: 2026-10-29T12:42:19Z
---

# theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_proof|_proof]]: Complete head identities, positivity, native guards and an exhaustive finite absence check.

***

The first family shows that divisibility of the original source by 3 does
not make its later orbit inaccessible to profitable heads. The second
refutes a general high-ternary-zero-cell barrier even after word-determined
heads and prefix-clock dips have been removed. It is not a Z9 word and lies
outside the deep-window hypothesis of the H1 classification.

[[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_proof|The proof]]
retains both complete words, both guards, positivity and the full price.
The bounded zero-surplus absence is checked by a complete inverse enumeration;
its finite search bound is proved there.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/evidence/_index|The shared exact evidence]]
checks finite cases and the declared compiler comparisons; the mathematical
reduction remains part of the proof.

```sh
uv run --no-sync python wiki/research/minimum_source_descent/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/_index|The descent sketch]] retains the open
ordinary-source incidence and domain obligations.
