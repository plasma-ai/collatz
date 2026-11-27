---
name: theory/g0_cycles/L2543_local_block_numerator_range
desc: "The exact numerator range of a literal block bounds a single conductor-preserving edit; separated edits can cancel jointly outside that bound."
tags: []
sources: []
id: L2543
statement: |
  For a positive exponent block v of length h>=1 and total B>=h,
  let C(v)=sum_(j=0)^(h-1) 3^(h-1-j) 2^(v_0+...+v_(j-1)).
  Its exact minimum is 3^h-2^h and its exact maximum is
  3^(h-1)+2^(B-h+1)(3^(h-1)-2^(h-1)); distinct blocks
  with the same h,B have distinct C(v). If a source word w has
  length K, sum A and D=2^A-3^K, replacing one contiguous block
  at position i by a different block of the same length h and sum B
  changes its numerator by 2^S(i) 3^(K-i-h) Delta C.
  For any positive divisor G of |D|, a nonzero such change divisible
  by G requires G <= (2^(B-h+1)-2)(3^(h-1)-2^(h-1)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:22:09Z
---

# theory/g0_cycles/L2543_local_block_numerator_range

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2543_local_block_numerator_range/_proof|_proof]]: Extremal prefix sums give sharp block endpoints; deterministic literal valuations give injectivity and a unit prefactor gives the modulus bound.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) gives the sharp interval and the single-block
consequence. The conclusion concerns one contiguous replacement,
not a pair of separated replacements.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py`.
The `--only blocks` group checks all 2509 positive words of length
at most six and total at most twelve, replays three separated-edit
repairs and tests their complete cap-six full-D edit domains.

## Roadmap

The local obstruction is proved at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/local_edits|paired-edit analysis]]
gives constructive repairs at the source gcd and records their missing
ordinary determinant factors. A whole-D ordinary supplier remains open.
