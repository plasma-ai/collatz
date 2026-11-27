---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence
title: "Actual-template evidence"
desc: "Exact ordinary witnesses, selector cross-checks, complete cycle tails and recurrence-prefix maxima for L8405 and L8406."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:26:18Z
---

# Actual-template evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/main.py|main.py]]: ...

***

The entry point uses exact integers and fractions with the shared
Checker. Its only input is the retained file assets/fixtures.json,
resolved relative to the script. There is no private-path, cached-output
or external-source input.

From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/main.py
~~~

The full default and the accepted quick flag have the same coverage.
Runtime is comfortably under a minute, with memory below 1 GiB.
No output file is written. Every failed obligation or exhausted finite
trajectory limit exits nonzero, including under optimized Python.

## Exact inputs and coverage

The fixtures are ordinary integers and exact clock witnesses obtained
by finite orbit exploration. Their discovery searches are not inputs.
The program regenerates each complete trajectory through first arrival
at 1, with an explicit limit whose exhaustion fails.

For selector enumeration, target clocks stop strictly before the first
original multiplier below one. Donor segments range over the complete
actual prefix through first arrival at 1. The separate cycle-tail check
extends the negative results on 4,13,27 to every later donor time at those
same target clocks; it makes no claim about targets after the first floor
failure.

- Eight strict self-template events on three sources are replayed,
  checking the target, positivity, every parity, the full original
  multiplier floor, strict gain, binary decrement and rational height bound.
- Three self-excluded cuts of source 31 are checked against the exact
  integer logarithm bound, while their persistent strict ancestor 27 is
  replayed at the full original price.
- Eight delayed witnesses on sources 31 and 67 are replayed with ratio
  8/9. First-inverse-crossing truncations retain every division and
  check the price interval and all forward prefix floors.
- The endpoint-valuation selector is evaluated on the eight declared
  complete trajectories. On 4,13,27,31,67, its entire map of maximizing
  successful endpoint pairs is compared with direct affine-carry
  enumeration of every odd-start actual suffix. The two computations
  use different integrality tests.
- On 4,13,27 the finite negative test is completed by checking every
  possible expanding word in the eventual 1,2 cycle. The written
  reduction below explains why the two words 1 and 101 suffice.
- The complete binary-prefix maxima for ancestors 27 and 59 are
  regenerated, including their maximizing phases, every first parity
  disagreement, the represented target cuts and both eventual phases.
- The powers-of-two counterfamily is replayed for h=1 through 6, including
  all h eligible suffixes, their exact larger inverse sources, and full
  original depth zero computed with the exact terminal cycle envelope.
- All selected positive successes satisfying the finite-cap hypothesis
  receive the rational lag check. Cousin residuals and the native positive
  3x-1 cycle check the stated control differences.

## Mathematical bridge and limitations

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds|The height proof]] carries the
all-source self-template horizon and eventual delay bounds.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence|The selector and recurrence proof]] carries the
universal criterion, the finite-set extraction, the all-parameter valuation
family and the reduction of complete convergent futures to two tail words.

All retained numerical sources converge. Their multiplier comparisons are
finite original prefix comparisons, not assertions of finite infinite
completion. The finite checks do not prove occurrence on a divergent
ordinary source, independent verification, a weaker keystone, or L528.
