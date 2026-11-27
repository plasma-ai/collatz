---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/bilateral_counts
title: Joint past and future integer counts
desc: |
  An exact CRT interval recursion for P5, finite empty bands, a cofinal
  empty-scale consumer and the precise failure of past-only descent.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-25T00:55:46Z
---

# Joint past and future integer counts

***

At a P5 anchor z=x+1, d=v_2(z) is two or three and

```text
z_next=(3^d z+2^d)/2^(d+1),
z_prev=2^d(2z-1)/3^d.                               (1)
```

The inverse branch is allowed exactly when it is integral and at least
four; its quotient by 2^d is odd, so its depth is exactly d. For
X=2^b use future shortcut length `L_b=b+1` with a P5 endpoint, and
past odd count `K_b=min{K:3^K>2X}`. Count ordinary integers z in
[X,2X) passing both tests, once each, as N_b. These are the windows
of [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's eventual-hit consumer]].

## Exact joint recursion

A future state `(L,O,E)` represents
`2^L z_future=3^O z+E`. Appending a block d gives

```text
(L,O,E) -> (L+d+1,O+d,3^d E+2^(L+d)).                (2)
```

A backward state `(J,K,D)` represents
`z_past=(2^J z-D)/3^K`. Adding an earlier block gives

```text
(J,K,D) -> (J+d+1,K+d,2^(d+1)D+2^d 3^K).            (3)
```

Keep the exact residues and their CRT intersection:

```text
r2=-E 3^(-O) mod 2^L,
r3=D 2^(-J) mod 3^K,
Q=2^L 3^K,
r=r2+2^L[(r3-r2)(2^L)^(-1) mod 3^K].               (4)
```

Choose the first r+mQ above both X and
`ceil((D+4*3^K)/2^J)`. If it is at least 2X, prune the state.
If Q>=X, there is at most one integer in the interval; test that
integer through the entire remaining forward and backward windows.
Otherwise branch on the side with smaller prime-power modulus,
retaining both d choices. Deduplicate accepted integers at the end.

An admissible integer follows its actual future and at least one
admissible past. Its residues satisfy (4), and its oldest predecessor
satisfies the positivity bound, so it is never pruned. Conversely,
every accepted integer passes the complete defining tests. Branching
terminates because each branch increases one modulus and the singleton
cutoff is finite. This proves that the recursion computes N_b rather
than an independent-density approximation.

## Exact finite calibration

The joint count is zero for **every b from 3 through 64**, covering
`8<=z<2^65` with the band-dependent windows above. The evidence
compares the CRT result with separate forward-cylinder enumeration
through b=40, and compares those forward cylinders with direct integer
iteration through b=22. Selected forward survivor counts are:

| b | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| full forward window | 0 | 0 | 2 | 0 | 2 | 2 | 6 | 3 |
| forward plus one past block | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| full joint window | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The b=64 recursion visits 497679 states and performs 80989 singleton
candidate tests. Candidate tests belonging to different past states
need not be distinct integers; only the final accepted set is
deduplicated. These finite counts prove neither an all-scale recurrence
nor cofinal emptiness.

There is no closure by equality of finitely many raw normalized states:
k past and k future depth-two blocks give `z==-4 mod 72^k`, with
distinct normalized residues `1-4/72^k`. Moreover any fixed finite
branch prefix survives the partial interval test at sufficiently large
scale, because its modulus and positivity bound are fixed. This does
not rule out a new invariant merging entire families of states.

## The weaker consumer

L1016 proves that an infinite positive P5 orbit would give N_b>=1
at every sufficiently large b. The anchors grow with successive ratio
less than two, so they cannot skip large dyadic bands; their same
actual history eventually supplies the requested past precision.
Therefore infinitely many empty bands suffice. A theorem giving
`sum_(b<=B)N_b=o(B)` would also suffice. Neither estimate has been
proved. A small density among all integers is not a small count over
scales, and a generic pair of small p-adic dimensions does not exclude
an integer intersection: the set `{6^k:k>=0}` already defeats that
unqualified principle.

## Past-only descent fails, full-joint descent stays open

The explicit past chain

```text
604 --d=2--> 680 --d=3--> 1148 --d=2--> 1292
```

has odd count seven. Both 1292 and 1148 lie in band b=10, whose
K_b is seven. The only immediate predecessor of 1292 is 1148,
because `2*1292-1` is divisible by nine but not 27. The maximum
past odd count of 1148 is five: its depth-two predecessor 1020
has no predecessor; its depth-three predecessor 680 goes through 604
and then stops. Thus past admissibility at one's own scale does not
survive descent.

But 1292 has next anchor 1454, of depth one. It fails the full forward
test. This example does not refute descent of the full joint predicate;
that repair would need the future condition to force extra past.

One simple weighted repair also fails. Suppose each past block has
fixed nonnegative cost w_d and the desired threshold is `W>=h log z`,
h>0. A coefficientwise proof preserving every formal nonnegative
budget surplus at arbitrarily large z requires
`w_d<=h log(lambda_d)` for each d: apply preservation to equality
`W=h log z`, undo a block, and let z tend to infinity. But on every
positive history this forces

```text
W<=h log(product lambda_d)
  =h log z-h log(z_0+sigma)<h log z,
```

where `0<=sigma<4` and z_0>=4. Such a uniformly inherited threshold
can never be supplied by the actual positive history. This concerns
only that coefficientwise fixed-cost class. Corrections using the future,
the state, the seed or additional additive terms are outside it.

The [exact joint transitions](joint_transitions.md) retain both
thresholds and prove that only one inverse branch can continue.
They reduce full emptiness to excluding hits with past surplus zero,
one or two. The next test is an arithmetic classification of those
boundary states using their full future condition. No such exclusion
or count over scales is proved. Even eventual P5 exclusion would
still leave arbitrary bounded-depth words and deep H2 returns to be
addressed.
