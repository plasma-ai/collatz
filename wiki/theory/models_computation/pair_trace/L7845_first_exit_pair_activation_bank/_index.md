---
name: theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank
desc: "Growing first-exit components give exact original-pair birth and absorption charges; a finite weighted birth bank bounds the second moment."
tags: []
sources: []
id: L7845
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n.
  Let G_N have vertices [1,N] and edges x->T(x) when
  T(x)<=N. An open component has one outgoing root; closed components
  contain a directed cycle. Let S(N) be the sum of squared open
  component sizes. At insertion n producing an open component, let
  a,b be the sizes of its distinct old components, padding by zero,
  and set Q_n=1+2(a+b)+2ab and A_n=0. If it produces a closed
  component, set Q_n=0 and let A_n be the sum of squared sizes of its
  distinct old open components. Then S(n)-S(n-1)=Q_n-A_n, and each
  ordered original pair activates at most once. For s>0, put
  K_s=sum_(j>=0) 2^(-floor(s*j)) sum_(2^j<=n<2^(j+1))Q_n.
  If K_s is finite then S(N)<=K_s*N^s for every N>=1.
  Moreover S(N)=sum_(p in W_N)F_p(N)^2 for actual first-exit source counts.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank/_proof|_proof]]: Complete argument and precise scope for L7845.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the complete proof, including its finite and imported dependencies.
The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|exact counting evidence states its checked scope and reproduction command]].
It does not establish the open uniform estimates.

## Roadmap

The stated intermediate claim is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/_index|counting sketch identifies the remaining future-incidence and merger-charge bounds]].
L529 remains open.
