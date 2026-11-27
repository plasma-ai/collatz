---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/evidence
title: Exact evidence for spans and native prices
desc: "Portable integer and polynomial replays with full finite ranges, explicit quick scope and no cofinal assertion."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Exact evidence for spans and native prices

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/evidence/main.py
```

The default run reconstructs all declared finite certificates, including
the order-32 complete polynomial lift. It uses Python integers, exact
rational arithmetic and the pinned python-flint package, with one FLINT
thread. It writes no files. The largest reconstruction needs a few minutes
and less than three GiB in the retained test. A nonzero exit is a failure.
Checks use explicit exceptions and the shared Checker; optimization does
not disable them. Printed logarithms are descriptive, never decisions.

`--quick` omits the order-32 polynomial reconstruction and both ninety-chart extensions, uses only the first
periodic lower-bound witness, reduces complete local enumeration to orders
two and three, support enumeration to orders two through four, and ordinary
span sampling to Thue--Morse order six and period-ten order nine. It still
checks the order-32 ordinary vectors, all small counterexamples and all
other retained compact image certificates. A quick pass does not certify
the omitted full ranges.

The exact assets contain literal binary words, exponent matrices, primitive
and specified-odd vectors, rational spanning families, selected pivots,
complete divided scalar data, polynomial common factors, Bezout coefficients,
small expanded polynomial lifts, and modular dual witnesses. Large lifts
are represented by their complete adjugate expressions, whose every
coordinate and quotient is reconstructed. The split wide-basis assets are
one mathematical family; neither half alone is claimed to span.

The full finite ranges are:

- Four periodic folded-kernel lower bounds at gap lengths 300,360,420,480,
  and the full one-bit repaired span at 300.
- Strict cutoff-two complete polynomial images for every local word at
  orders 2,3,4,5 (6,48,384,3072 inputs).
- All-prime rank-defect support for every strict local word through order
  six; 2000 seeded proposals at each order 7 through 10, retaining
  1518,1514,1499,1549 strict words respectively.
- Paid ordinary spans at all strict cutoffs of Thue--Morse orders
  6,12,18,24 and period 1010010101 orders 9,18,24.
- The prime-thirteen cutoff-three obstruction and both shifted repairs;
  all 35 minors of the single-pivot obstruction and its complete repair.
- Primitive unpaid narrow generators at Thue--Morse orders 32,36,48;
  the same-anchor wide paid span and complete image at order 32.
- The seven compact image families listed in L11445; the native order-32
  image; the two ninety-chart scalar families; every stored jet dual; six literal parity words; signed-three
  and positive-five cycles; exact mixed-block finite realizers.

The checks certify finite constructions and counterexamples at author
standing. They certify no cofinal prime-support, multiplicity, odd-height,
span, acquisition or whole-orbit assertion. The proofs and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/remaining_gap|remaining obligations]] state those limits.
