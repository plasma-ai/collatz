---
name: theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge
desc: "An explicit escaping-tree family has unbounded unary insertion charges, defeating every fixed per-insertion root-potential budget."
tags: []
sources: []
id: L7846
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n, and let G_N
  have vertices [1,N] with just the edges whose endpoints lie there.
  Open components have an outgoing root; Q_n counts ordered original
  pairs newly connected in an open component when n is inserted.
  For h>=1 set a_h=4*3^h-1, n_h=2*a_h, r_h=6*3^h-1. In the
  first-exit graph G_(n_h-1), the open component rooted at r_h has
  size b_h>=h+2. Inserting n_h attaches it to that same component
  without changing the root or joining any other component. Hence
  Q_(n_h)=2b_h+1>=2h+5. For any s>0, with
  Psi_s(N)=sum_(open C)|C|^2/root(C)^s, one has
  n_h^s(Psi_s(n_h)-Psi_s(n_h-1))>2h+5.
  In particular no constant C bounds every positive increment by C/N^s.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge/_proof|_proof]]: Complete argument and precise scope for L7846.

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
