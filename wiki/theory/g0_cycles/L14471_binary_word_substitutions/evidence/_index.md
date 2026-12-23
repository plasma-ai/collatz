---
name: theory/g0_cycles/L14471_binary_word_substitutions/evidence
desc: |
  Exact substitution identities, all compositions at length
  ten and sum sixteen, and binary source gcds compared with
  explicit nonbinary targets through length 23.
tags: []
sources: []
created: 2026-12-23T04:47:12Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14471_binary_word_substitutions/evidence

[[theory/g0_cycles/L14471_binary_word_substitutions/_index|..]]

[[theory/g0_cycles/L14471_binary_word_substitutions/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14471_binary_word_substitutions/evidence/main.py
~~~

Both modes use the same exact integer arithmetic and take a few
seconds. The optional --quick flag retains the complete census.
The program checks seven block substitutions, enumerates all
compositions at $(10,16)$, tests every binary class for a slope
fixing one there and compares the source and target gcd sets
through length $23$. The file assets/targets.txt contains the
$297$ target words as space-separated exponents. No search
heuristic enters the verification. The [proof](../_proof.md)
covers arbitrary concatenations and the reduction by rotations.
