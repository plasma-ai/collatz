---
name: theory/g2_divergence/native_remainder/L9138_paid_positive_carry
title: L9138 Positive carry with an original-paid comparison constant
desc: The exact literal remainder carry becomes positive after the first switch, and its normalized size is comparable to the actual output with an explicit original-height constant.
tags: []
sources: []
id: L9138
statement: |
  Let S(z)=3z/2 for even z and (z+1)/2 for odd z. Let one ordinary
  source r>=2 have an infinite code of the native words M_0=1101110,
  M_1=1110110, with labels s_i in {0,1}, states z_0=r and
  128z_{i+1}=243z_i+172-36s_i.
  Set R_i=2z_i-z_{i+1}, Z_i=S^{7i}(R_0), K_i=5i-O_i,
  B_i=3^{K_i}Z_i-R_i and H_i=B_i/3^{K_i}, where O_i is the number
  of actual output ones before time 7i. Put lambda=243/128, C=208/115,
  and L=floor(log_128(115r+172-36s_0)). Then B_i>=0 for all i,
  and there exists j<=L+1 with B_j>=2 such that, for all i>=j,
  B_i>=C+(B_j-C)lambda^{i-j} and 0<H_i<=Z_i<=A H_i, where
  A=1+(R_0+C)lambda^j/(B_j-C)
  <=1+(115/22)(R_0+C)lambda^{L+1}.
  For each literal next seven-step output word with o ones and deposit E,
  K_{i+1}=K_i+5-o and
  128B_{i+1}=243B_i+3^{K_{i+1}}E-[172-36(2s_i-s_{i+1})].
status: proved
tier: 0
depends_on: [L9135]
created: 2026-10-28T06:43:00Z
updated: 2026-12-09T08:08:24Z
---

# L9138 Positive carry with an original-paid comparison constant

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9138_paid_positive_carry/_proof|_proof]]: Exact switch residues start a positive recurrence, and a dyadic divisibility bound pays the initial switch time.

***

All output states belong to the single smaller positive original $R_0-1$.
The integer $K_i$ is allowed either sign; $B_i$ may consequently have a
power of three in its denominator. The
[[theory/g2_divergence/native_remainder/L9138_paid_positive_carry/_proof|proof]]
uses actual switch guards and the original height to pay the comparison.

**Standing.** Author-recorded theorem, tier 0, without independent review or
formal verification. This closes the affine-state bookkeeping, not its growth
supplier: $H_i\to\infty$ is equivalent to divergence of the literal output.
Exponential growth of $B_i$ alone leaves the factor $3^{K_i}$ unpaid.

The [[research/g2_native_remainder/evidence/_index|finite evidence]] replays
the recurrence, switch price and comparison on all prefixes through fourteen
blocks. The [[research/g2_native_remainder/_index|research sketch]] keeps
the full-future count estimate and arbitrary-H2 coverage open.

## Roadmap

The stated post-switch carry positivity and original-height comparison are closed at author standing (tier 0; no independent review or Lean formalization). Supplying the full-future count estimate (paying $3^{K_i}$) and arbitrary-H2 coverage in [[research/g2_native_remainder/_index|the native-remainder sketch]] remains open.
