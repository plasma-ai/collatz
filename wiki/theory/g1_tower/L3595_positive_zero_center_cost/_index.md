---
name: theory/g1_tower/L3595_positive_zero_center_cost
desc: Zero-center positive moment auxiliaries retain a full ternary denominator and lose gain on tending gap-one sources.
tags: []
sources: []
id: L3595
statement: |
  Let s_i be strictly increasing nonnegative integers and e_i nondecreasing
  nonnegative integers. Put t_i=(2/3)^s_i, w_i=2^e_i t_i,
  Y=-sum_(i>=0)w_i in Z_2. For n>=1,L>=n+1 put
  mu_h=sum_(i<L)w_i t_i^h, A=(mu_(j+k))_(0<=j,k<=n),
  B=(mu_(j+k+2))_(0<=j,k<n), and r=mu_0-det(A)/det(B)=a/b reduced,
  a>=0,b>0. Then b is odd, v2(bY+a)=e_n+s_n,
  v3(r)=-s_(L-1), and log2(2^(e_n+s_n)/(a+b))<=e_n-(log2 3-1)s_n.
  In particular the gain tends to zero, uniformly for L>=n+1, when
  e_n=e_0+n and s_(n+1)-s_n tends to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:16:24Z
updated: 2026-10-27T08:16:24Z
---

# theory/g1_tower/L3595_positive_zero_center_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3595_positive_zero_center_cost/_proof|_proof]]: Zero-center positive moment auxiliaries retain a full ternary denominator and lose gain on tending gap-one sources.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
has not been independently reviewed or formally verified. Its scope is the
stated construction, not L527 or an arbitrary-source height theorem.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/positive_source/evidence/main.py` from the repository
root. The [[research/spine_potential/g1_tower_kill_l527/positive_source/evidence/_index|finite evidence]] states its exact domains
and does not replace an all-order proof or the external Meyer premise.

## Roadmap

The stated proposition is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source supplier argument]] still needs an
arithmetic cofinal height estimate on one ordinary integer H1 source.
