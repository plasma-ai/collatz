---
name: theory/g1_tower/L10745_matched_future_stride_payment
desc: "A completely matched periodic future has an exact least-term Hankel valuation, while the available cubic gain estimate is negative at every fixed stride at least two."
tags: []
sources: []
id: L10745
statement: |
  Use the source deposits f_k and normalized tails T_k in the binary
  calibration defined in the proof. Assume epsilon is periodic of fixed
  period t>=1 with epsilon_0=0, and a>=0 is a multiple of t. For N=2n,
  let Z=det(T_(a+t(i+j)))_(0<=i,j<N). Put
  v_(2l)=38+10l, v_(2l+1)=43+10l,
  b_(2l)=10 binom(l,2)+38l+E_l,
  b_(2l+1)=b_(2l)+28+5l. Then
  v2(Z)=sum_(j=0..N-1)[b_j+(a+2t(N-1-j))v_j].
  For a=s n+O(1), fixed s>=0, this equals
  [10s+10(1+4t)/3]n^3+O(n^2).
  Complete row clearing and binary content removal in the associated
  original affine determinant give the available lower estimate for
  value valuation minus log2 primitive coefficient norm with cubic term
  eta(s,t)=(10-8log2 3)(s^2+4st+16t^2/3)+10s+10(1+4t)/3.
  At s=0,t=1 eta is positive. At every fixed t>=2 it is negative for
  all s>=0 and decreases with s. This is not an upper bound on actual
  primitive gain; no common-future selector for arbitrary H1 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10745_matched_future_stride_payment

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10745_matched_future_stride_payment/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
