---
name: theory/g0_cycles/L2116_macro_context_rigidity/evidence
desc: "Exact exponential constants, local numerator identities, finite domain injectivity, and a changed-forcing replacement control."
tags: []
sources: []
created: 2026-10-26T15:56:48Z
updated: 2026-10-26T15:56:48Z
---

# theory/g0_cycles/L2116_macro_context_rigidity/evidence

[[theory/g0_cycles/L2116_macro_context_rigidity/_index|..]]

[[theory/g0_cycles/L2116_macro_context_rigidity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2116_macro_context_rigidity/evidence/main.py
```

The script checks the universal tail's exact base and induction constants
and both coordinates' disjoint ordinary domains. For each coordinate it
enumerates every binary word of lengths one through eight, checks the
coefficient bound, and checks distinct offsets within each equal-count
class. Every pair of different equal-count words of length six is then
placed between fixed prefix and suffix contexts to test equation (6).

A separate primitive word uses Thue-Morse run prefixes of lengths 100
and 90 over {12,13} and {14,15}, separated by one run of length 17.
Its physical weight is 28012. Clearing its whole conductor, rather than
asserting unit integrality, makes both its source and a single adjacent
swap ordinary positive cycles. The program checks all their macro
boundaries. This control detects omission of the fixed forcing bound.

The associated research repair is also tested on B-runs (12,13,14,17).
After clearing the reduced denominator, all its boundaries are ordinary.
The program checks every nonempty subset of its four disjoint AB-to-BA
swaps. Only the full subset preserves ordinary closure, and it merely
rotates the source. The reduced congruence is modulo seven, with weights
(4,2,4,4). This is explicitly a different-forcing control, not an
ordinary unit source or a counterexample to the main theorem.

The standard-library program uses tools.Checker and writes no files. The
finite tests support the algebra; they do not establish word injectivity
or the tail for all counts without the proof, and do not verify L328.
