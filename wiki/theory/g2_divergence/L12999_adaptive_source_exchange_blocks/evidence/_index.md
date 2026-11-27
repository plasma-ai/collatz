---
name: theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence
title: "Exact evidence"
desc: "Primitive-row replays separate from discovery check three complete schedules, alongside regenerated finite comparisons of fixed and adaptive auxiliary conventions."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Exact evidence

[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/_index|..]]

[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/main.py|main.py]]: ...

***

`assets/` contains three exact finite inputs: the originals, cuts,
ratios, primitive triples, prices and leadings for the schedules in L12999.
They were obtained by finite arithmetic search and are checked from
scratch by `util/replay.py`, which reconstructs the actual ordinary
prefix and primitive transported rows. No cached pass result is read.

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/main.py
```

Default coverage: all three complete witnesses; the five-carrier support
comparison; all declared two-edge continuations from the remainder37
prefix; and the native-reset slices described in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/adaptive_native_blocks|the adaptive-block investigation]].
The latter reuse the retained exact L12992 ratio-bank helper and the
L12996 recovery-prefix inputs by repository-relative paths. The complete
bank method and its continued-fraction reduction are documented in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/price_constraints|the price constraints]].

Expected runtime is a few minutes using the Python standard library and
the repository Checker. `--quick` replays all three complete witnesses
only; it makes no absence-census claim. Generated JSON and logs go to
ignored `output/`. All mathematical failures remain failures under
Python-O. No computation here establishes infinite H2 acquisition.

The support checker removes powers of actual available primes by gcd;
it does not assume that a candidate's prime factors are available. The
primitive-row replay independently calculates Jstar rather than using
the discovery bank's price. Every terminal body is checked at the actual
declared next cut, including145 or149.
