---
name: theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/_proof
desc: "Exact author argument and scope for L5866."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/_proof

***

This second compiler removes the tail-depth cutoff at a completed positive
anchor v. For any balanced transfer, z=B_y(v)>0. If a tail has total strict
slope relative to n, then its ordinary endpoint at v is an integer m<=v+1,
by the same x+1 argument used at 7. Thus z lies in the complete orbit union
of 0,...,v+1. Let M be that finite union's maximum. By (P3), necessarily

    2^a(3v+2) <= 3M+2.                                  (P9)

This bounds a and then y. For each literal native transfer in this finite
set, list every occurrence of z on every completed owner's orbit, reverse
that prefix, and test 2^(a+e)<3^f. Every strict-slope tail occurs in this list.
An extra terminal 0 loop is irrelevant because z>0. There are no hidden
unknown smaller-orbit trajectories: the compiler requires their explicit
completion or an inductive justification; if a native candidate does not
complete its membership test, it must remain an unresolved candidate.

Each retained occurrence gives

    m(n)=(2^(a+e)n+C)/3^f,
    C=3^f*m(v)-2^(a+e)*v,
    n=-C*2^(-(a+e)) mod 3^f,
    n>C/(3^f-2^(a+e)).                                  (P10)

The final inequality, together with n>0 and the literal packet guard,
is the acceptance test. This uses the complete smaller-orbit union rather
than a bounded probe policy. In a universal proof it may be invoked only
where every owner through v+1 is already justified, for example v+1<n
under the main strong induction. It cannot borrow convergence of n itself.
