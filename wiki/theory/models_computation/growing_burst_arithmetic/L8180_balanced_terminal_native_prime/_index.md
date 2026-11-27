---
name: theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime
title: "L8180: Cofinal native-prime nonvanishing on balanced burst tapes"
desc: "Cofinal native-prime nonvanishing on balanced burst tapes."
tags: []
sources: []
id: "L8180"
statement: "Let an infinite complete-burst tape of one positive integer have e_i=1 and consecutive odd-run pairs (2,3) or (3,2). Put epsilon_j=1 for (2,3), zero for (3,2), lambda=128/243, and E(z)=sum epsilon_j z^j. For integers n>=2, 1<=t<n, let P in Z[z] have degree at most n, Q=trunc_{<=n}(PE), and [z^{n+h}]PE=0 for 1<=h<=t. If [z^n]Q is a unit modulo 3, the primitive affine output of A=-3105*2^{k_0-2}P(lambda), B=-918P(lambda)-115Q(lambda) satisfies 27|a and 3 does not divide c, so aV+c is nonzero at every integer V. Such integer P exist at cofinally many common n, simultaneously for every 1<=t<n. No useful height bound or arbitrary-conductor extension is asserted."
status: "proved"
tier: 0
depends_on: ["L8176"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# L8180: Cofinal native-prime nonvanishing on balanced burst tapes

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime/_proof|_proof]]: Complete author argument with native source and height qualifications.

***

Let an infinite complete-burst tape of one positive integer have e_i=1 and consecutive odd-run pairs (2,3) or (3,2). Put epsilon_j=1 for (2,3), zero for (3,2), lambda=128/243, and E(z)=sum epsilon_j z^j. For integers n>=2, 1<=t<n, let P in Z[z] have degree at most n, Q=trunc_{<=n}(PE), and [z^{n+h}]PE=0 for 1<=h<=t. If [z^n]Q is a unit modulo 3, the primitive affine output of A=-3105*2^{k_0-2}P(lambda), B=-918P(lambda)-115Q(lambda) satisfies 27|a and 3 does not divide c, so aV+c is nonzero at every integer V. Such integer P exist at cofinally many common n, simultaneously for every 1<=t<n. No useful height bound or arbitrary-conductor extension is asserted.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. L8176 supplies the exact native normalization. The finite-field and
prescribed-residue arguments are derived in the proof; no reciprocal bound
or imported uniform Diophantine theorem is used.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/_index|shared exact evidence]] checks finite algebra,
all native guards of the retained witnesses, and the actual affine controls.
It supplies no infinite-orbit conclusion by enumeration. From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/evidence/main.py
```

## Roadmap

The stated proposition is proved at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image sketch]] records its operation and the
remaining paid-height input. This result does not prove L529.
