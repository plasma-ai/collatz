---
name: theory/g0_cycles/L1116_repeated_prefix_overflow
desc: "Opposite extensions of one long parity prefix force a canonical factor above the height window, uniformly for a structured three-block family."
tags: []
sources: []
id: L1116
statement: |
  For a binary prefix u of length ell, the canonical starting
  residues of u0 and u1 modulo 2^(ell+1) differ by exactly 2^ell.
  Thus if a cyclic 3x+1 word contains both proper factors u0 and u1
  and 2^ell>=B, one of them has canonical residue at least B and
  the word cannot represent a positive integer cycle below B.
  For every r>=3 let h be minimal with 2^(r+h)>3^r, V=1^r0^h,
  w=V^3 0, N=3(r+h)+1, K=3r, D=2^N-3^K and
  B=floor(2^(N-K)(3^K-2^K)/D)+1. The factors V^2 1 and V^2 0
  are proper, occur at positions 0 and r+h, and 2^(2(r+h))>B.
  Consequently this entire primitive three-block family has an
  explicit overflowing proper-factor certificate and is nonintegral.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1116_repeated_prefix_overflow

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1116_repeated_prefix_overflow/_proof|_proof]]: Opposite extensions of one long parity prefix force a canonical factor above the height window, uniformly for a structured three-block family.

[[theory/g0_cycles/L1116_repeated_prefix_overflow/evidence/_index|evidence/]]: Constructs five symbolic proper-factor certificates, checks every rotation pair of the seven (46,29) words, and verifies that the overlap criterion excludes none of six literal controls.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
Lean warrant. The proof is in [_proof.md](_proof.md).

**Conventions.** The canonical residue of a word v of length n and
weight k is \([-\rho(v)3^{-k}]_{2^n}\), in \([0,2^n)\).
The cycle height bound B is strict. A proper factor has length below N.
The certificate chooses the larger-residue extension, rather than
enumerating individual full-conductor divisibility failures.

The construction is a uniform result for the stated family, not for
arbitrary three-block words or arbitrary block counts. The
[[research/g0_cycles/phase_sensitive_cycle_counting/run_factors|factor
argument records why separate real-density and run-minimum tests miss it]].

## Evidence

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1116_repeated_prefix_overflow/evidence/main.py
```

Run from the repository root. The checker constructs the symbolic factor
at r=3,4,8,16,32, verifies its exact residue and height comparison,
checks every pair of rotations of the seven full-denominator (46,29)
words, and preserves six literal control cycles. Runtime is seconds.

## Roadmap

The family certificate is complete at author standing. The seven named
(46,29) words have maximal repeated-prefix lengths 9,10,9,8,9,10,10;
these are all too short for their global B=5174657. Additional word
structure or a justified sharper height estimate is needed for a
uniform exclusion. The prefix identity alone supplies neither.
