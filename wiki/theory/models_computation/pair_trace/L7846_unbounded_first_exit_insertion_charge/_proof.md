---
name: theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge/_proof
desc: "Complete argument and precise scope for L7846."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7846_unbounded_first_exit_insertion_charge/_proof

***

Direct substitution gives

    a_h<r_h<n_h<T(r_h),  T(a_h)=r_h,  T(n_h)=a_h.

The integer n_h is even, and 2n_h-1 is not divisible by three.
It therefore has no old odd predecessor at insertion. The distinct
odd integers

    u_j=4*2^j*3^(h-j)-1,  0<=j<=h,

all lie below n_h; they satisfy T(u_j)=u_(j-1) for j>=1 and
T(u_0)=r_h. Together with r_h these give h+2 members of its open
component in G_(n_h-1). Its next value is already beyond n_h, so
the component stays open on insertion of n_h. No later behavior of
this root is assumed.

The new source attaches by n_h->a_h. There is no other old edge,
and the root stays r_h. Thus the squared size increases by
(b_h+1)^2-b_h^2=2b_h+1. No other component changes, so

    n_h^s Delta Psi_s=(2b_h+1)(n_h/r_h)^s>2h+5.

This proves the infinite family and the failure of every constant
budget. The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|sparse bounded inverse census]]
also computes complete component sizes for h=1,...,14, but those
finite values are not the proof of the unboundedness.
The counterexample refutes the fixed insertion budget, not the full
nonlocal bank or any assertion about divergent Collatz orbits.
