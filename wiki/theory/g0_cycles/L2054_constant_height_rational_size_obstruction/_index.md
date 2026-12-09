---
name: theory/g0_cycles/L2054_constant_height_rational_size_obstruction
desc: "An explicit positive rational actual-word return has every normalized difference above 32 and every source value above 10^17, but is nonintegral."
tags: []
sources: []
id: L2054
statement: |
  In L2051's constant-height rational source class there exists an
  actual positive exponent word with H=21, equal normalized block length n=36,
  odd block count k=776043561, t=27937568196 and a=44279997952,
  whose block totals are A_i=floor((i+1)a/k)-floor(ia/k) and whose blocks
  are (1 repeated 35 times, A_i-35), reversing at the final letter.
  It has t+kH<=a<2t, g=43,p=1, every zeta_i>32 and every ordinary source
  phase >10^17. Nevertheless its source is nonintegral. Thus an actual-word
  size bound min zeta<1 without an essential integrality input is false.
  This is not an integer cycle or a refutation of the constant-height supplier.
status: proved
tier: 0
depends_on: [L2051, L2053]
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2054_constant_height_rational_size_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_proof|_proof]]: Proof of L2054: An explicit positive rational actual-word return has every normalized difference above 32 and every source value above 10^17, but is nonintegral.

[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/evidence/_index|evidence/]]: Executable exact author evidence for L2054.

***

The [proof](_proof.md) and constant-memory evidence specify the long
word by floor differences; they never construct its billions of letters.
The nonintegrality argument uses only the elementary rotation lemma in
[[theory/g0_cycles/L2053_balanced_block_source_exclusion/_index|L2053]], not that claim's L328-qualified tail.

**Standing.** Author-recorded, tier 0. The proof and executable evidence
have not received independent adversarial verification. No whole-pillar
conclusion or independently confirmed keystone strength is claimed.

## Roadmap

The scoped statement has no open proof obligation beyond its stated premises.
The remaining constant-height source exclusion is open in
[[research/g0_cycles/global_large_reversal_returns/_index|the ordinary-return arithmetic sketch]].
