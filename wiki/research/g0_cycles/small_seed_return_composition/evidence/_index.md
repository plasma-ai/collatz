---
name: research/g0_cycles/small_seed_return_composition/evidence
desc: "Exact paired-word affine identities, ordinary repetitions and resets, primitive rational closures and signed-map controls for L2903-L2904."
tags: []
sources: []
created: 2026-10-26T08:56:00Z
updated: 2026-10-26T09:02:55Z
---

# research/g0_cycles/small_seed_return_composition/evidence

[[research/g0_cycles/small_seed_return_composition/_index|..]]

[[research/g0_cycles/small_seed_return_composition/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/small_seed_return_composition/evidence/main.py
```

The driver uses only integer and rational arithmetic and the shared evidence
harness. The default run is the full declared check, with no reduced mode,
no optimizer, no network and no generated output files. It takes seconds
and less than 2 GiB. A nonzero exit signals failure, including under `-O`.

Coverage is the two complete paired words, every affine prefix, exact
ordinary lift representatives, k=1,2,16,64,128 repetitions at both the least
and next positive lift, and resets to t=17k+1 for those k. The rational cycles
use (k,l)=(1,14),(2,27),(3,42); all phases, dyadic parities, integral
differences, primitivity, conductor identities and denominator sizes are
checked. The modulus \(2^{241}-3^{152}\) is compared exactly against the
reset constant. Eight accepted positive, negative and alternate-map controls
are closed directly.

The universal repetition, CRT reset and unbounded primitive nonintegral
family are the written proofs of
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903]] and
[[theory/g0_cycles/L2904_bounded_height_rational_cycles/_index|L2904]].
Finite runs certify the declared inputs; they do not certify global integer
periodic coverage or independently verify those proofs.
