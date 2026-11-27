---
name: theory/g0_cycles/L12547_minimal_predecessor_retraction
desc: "Canonical ordinary inverse representatives preserve primitive cycles and expose the limit of basin-preserving surgery."
tags: []
sources: []
id: L12547
statement: |
  For positive odd x let S(x)=(3x+1)/2^e with e=v2(3x+1), choose a=1
  when e is odd and a=2 when e is even, put k=(e-a)/2 and
  R(x)=(2^a*S(x)-1)/3. Then R is a positive odd integer, R(x)<=x,
  x=4^k R(x)+(4^k-1)/3, SR=S and R^2=R. Also R(x)=1 iff S(x)=1.
  For F=RS, FR=RS and SF=S^2. Mapping an S-cycle by R and an F-cycle
  by S gives inverse bijections on primitive cycles, preserving primitive
  period. Thus absence of nontrivial positive F-cycles is equivalent to
  absence of nontrivial positive ordinary cycles. For a primitive ordinary
  cycle C above one, its complete positive odd one-generation inverse
  family is P(y,k)=(2^(a(y)+2k)*y-1)/3, y in C, k>=0, with a(y) in
  {1,2} chosen for divisibility by three. Every member exceeds one,
  all labels are distinct, and each member enters C in one literal row.
  Any literal closed path through this family has C as its primitive
  cycle. Normalized differences of distinct members are nonzero integers,
  but need not stay in C's basin or exceed one. F-edges need not be S-edges.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12547_minimal_predecessor_retraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12547_minimal_predecessor_retraction/_proof|_proof]]: Proof and exact scope of L12547.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or standing promotion is claimed.

The [_proof.md](_proof.md) contains the argument and exact scope. The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source-normalization argument]] places it in the complete ordinary-cycle sketch.

**How to verify.** Read the proof and run the full exact replay:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/evidence/main.py
```

## Roadmap

The stated uniform construction is proved at author standing. It does not exclude arbitrary nontrivial ordinary cycles; the remaining source-conditioned selector is open.
