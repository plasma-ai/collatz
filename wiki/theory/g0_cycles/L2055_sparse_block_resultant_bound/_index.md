---
name: theory/g0_cycles/L2055_sparse_block_resultant_bound
desc: "A binary block word has a controlled common divisor via its odd resultant, with an exact 2-adic valuation and a discrepancy norm bound."
tags: []
sources: []
id: L2055
statement: |
  Let k>=2, b_0,...,b_(k-1) in {0,1}, h=sum b_i and gcd(h,k)=1.
  Put s_j=sum_(i<j)b_i, Q(X)=sum_(j<k)2^s_j X^(k-1-j), f(X)=X^k-2^h,
  d_j=s_j-jh/k and w=max d_j-min d_j. The resultant Res(f,Q) is nonzero,
  has 2-adic valuation h(k-1)+k min d_j, and its positive odd part Omega
  satisfies Omega^2 <= (sum_j 2^(2(d_j-min d)))^k <= k^k 2^(2kw).
  For every odd positive N and integer m>=1 with D=2^(mk+h)-N^k>0,
  let A_i=m+b_i and P=rho_N(A)=sum_(j<k)N^(k-1-j)2^(sum_(l<j)A_l).
  Then gcd(D,P) divides Omega.
  For a constant-height forcing-one source with equal block length n,
  all-one normal prefixes, N=3^n and R=3^n-2^n, the inequality
  D/gcd(D,Omega)>(2^H+1)R is sufficient to exclude source integrality.
  No uniform assertion that this inequality holds is made.
status: proved
tier: 0
depends_on: [L2051]
created: 2026-10-26T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2055_sparse_block_resultant_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2055_sparse_block_resultant_bound/_proof|_proof]]: Proof of L2055: A binary block word has a controlled common divisor via its odd resultant, with an exact 2-adic valuation and a discrepancy norm bound.

[[theory/g0_cycles/L2055_sparse_block_resultant_bound/evidence/_index|evidence/]]: Executable exact author evidence for L2055.

***

The [proof](_proof.md) replaces the failed universal coprimality
claim with a quantitative divisor bound. Four exact examples pass the
resulting exclusion test, including three noncoprime block words.
The bound is not yet uniform in block count and discrepancy, and does not
automatically extend to unequal block lengths or arbitrary numerators.

**Standing.** Author-recorded, tier 0. The proof and executable evidence
have not received independent adversarial verification. No whole-pillar
conclusion or independently confirmed keystone strength is claimed.

## Roadmap

The scoped statement has no open proof obligation beyond its stated premises.
The remaining constant-height source exclusion is open in
[[research/g0_cycles/global_large_reversal_returns/_index|the ordinary-return arithmetic sketch]].
