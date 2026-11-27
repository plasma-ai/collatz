---
name: theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_proof
title: "Proof: a complete weighted grammar for inverse minima"
desc: "A finite rank-child recursion exactly equals the full inverse minimum at every first-return meeting, preserving all separated doubling blocks."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: a complete weighted grammar for inverse minima

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

Throughout, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
For positive odd n put rho(n)=kappa(n+1), where
kappa(a)=2^v3(a)*a/3^v3(a); for even n first take its odd part.
Canonical ranks are the positive even integers prime to3; their canonical
heads are R-1. The exact positive fiber convention is supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers]].

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 defines F and canonical attainment]]; [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies P, Psi, the complete child set and the costs c]].

Use B(R)=kappa(2R-1) where R=2 mod3.

This is an exact finite comparison, not a proof of termination. Let Child(R) contain

    (B(R),1) when R=2 mod3,
    (kappa(2^(i-j+2)*3^j*w-2),2), 0<=j<i, for R=2^i*w.

Every listed child has parent R and the displayed exact even cost.
These are distinct children, and L5273 proves there are no others.
Define, for d>=0,

    M_d(R)=min(R, min_{(Q,c) in Child(R), c<=d} M_(d-c)(Q)).  (20)

This is a finite recursion: the number of children is i plus at most
one, and every recursive call lowers d. The exact comparison is

    M_d(R)=F_d(Psi(R)).                                     (21)

Proof: a minimizing incoming odd head in F can be made canonical by
its zero-even-cost inverse odd tail. Its forward orbit first reaches M
at its own Psi endpoint. All later visits to M are exactly successive
P steps by the first-return conjugacy, with additive even costs c. Thus a canonical rank H
is an admissible incoming head at Psi(R) precisely when P^k(H)=R for
some k and the sum of its k costs is at most d. The minimum of these
descendants is exactly (20). Conversely every such graph path is a
literal positive forward path to Psi(R). No extra parity or rational
integrality hypothesis has been discarded.

This replaces arbitrary inverse odd work at these complete meetings
by an exact finite branching grammar of costs1 and2. It preserves the
separated doubling blocks that defeated greedy saturation. The variable
fiber size is essential; retaining only the canonical sibling would
remove every incoming rank22 mod24 and invalidate (21).

For the unchanged original R0 set

    A_k=P^k(R0), D_k=sum_(j<k)c(A_j).

Psi(A_k) are actual first-return meetings of R0-1, after its initial
zero-even-cost odd run. Therefore M_(D_k+b)(A_k)<=R0, and for fixed b
these minima do not increase with k. This also follows directly from
(20), since A_k is a child of A_(k+1) with cost c(A_k).

**Finite conclusion.** The parent and minimum identities fully preserve the incoming candidates and their even budgets.

**Open universal implication.** The missing statement is

    for every fixed R0>2, some k,b>=0 has M_(D_k+b)(A_k)<R0.   (22)

It remains equivalent to C by strong induction on the positive canonical rank: a smaller co-orbiting rank terminates first and then forces the original to terminate. Conversely,
termination gives A_k=2 and hence M_0(A_k)=2. Return meetings lose no
possible finite merger: extend an arbitrary meeting forward to the next
M meeting, extending both literal prefixes. The even budgets may grow
by that finite common suffix, which (22) allows. Neither persistence
nor finite branching implies strictness.

The calibration is now a three-edge path with exact total cost4:

    104 --1--> 176 --1--> 446 --2--> 112   (parent direction).

Hence M_4(112)=104 (the equality was checked by both recursions). For
the entire L5269 family, the reverse child path is

    112+26244j -> 446+104976j -> 176+41472j -> 104+24576j.

The two B valuations are exactly4 and3. Its parent cost is still4 and
its last rank is smaller than the original for every j>=0. Thus the
complete grammar includes the separated-block family. This supplies one
family, not (22)'s arbitrary source.
