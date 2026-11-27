---
name: theory/g0_cycles/L1117_phase_pair_separation
desc: "Exact phase separation supplies local nonintegrality certificates, but two small primitive words defeat its unrestricted sufficiency."
tags: []
sources: []
id: L1117
statement: |
  Let w be a primitive binary word of length N>=2, let m>=3 be
  odd and f in {-1,1}, and put D=2^N-m^K, where K is its weight.
  Write rho_i for the signed affine numerator of the i-th rotation.
  If distinct rotations i,j agree on ell leading parities, then
  integrality of the periodic orbit implies
  abs(rho_i-rho_j)>=abs(D)*2^ell. Hence a strictly smaller nonzero
  difference certifies nonintegrality. All seven specified (46,29)
  common-displacement words have such a pair. The unrestricted
  assertion that every nonintegral positive primitive 3x+1 word has
  such a pair is false: at (8,5), 11110100 and 10111100 have minimum
  normalized pair differences 15/13 and 17/13 respectively.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1117_phase_pair_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1117_phase_pair_separation/_proof|_proof]]: Common parity prefixes force integer phase differences to be large dyadic multiples, with explicit certificates and small counterexamples to the converse.

[[theory/g0_cycles/L1117_phase_pair_separation/evidence/_index|evidence/]]: Checks exact phase-pair certificates on seven full-denominator words, six literal control cycles and the retained 106 small-cell words; verifies the two pair-only exceptions and their fixed-modulus auxiliaries.

***

**Standing.** Author-recorded proof and finite counterexamples, tier 0.
The proof and exact witnesses are in [_proof.md](_proof.md). No
independent review or Lean warrant is claimed.

The normalized pair difference is
\(\lvert\rho_i-\rho_j\rvert/(\lvert D\rvert2^{\ell_{ij}})\),
where \(\ell_{ij}<N\) is the maximal common prefix length of the two
rotations. The specified seven words are the 46-step parity words of
starts 75870, 76664, 76746, 77112, 77193, 77621 and 80595 under 3x+1.
They are primitive, have weight 29, and have displacement -1864.

This compares two actual rational phases, without a global height
estimate. Its integrality implication uses a nonzero difference of
two points of one integer orbit. It preserves both forcing signs and
the literal 5x+1 controls; the inequality is not by itself a sign
distinction or a uniform cycle exclusion.

## Evidence

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1117_phase_pair_separation/evidence/main.py
```

The checker constructs the seven words and all their pairs, checks
six literal controls, and reuses the retained 106 small-cell words
and coefficient vectors from
[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|L1113]].
It verifies every pair in each word and the fixed-modulus auxiliaries
for the two exceptions. It takes seconds and reads no cached output.

## Roadmap

The finite result repairs the global repeated-prefix test where its
height bound is too large. It also falsifies an unrestricted pair-only
supplier. A proof that every relevant word admits either this separator
or a fixed-modulus auxiliary is unknown. The
[[research/g0_cycles/phase_sensitive_cycle_counting/phase_pairs|phase-pair
argument states this remaining obligation and its tested scope]].
