---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence
desc: "Exact full-source segment and rectangle coverage, matched congruences, bounded integer return trees, and native forcing controls."
created: 2026-10-28T21:41:38Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/main.py
~~~

The entry point uses standard-library integer and rational arithmetic and
the repository's explicit-check harness. It writes no output files and has
no reduced mode. A full run takes a few minutes. The same obligations run
under Python optimization.

The checks cover the following mathematical obligations.

- **L8695:** offset, half-sheet, and normalized successor identities on all
  1092 padding words of odd length 1, 3, or 5 over 0 through 3; the exact
  counterexample to full valuation invariance. The general identity is
  proved algebraically, not inferred from this finite sample.
- **L8696:** all fixed constants, the induction base and ratio, all six
  remaining cases, geometric/cancellation orientation on 99 expanded
  words, and three denominator-cleared controls. The published Rhin bound
  is an external mathematical input, not verified by this computation.
- **L8697:** both modular identity blocks, the exact valuation of the
  residual block, the nonzero logarithm determinant, and every internal
  slope in the three fixed blocks on both sheets. Irrational-rotation
  density supplies the infinite sequence in the proof.
- **L8698:** every proper segment of nine native integer cycles and all
  136 segments of the ordinary 27-to-593 transient. The divisibility
  consumer has its separate algebraic proof.
- **L8699:** the complete 179-return word, actual matching, closure,
  distinctness, minimum, valuation, cyclic square-freeness, and all 31862
  proper return-anchor segments. The internal physical certificate and
  the full-forcing denominator-cleared control are checked separately.
- **L8700:** the complete offset-five cycle through 187, its literal unit
  normalization through $187/5$, and all 272 proper physical segments.
- **L8701:** all 5,990,256 proper physical segments of the complete
  2448-state matched counterexample, with closure, distinctness, minimum,
  exact missing-43 valuation, and a lower bound of six fifths on every
  ratio. The minimizing segment is checked separately. The successful
  179-return and 1147-return order-two fixtures remain calibration cases.
- **Coupled repair:** the four actual cuts 252, 282, 308 and 1532 of
  the same counterexample, their contents 1, 5, 1 and 7, their nonzero
  strict sum, and its integral full-forcing clearing. This proves one
  witness, not a uniform supplier of cuts.
- **L8702 and its calibration:** parity refinements over all 5,990,256
  proper segments, with 17 strict parity and 58684 stripped-core
  certificates. All 748476 opposite-pair rectangles are checked: 498075
  vanish, and the minimum nonzero magnitude is between 18.554 and 18.555.
  The minimizing cuts 232,323,1456,1547 have contents 1,5,1,13 and
  satisfy the exact actual matching, incoming exponent conditions,
  strict modulus-780 certificate and full-forcing clearing. The fixed-path
  zero and local congruence-only zeros are checked. L2187's denominator
  bound places this rational calibration in its detector branch.
- **L8703 and L8704:** the helper `util/ordinary_returns.py` reconstructs
  every prefix through depth eight with an initial integer at most
  14273775859645982903, directly solving the full composite congruence
  by CRT. It covers 70111 nodes and 4622853 extensions and reproduces
  all eight stated global finite-depth minima. A separate parameter
  traversal covers the 26 incoming/minimum residue classes through
  depth four below the attained bound 6718442632655, retaining every
  prefix minimum inequality. It covers 2505 nodes and 112987 extensions.
  Neither traversal uses an arbitrary padding or resource cutoff.
  Every attaining word and the increasing four-return unit prefix are
  replayed on both physical sheets, including their intermediate values.
- **Forcing calibration:** all legal canonical vertices with
  $0<n\leq10000c$, odd $1\leq c\leq1000$ coprime to three,
  are enumerated by their exact residue classes. The 6497389 vertices
  have exactly the three stated primitive-forcing odd-period cycles
  lying wholly within the bound. Their full physical rows survive.
  This is a bounded graph result, with no assertion outside its height.
- **Repair limits:** the symbolic 485 chart edge, its actual failed
  complementary join on $H$, the nine stated failed $E_b$ boundary joins,
  and two successful joins as orientation controls.
- **Repetition calibrations:** the complete `repetition_poor_calibration`
  fixture, its missing-43 valuation and physical range, and every proper
  cyclic gapped repetition, including lengths beyond half the padding
  word. The largest virtual half exponent sum is 13. The complete
  modified $H$ word starting with paddings 2,3,4,3 has the stated
  projected-offset content factor 4235 and an actual strict segment.

The native controls are $3x-1$ through 5 and 17, $5x+1$ through 13
and 17, offset-five through 19, 23 and 187, and offset-59 through 133
and 217. Every calculation retains its full literal forcing.
Their 400 proper normalized segments are even, and all 3404 cyclic
partitions with two, three or four cuts have sums divisible by four.

All finite checks pass at author standing. There is no independent
verification record or proof of L526. The mathematical bridge from finite
constants to each infinite statement is in its proof page. The rational
matching supplier is refuted; a replacement ordinary-source supplier is
not a checked conclusion. In particular L8705, the all-depth minimum
survival exclusion, is open; the finite tables neither prove it nor
classify all positive unit cycle grammars.

`assets/README.md` describes the files in `assets/`.
