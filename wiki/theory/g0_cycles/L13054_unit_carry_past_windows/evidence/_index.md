---
name: theory/g0_cycles/L13054_unit_carry_past_windows/evidence
desc: "Exact finite height classes, complete inverse graphs, literal ordinary windows, and native controls for the unit-carry theorem."
tags: []
sources: []
created: 2026-10-30T03:34:19Z
updated: 2026-10-30T03:34:19Z
---

# theory/g0_cycles/L13054_unit_carry_past_windows/evidence

[[theory/g0_cycles/L13054_unit_carry_past_windows/_index|..]]

[[theory/g0_cycles/L13054_unit_carry_past_windows/evidence/main.py|main.py]]: ...

***

The [owning proof](../_proof.md) supplies the infinite construction and
its connection to the finite source-height filter. This entry point checks
the following exact domains, not an all-height cycle exclusion:

- Every paired after-one past word through length 14 and every ordered
  pair at each length: 41000 pairs in all. The length-14 domain has 148
  words, 21904 ordered pairs, 17345 height classes and minimum height 777.
  Ordinary image residues and inverse-carry polynomials are separately
  composed. The entire height progression and the other final ternary
  digits are tested. A whole-fragment predicate checks the language
  generator on every binary word through length ten.
- Complete inverse graphs at heights $1,5,\ldots,125$, and separate
  comparisons at $237,773,777,993$. Every graph has no zero-debt boundary
  and is acyclic. A numerical guard is an error, not a discarded edge.
  Only the four smallest heights are needed with the length-14 domain
  for the stated below-777 source filter.
- Twenty explicit common-history windows, with $n=1,\ldots,4$ and
  $j\in\{1,2,3,6,12\}$, and 34 mixed-history windows selected by the
  exact least-height ordering through depth eight. Both full pasts and
  futures are replayed on positive odd integers with exact valuations.
  The named witness has $h=17$, $X=353$, $Y=46268417$ and first
  antecedent 417.
- The eight signed, multiplier and base controls named in the proof,
  using their own literal recurrences and carry equations.

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13054_unit_carry_past_windows/evidence/main.py
```

Python's standard library and the repository `tools` package are the only
dependencies. Both the default and `--quick` modes run the full domain.
Runtime is about a second on a typical development machine. All inputs
are generated from their exact definitions in `util/unit_pasts.py`.
Disposable products go to ignored `output/`; they are never read as
verification inputs. Every failed obligation exits nonzero under normal
and optimized Python. The check is author evidence, not independent review.
