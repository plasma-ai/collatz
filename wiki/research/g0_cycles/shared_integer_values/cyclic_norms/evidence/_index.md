---
name: research/g0_cycles/shared_integer_values/cyclic_norms/evidence
desc: >-
  Deterministic exact replay of cyclic norms, pencil contents, counterexamples, literal controls and explicitly finite searches.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/cyclic_norms/evidence

[[research/g0_cycles/shared_integer_values/cyclic_norms/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py
```

The full replay takes a few minutes, uses integer and rational arithmetic
with SymPy, writes no files, and needs no private input. `--quick` keeps
all exact counterexamples and controls but omits the retained-source,
deterministic-sample and complete finite-factor sweeps. Failure exits
nonzero, including under optimized Python. The checker uses the shared
Checker harness; no bare assertions carry mathematical obligations.

`assets/witnesses.json` holds exact words, expected source data and
counterexample metrics. The six principal fixtures are the four-state
1114 word, 1^4 2^6, the unit normalization of the offset-five seventeen
cycle, the primitive thirty-six-state zero component, the fifteen-state
common-ramification example and the twenty-two-state different-root
example. The checker reconstructs all phase polynomials and resultants,
not a cached success record. Resultant pencils are interpolated from
their degree-plus-one values, checked coefficientwise for integrality
and compared with two further exact evaluations.

The other asset holds 210 distinct words discovered from small positive
offsets and normalized to unit forcing. The fixed list, rather than its
discovery search, is the checked domain. It is not an exhaustive catalogue
of cycles below any offset. The additional 500 samples use random seed
2522, lengths 3 through 36, and E equal to the first or second integer
above K log_2(3), computed without floating point. Positive compositions
are selected by cuts; repeated words and sources with a value at most
one are rejected. The checker requires all 500 accepted samples.

The complete factor test considers K=3,...,9 and
E from the first integer above K log_2(3) through the lesser of the
next integer and 2K-1. It enumerates every positive composition,
retains its strictly lexicographically least rotation only, and requires
all unit values to exceed one. There are exactly 1061 retained words.
For each it factors the added binomial over each of
F_5,F_7,F_11,F_13,F_17,F_19,F_23,F_29,F_31, giving 9549 checks.
All irreducible factors, including extension-field roots, are included.
The checks inspect zero spacing, both proved small-cover exclusions,
and the finite absence of a full foreign cover. The boundary word
(1,3) at prime seven has a full two-factor cover and is checked separately.

The torsion matrix check covers all noncoprime K=2,...,16 and
K<=E<=2K, exactly 71 count pairs, plus the primitive rank-thirty-six
zero witness. Adaptive zero slopes are constructed at every rotated
prefix of three named sources. The positive-height selector is checked
against direct enumeration in thirteen small cells and then exhausts
the two half-lists for (41,65), covering 5,509,980,288 admissible choices.
These checks test their stated finite claims; none supplies a uniform
strict cyclic norm estimate or independent proof tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
