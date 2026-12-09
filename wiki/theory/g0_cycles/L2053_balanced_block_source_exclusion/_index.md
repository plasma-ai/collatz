---
name: theory/g0_cycles/L2053_balanced_block_source_exclusion
desc: "Mechanical equal-length blocks with all-one normal prefixes cannot reconstruct a positive integer constant-height source, for any odd block count."
tags: []
sources: []
id: L2053
statement: |
  Fix integers H>=1, n>=1, odd k>=1 and a. Let A_i=floor((i+1)a/k)-floor(ia/k)
  with min A_i>=n+H. Form normalized blocks (1,...,1,A_i-n+1) of length n,
  placing a reversal at each final letter, and reconstruct the positive-letter
  constant-height word of length 2nk and total 2a. If 2^a>3^(nk), its
  forcing-one source is not integral. The proof uses L1082 at H<=20,
  L2050 and L2052 at primitive block counts 1,3,5, and an L328-qualified
  tail for primitive counts >=7. Its elementary rotation lemma says:
  for positive odd N, gcd(a,k)=1 and 2^a>N^k, the mechanical word A satisfies
  gcd(2^a-N^k,rho_N(A))=1, where
  rho_N(A)=sum_(j<k)N^(k-1-j)2^(sum_(l<j)A_l).
status: proved
tier: 0
depends_on: [L2050, L2051, L2052, L1082, L328]
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2053_balanced_block_source_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2053_balanced_block_source_exclusion/_proof|_proof]]: Proof of L2053: Mechanical equal-length blocks with all-one normal prefixes cannot reconstruct a positive integer constant-height source, for any odd block count.

[[theory/g0_cycles/L2053_balanced_block_source_exclusion/evidence/_index|evidence/]]: Executable exact author evidence for L2053.

***

This unbounded-block-count exclusion follows from a rotation divisor
argument, not a uniform size bound on returned differences.
[[theory/g0_cycles/L2054_constant_height_rational_size_obstruction/_index|The large rational witness]] lies in this class.
The [proof](_proof.md) explains why its values can all be large while
its sum conductor still prevents integrality.

**External premise.** The tail consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
$|\log_2 3-p/q|>1/(360q^{143/10})$. L328's normalization is independently
reviewed; Rhin's published source proof is consumed as published and is not
verified in the corpus. This argument inherits that qualification.


**Standing.** Author-recorded, tier 0. The proof and executable evidence
have not received independent adversarial verification. No whole-pillar
conclusion or independently confirmed keystone strength is claimed.

## Roadmap

The scoped statement has no open proof obligation beyond its stated premises.
The remaining constant-height source exclusion is open in
[[research/g0_cycles/global_large_reversal_returns/_index|the ordinary-return arithmetic sketch]].
