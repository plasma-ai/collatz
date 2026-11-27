---
name: theory/models_computation/pair_trace/L7812_carry_only_record_guard
desc: "A physical first record can have clock below one and a successful singleton guard far smaller than one residue volume."
tags: []
sources: []
id: L7812
statement: |
  For positive shortcut Collatz, the first value above386 on its orbit
  is 395, reached after27 steps with 17 odd inputs and parity word
  010101001011111010110111011. Its affine map is
  (3^17*n+3167899642)/2^27 and its clock is
  129140163/134217728<1. The full first-record physical guard for this
  word is [333347498/2428309,3167899642/5077565), intersected with
  n=386 modulo 134217728. It contains exactly one positive integer.
  Its interval length divided by 134217728 is
  89407647/24659793575170<1/100000.
  Thus restricting actual records to multiplicative-clock crossings,
  or replacing this singleton by its unrounded residue volume, is invalid.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7812_carry_only_record_guard

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7812_carry_only_record_guard/_proof|_proof]]: Proof of L7812 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

The complete parity guard and affine intercept are essential.
This finite counterexample does not exclude estimates with other explicitly
justified error terms or comparison constants.

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
