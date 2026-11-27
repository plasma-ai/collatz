---
name: research/g0_cycles/shared_integer_values/balanced_returns/evidence
desc: >-
  Exact replay of legal returns, bounded stabilized orbits, prime-power controls and complete rational height windows.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:04:44Z
---

# research/g0_cycles/shared_integer_values/balanced_returns/evidence

[[research/g0_cycles/shared_integer_values/balanced_returns/_index|..]]

[[research/g0_cycles/shared_integer_values/balanced_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/balanced_returns/evidence/main.py
```

The run takes a few seconds, uses integers and Fraction with the
repository's python-flint and SymPy dependencies, and writes no
files. There is no reduced mode. Every failed obligation exits
nonzero, including with Python assertions disabled. The shared
Checker harness reports each finite check. No computation here
awards an independent tier or proves a uniform strict supplier.

`assets/witnesses.json` holds the two exact returned words, balanced
labels, complete odometers and ordered batched legal schedules,
with their expected source ranges and resultant cores. The words
and schedules come from exhaustive scalar componentwise return
searches; acceptance rests on fresh replay of the witness, not on
the discovery process. All simultaneous identities and every
intermediate legal firing are checked. SymPy recomputes the key
resultants independently of the FLINT calculation. The physical
denominator clearings are separately recomputed with their full
forcing, numerator and norm scale.

The six principal words, surplus-nineteen word and signed, offset
and multiplier-five controls are read by relative path from
`research/g0_cycles/shared_integer_values/cyclic_norms/evidence/assets/witnesses.json`.
They are exact retained inputs, not a search-result summary. The
checker reconstructs the first 200 stabilized states, stopping at
repetition if earlier. It proves only the first three principal
orbits complete. The remaining gcds are prefix upper bounds on
the full anchored gcd. The surplus source and its offset-125
clearing run to repetition within 110 states. At every step the
integer odometer and whole true divisor are checked.

The complete componentwise selectors test seven specified sources
for x'=x-u and x'=(x-s)/r with r=2,3. Scalar seeds exhaust the
full finite intervals described in the examples, and each return
is rebuilt as one closed literal source. This is not a universal
classification of source changes or firing reachability.

The height-window checker enumerates every odd a coprime to five
in [1,3397] and [1,2772], respectively 1359 and 1109 seeds. It
follows (3a+5)/2^v_2(3a+5), accepting only primitive length-seventeen
returns with total exponent 27 wholly within the window. There are
two cycles in the larger window and none in the smaller. This
complete finite domain, together with the reduction in L2498,
certifies that exact rational counterexample.

Other checks expose the maximum-phase normalization failure, the
three-swap and stable-literal size failures, the nearest-halving
boundary table, the exact additive norm identity, all nineteen
five-adic norm valuations, and physical derivative forcing. The
canonical zero representatives are constructed on all six count
pairs and tested for their integer quotient and fixed-state
identity. These finite checks support, but do not replace, the
separate algebraic proofs of L2494-L2497 and L2505.
