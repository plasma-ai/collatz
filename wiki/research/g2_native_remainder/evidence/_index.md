---
name: research/g2_native_remainder/evidence
title: Exact native remainder evidence
desc: Reproducible carry and clock constructions, complete ternary and inverse certificates, all-length inverse exhaustion, cyclic depth controls, and exact finite original-height tests.
tags: []
sources: []
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T07:12:50Z
---

# Exact native remainder evidence

[[research/g2_native_remainder/_index|..]]

[[research/g2_native_remainder/evidence/main.py|main.py]]: ...

[[research/g2_native_remainder/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_native_remainder/evidence/main.py
```

The default runs the full declared finite ranges. Allow a few minutes;
the eighteen-block budget and inverse-price searches dominate the work. `--quick`
reduces that range to fourteen blocks and the periodic guides to lengths
through four for 400 steps, leaving the exact witnesses and other legs
unchanged. The driver uses the shared `tools.Checker` and
`tools.evidence_parser`; Python integers and `fractions.Fraction` decide
all mathematical obligations. Floating-point fields in the height probe
are descriptive only and never decide acceptance. Python `-O` leaves
every obligation active. A failed obligation or exhausted required search
produces a nonzero exit. No private file, cached output, external package
beyond the repository environment, or network input is required.

## Checked clauses and scope

- **Actual clocks.** `util/native.py` replays both binary switches, both
  output quota clocks, and the 8,7,6 alternating return reset, including
  actual words, exact coefficients and intercepts. Three forty-block
  native inputs provide finite longer controls. The twelve-block search
  reconstructs the retained depth witness. Guarded congruence checks and
  `util/zero_dilation.py` replay the known recoding with its lookahead.
- **Whole integer futures.** `util/orbit_depth.py` detects the literal
  cycle and evaluates its periodic discounted-depth tail exactly before
  propagating backwards. The two inverse fixtures and the twelve-block
  remainder fixture in `main.py` carry their exact originals and expected
  full-future depths. A cycle-search cap is an error, not a positive verdict.
- **All-length inverse exhaustion.** `util/inverse.py` enumerates legal
  inverse branches under the proved remaining-odd height bound. For the
  two retained originals it exhausts odd budget 46, with no cap reached,
  checking 78212 and 77787 states. This is exhaustive in native length
  within that odd budget, not in every odd budget.
- **Rational and word controls.** `util/rational.py` reconstructs both
  rational cycles of period 1242, including their denominator and odd
  count. `util/word_controls.py` checks the first forty chunks of the
  opposite-horn word construction. Its infinite conclusion rests on the
  analytic inequality in the failure page, not this truncation. Neither
  leg asserts an infinite positive ordinary input with those words.
- **Record payment and arbitrary height clocks.** `util/banks.py`
  replays record-product identities and the eleven coupled-height
  transitions available on source 27, the full bank of originals 1
  through 26, the exact 33-odd time-price failure, finite last exits,
  and the sign and multiplier controls. All quoted lifetime bounds and
  pd values include exact periodic tails.
- **Zero-event comparison.** `util/zero_dilation.py` checks the explicit
  word dilation and 171 deterministic finite pairs of zero schedules at
  116240 native positions, at rational slopes from $1/2$ through 2 and
  nonintegral offsets. The full-future theorem has an analytic proof;
  these tests check rounding and compressed-clock edge cases.
- **HB cylinders.** `util/height_budget.py` constructs all $2^N$ least
  positive native representatives at every $2\le N\le18$: 524284 in
  total. Every zero event shared below the paid precision is compared by
  the exact inequality $2^{2|7V-6U|}\le r^7$. Each depth's coverage is
  checked, and the largest-ratio witness is pinned. Larger positive
  lifts are covered only through the congruence reduction stated in
  L9136. There is no finite-to-infinite conclusion without proving HB
  at every length.
- **Periodic HB search.** `util/periodic_budget.py` uses all 510 words of
  lengths 1 through 8, following each rational remainder for 2000 native
  steps. The lower bound $(2^L-|a|)/b$ for the least positive representative
  of a negative rational $a/b$ screens safe candidates. It computes
  12861 exact positive lifts in the full range. Any apparent failure is
  reconstructed and replayed as one ordinary integer with enough native
  lookahead before it can be reported. No asymptotic fact about these
  rational trajectories follows from the search.
- **Paid count and carry.** `util/paid_carry.py` replays the exact literal
  seven-step recurrence, first-switch divisibility price, positive-carry
  lower bound and original-paid comparison on all 32764 binary prefixes
  of lengths 2 through 14, including 32725 post-switch price checks. It
  reconstructs the compact-carry and zero-lift counterexamples, the entire
  ordinary orbit of 4, and the negative-forcing count-cone control.
  No sign theorem for the count deficit is inferred from these cases.
- **Ternary phase certificate.** `util/recoding_pullback.py` generates
  every phase through time 20 for each of three recodings and eight next
  three-symbol words. It checks the negative-slope crossing bound, all
  35 nonidentity valuation rows, the single identity, and the homogeneous
  bound excluding later times. It compares the exact table with
  `assets/ternary_clock_rows.json`, and replays 3584 comparisons on finite
  guarded ordinary sources. The universal valuation conclusion rests on
  the proved one-predecessor reduction in L9137, not on that sampling.
- **Changed inverse words.** `util/recoding_inverse.py` regenerates all
  eight rational coefficient paths in `assets/greedy_inverse_paths.json`,
  checking every strict valuation and terminal residue. This is the
  complete symbolic certificate for L9140. It also performs 30723 checks
  of the local changed-word identities on all guarded histories of lengths
  2 through 10. The driver reconstructs the literal 45-letter merger.
- **All-bridge price repairs.** The same module and `util/inverse.py`
  replay all 24 cases in `assets/inverse_fixed_budget_cases.json` and all
  21 cases in `assets/inverse_price_cases.json`. The assets state each
  history, original, endpoint, strict ceiling, budget and exact result.
  A hit is replayed as an ordinary word; an exhaustion is accepted only
  after the complete height-pruned inverse tree closes, with the expected
  state count. Reaching a cap is a failed obligation. This proves only
  the declared finite-budget assertions, not a universal inverse barrier.
- **Targeted HB witnesses.** `assets/targeted_hb_cases.json` contains
  544 exact ordinary sources and words. The first 512 came from selected
  low-one output prefixes through length 20 and exact minimum-source
  completions, reaching length 45. The last 32 came from a non-exhaustive
  width-32768 beam through length 28 and such completions, reaching 65.
  `util/targeted_budget.py` and `util/retained_states.py` replay every
  source and compare all zero events within its paid precision. They also
  check the modular minimizer against direct enumeration for every prefix
  and completion length through seven. The retained witnesses give no
  exhaustive coverage of the longer ranges.

## Targeted discovery and exact inputs

The accepted assets are mathematical inputs, not cached success output.
The default driver reconstructs the complete inverse certificates and price
searches, and independently replays every targeted HB witness. No result
depends on a scratch log or on a discovery process remaining alive.

For $M=128^N$, define $b_j=128^j243^{-j-1}\pmod M$. The least native
source is the representative of

$$
r\equiv-172\sum_{j<N}b_j+36\sum_{j<N}s_jb_j\pmod M.
$$

After fixing a prefix, split the free-bit weights into two halves, enumerate
their subset sums, and sort one half. For each sum in the other half, its
cyclic successor to the negative fixed total yields the smallest nonnegative
residue for that sum. Taking the minimum gives the exact least source over
all completions. The binary source residues are nonzero, so this is also the
least positive one. This arithmetic minimization, rather than a floating
score, determines each accepted source.

`produce.py` optionally regenerates proposed inputs in a caller-selected
disposable output path. Its `prefixes` mode scores all prefixes through
`--depth 20 --keep 512`; its `beam` mode accepts
`--depth 28 --width 32768 --keep 32`. Its `extend` mode takes the resulting
file via `--candidates`, fixes each selected prefix, and applies the exact
minimum completion. Scores and beam choices are heuristic and never evidence
of an infinite original. Its `count-beam` mode retains the exploratory search
for negative count deficit; no nonnegativity theorem depends on that search.
Run discovery with an explicit memory and process limit appropriate to the
host. The default evidence does not rerun a beam.

## Mathematical owners and standing

The record estimate
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133]],
zero-event consumer
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_index|L9134]],
and actual variable-clock construction
[[theory/g2_divergence/native_remainder/L9135_paid_variable_clocks/_index|L9135]]
have author-recorded analytic proofs. This evidence checks finite cases
and retained counterexamples; it does not independently verify those
proofs. The original-height claim
[[theory/g2_divergence/native_remainder/L9136_original_height_zero_budget/_index|L9136]]
is open. L9137 and L9140 have complete symbolic finite certificates;
L9138 and L9139 have author analytic proofs of the paid carry and the
conditional count consumer. Their statements and proof pages are linked
from the [[theory/g2_divergence/native_remainder/_index|native remainder chapter]].
None proves a binary count supplier or arbitrary-H2 transport.
The exact witnesses and negative results are explained in the
[[research/g2_native_remainder/failures|failure log]], and the
[[research/g2_native_remainder/_index|research sketch]] states the remaining
connection to arbitrary H2. No claim gains an independent tier from this run.
