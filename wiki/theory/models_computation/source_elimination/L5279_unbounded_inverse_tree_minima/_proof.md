---
name: theory/models_computation/source_elimination/L5279_unbounded_inverse_tree_minima/_proof
title: "Proof: Complete inverse trees have unbounded nonpaying minima"
desc: "Disjoint subtrees in the terminating component have unbounded attained minima that cannot be improved by any inverse allowance."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Complete inverse trees have unbounded nonpaying minima

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.

The complete inverse children at X=2^i*w are

    B_s(X)=kappa(2X-1), cost1, if X=2 mod3,
      where s=v3(2X-1);
    S_0(X)=kappa(4X-2), cost2;
    S_j(X)=4(3/2)^j X-2, cost2, 1<=j<i.

Thus S_0(X)=4X-2 for X=1 mod3, and S_0(X)=2B_s(X) otherwise.
The complete finite minimum is

    M_d(X)=min(X,min_(Q,c in Child(X),c<=d) M_(d-c)(Q)).

It is the least canonical rank of a literal incoming odd head at Psi(X)
using at most d inverse doublings and any number of legal inverse odd
steps. The referenced parent and minimum theorems supply these interfaces;
the new deductions follow below. All budgets d are nonnegative integers.

Even the COMPLETE child graph has unbounded inverse-only minima. The child
subtree below 4 is acyclic: every rank has a unique parent, P(4)=2 and
P(2)=2. A vertex X has v2(X)+1_(X=2 mod3) children. Its only possible
nonbranching case is v2(X)=1, X=1 mod3; its unique child 4X-2 is 2 mod3
and branches. Every child ray therefore has infinitely many branching
vertices.

Choose a backbone below 4, reserving an unchosen child subtree at successive
branching vertices. The reserved subtrees are disjoint. Each has an attained
minimum m_j in the positive integers; these minima are distinct and
unbounded. Every descendant of m_j stays in its subtree. Hence

    M_d(m_j)=m_j for every finite d.                       (11)

## Scope and a later-ancestor fixture
This does not refute the variable-ancestor supplier, which allows later actual ancestors. Indeed all
these particular subtrees already lie in the terminating component of 4.

A first ancestor is insufficient in general. For original 128,

    A_k=128,1094,274,206,52,
    D_k=  0,   1,  3,  4, 6.

The executable certificate regenerates and checks the finite parent traces
of all 42 smaller canonical ranks to 2, avoiding A_0,...,A_3. Thus NO allowance at those four ancestors pays below
128. At A_4=52 the ordinary ancestor pays. This complete finite certificate
defeats a universal one-parent smaller-source rule. It is not a theorem that
ancestor distances are unbounded. L5275's fixed-horizon theorem concerns
ordinary parent descent only; it must not be silently extended to arbitrary
side-subtree payment.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
