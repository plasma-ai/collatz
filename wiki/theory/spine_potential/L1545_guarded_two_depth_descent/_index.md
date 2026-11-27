---
name: theory/spine_potential/L1545_guarded_two_depth_descent
desc: A whole two-depth divergent integer profile has a smaller bounded-depth divergent source under an explicit odd-modulus guard.
tags: []
sources: []
id: L1545
statement: |
  For the shortcut 3x+1 map, let D>=3, m=D-2,
  q=3^m-2^m, Q=q/gcd(q,5), and a=32-5*3^m/q.
  If one positive divergent integer n has its entire literal parity tape
  partitioned into blocks 1^d 0 with d in {2,D}, and n=-5 modulo Q,
  then there is a positive divergent integer z<n with odd runs at most
  D+2 and normalized completion L(z)=(a/32)L(n).
  If the first input depth is d and r=d-2, then
  z=[a*n+(a-32)*(1+4*(2/3)^r)]/32.
  The two orbits have no common future. Q=1 for D=3,4, giving
  completion factors 17/32 and 23/32. On the full image alphabet
  {110,0 1^D}, a constant positive-slope affine map having one fixed
  output word with the same length and odd count for each letter
  must have slope at least one. No coverage of all divergent sources,
  invariance of the input grammar, or arbitrary late-entry payment is asserted.
status: proved
tier: 0
depends_on: [L6000, L1550]
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1545_guarded_two_depth_descent

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1545_guarded_two_depth_descent/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

This is a conditional descent operation on one ordinary positive integer.
Its output may leave the input grammar. It constrains a least divergent
source with bounded odd runs, but does not exclude every divergent input
in the grammar or prove L528.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
