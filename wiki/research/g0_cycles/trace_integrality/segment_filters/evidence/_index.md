---
name: research/g0_cycles/trace_integrality/segment_filters/evidence
desc: "Exact replay of centered substitution, full-D signed filters, complete positive-cone failures and scoped balance counterexamples."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# research/g0_cycles/trace_integrality/segment_filters/evidence

[[research/g0_cycles/trace_integrality/segment_filters/_index|..]]

[[research/g0_cycles/trace_integrality/segment_filters/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

The default executes all sixteen checking modules sequentially. Allow
five minutes and four GiB. Dependencies are Python, SymPy and the
repository tools. All arithmetic is exact integer or rational, inputs are
fixed words or the explicitly stated finite domains in the helpers, and
no external source file or private input is read. The shared Checker and
explicit failure guards remain active under optimized Python. Generated
JSON is rebuilt in ignored output/ during the same run before any summary
check consumes it. No cached success is accepted.

* `segment_checks.py` checks the three exact counterexamples, every
  displayed uniform-core coefficient inequality and twelve fixed uniform
  plus thirty mixed integer-source fixtures. It checks full polynomial
  support; the written uniform proof covers all periods and singular modes.
* `offsets.py` tests seven specified slopes at ten fixed sources, including
  minus and five-map controls. Every positive integer-offset start in its
  declared maximum interval is checked; the entry point fails if the
  implementation's safety cap truncates any interval.
* `backgrounds.py` tests eleven positive fixtures from the four stated
  mechanical backgrounds and the cores 2,22,3, with every one-unit
  exponent transfer in each core class. `background_support.py` factors
  all twelve background defects and checks the exact constant-term test.
* `scalar_absorption.py` exhausts the five-center smooth-ratio class on
  the genuine E=5 and E=25 fixtures: 94 and 10655 distinct starts plus
  all six and 125970 proper-period words, respectively. No maximum bound
  is imposed on those proper-period targets.
* `tail_pair.py` checks the symbolic composite, every rank coefficient,
  and all forcing/cofactor and literal rows on twenty-two fixed fixtures,
  including E=725, coprime counts and an odd count gcd greater than one.
* `local_filters.py` exhausts arbitrary-tail degrees 2 through 8 at
  heights {0,1}, and degrees 4 through 7 at heights {0,1,2}, with a
  tail-two/three control. `three_tail_local.py` allows all non-five
  denominators on tails 2,3,4, for degrees 2 through 11 at heights
  {0,1} and degrees 4 through 8 at heights {0,1,2}. These are bounded
  window tests, not exclusions of arbitrary polynomials.
* `source_filters.py` rebuilds all 70 and 1306 legal two-height cases,
  recovers two and eighteen admitted descents, and checks every unique
  full quotient and actual cofactor row. Every one passes the full-D
  certificate; all eighteen E=25 filters need the full-D unit prime 83.
* `two_tail_maps.py` exhausts 350,1260,4620,17160 block pairs at each
  of the two stated source lower bounds. `virtual_binomial.py` checks
  the symbolic three-tail identity, every virtual source row, all legal
  binomial shifts on twelve fixed primitive sources, actual admission
  and original rank. It does not replace source derivation by mode tests.
* `positive_supports.py` checks every support of sizes two through four
  up to rotation on four fixed sources, with no coefficient bound.
  `positive_cone.py` exhausts all positive supports and coefficients on
  the three sources named in the mathematical table, using L2668's union
  law and exact regularity. It checks actual admission independently of
  the sufficient certificate. Every union-derived signed word also has
  actual admission and rank checked; the two successful K=34 words have
  all full-vector identities replayed. It does not exhaust arbitrary
  signed words outside that union family.

* `balance_limits.py` checks every same-cell mechanical projection of
  the six specified sources, bounded-spread examples and the n=4,16,64
  no-adjacent-one family. It exhausts the 201-word balanced-neighborhood
  repair at K=30: ten integral strict targets, none with a full-safe
  virtual filter. Decimal logarithms are diagnostics, not certificates.
* `signed_profiles.py` reconstructs the complete K=30 source and virtual
  identities, factors the full bad inverse denominator, proves the
  lifted-root and unit-factor inputs, and compares the full coefficient
  signature with both polynomial congruences on all 1024 legal boundary
  profiles. It reconstructs all seven strict targets, every full filter,
  cofactor and literal row, and excludes every zero-union representation.
  The two-change word and its exact sparse polynomial identity determine
  the displayed witness without any saved coefficients.
* `profile_controls.py` exhausts the stated fixed-radius prefix profiles
  of the actual minus, negative and five-map cycles. It also reconstructs
  the (306,485) rational balance counterexample, checks every row and all
  306 mechanical intercepts, and proves B<11/10 with exact rational
  inequalities. The written no-adjacent-one family proof is uniform in n;
  the finite replay is not used to infer its infinite quantifier.

The signed K=34 witness word is printed in L2670's refutation and the
signed K=30 two-change witness is printed in L2672's proof. Their
coefficients are uniquely reconstructed by the full polynomial quotient,
so the retained word and source determine them without a saved output.
The K=26 period-13 target and both complete positive-cone failures are
likewise reconstructed from the exact fixed sources. These are author
replays, not independent verification. The infinite-family theorems have
written proofs; this program does not establish L526 or general ordinary
source coverage.
