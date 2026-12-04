---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/evidence
desc: "Exact finite checks of ordered identities, actual reset compatibility, logarithmic coordinates, carry products and signed cyclic controls."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/evidence

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/evidence/main.py
```

The entry point uses the standard library and repository evidence
harness. All obligations use exact integers or rational numbers and
survive Python optimization. Logarithmic scores are printed only as
descriptive floating-point values. The complete run takes a few
seconds, reconstructs all inputs, and writes disposable output to
the ignored `output/` directory. There is no reduced quick mode.

The checked scope is:

- The exact missing bank charge on the reset 13,20,10,5, using a
  rational encoding of the score at epsilon=1/100.
- Signed and positive binary packets for E=8,16,32,64,128,256,512,1024,
  with exact sums, prefix valuations and nondegeneracy certificates.
- The logarithm formula modulo 2^16 for odd M<=1023 and 0<=d<=128:
  66,048 pairs. Zero logarithm residues give only the stated
  lower bound on precision, not an exact higher valuation.
- The generic incompatible chain with increments 1,3 at bank one,
  and actual gap-one blocks from all 4096 starting states
  x=2^d M-1 with odd 1<=M<=511 and 1<=d<=16. Every block stops at
  a genuine larger even gap or repeated state; reaching the disclosed
  cap of 128 resets fails. The coverage is 4027 resets and maximum
  block length ten.
- Twenty positive integer fixtures: widths 4,8,16,32,64 in the
  constant, ramp, slowly increasing and alternating depth families.
  Every prescribed gap and depth is checked on the same finite orbit,
  including the diagonal relation between clocks and exponents.
- Twelve local high-resonance fixtures at d=2,3,4 and four period
  multiples, with integrality, exact gap one and next depth checked.
- Exact full complexities of the infinite ramp word at lengths
  16,32,64,128 and its explicit two-zero subfamilies. Later gaps
  have length at least n, so the finite prefix already contains
  every length-n factor of that infinite word.
- The reciprocal proof's three integer certificates, and both finite
  carry products on distinct prefixes from seeds 1,7,27,871.
- Positive 3x-1 cycles through five and seventeen, and the 5x+1
  cycle through one, with their signed tolls and the multiplier-five
  chart congruence.
- Twelve adapted Padé kernels, with exact ranks, primitive integer
  pairs, paid heights and infinite-tail valuation certificates, as
  specified in the [finite comparison](../pade_first_test.md).

The unrestricted-width construction has its own
[[theory/g1_tower/L3534_unrestricted_width_growth/evidence/_index|L3534 checker]].
None of these finite tests bounds an unsearched exponent or width,
proves a pointwise resonance average, or supplies an infinite H1
orbit from changing finite realizers.

`util/README.md` describes the files in `util/`.
