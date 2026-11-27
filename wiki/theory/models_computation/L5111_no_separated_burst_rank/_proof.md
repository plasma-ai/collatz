---
name: theory/models_computation/L5111_no_separated_burst_rank/_proof
desc: "Balanced coordinate marginals and two crossing trajectories contradict strict additive descent."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5111_no_separated_burst_rank/_proof

***

For n+1=2^k u, exactly k consecutive odd shortcut steps give the positive
even integer 3^k u-1. Hence P(n)=oddpart(3^k u-1). This follows by iterating
T(n)+1=3(n+1)/2 on odd inputs and checking parity at each step. All
valuations are finite because n is a specified positive integer.

## Separation in (k,u)

The following rows give genuine bursts and positive integer multiplicities.

| Multiplicity | Burst | Source (k,u) | Target (k,u) |
| --- | --- | --- | --- |
| 3 | 7 -> 13 | (3,1) | (1,7) |
| 1 | 11 -> 13 | (2,3) | (1,7) |
| 3 | 47 -> 121 | (4,3) | (1,61) |
| 2 | 159 -> 607 | (5,5) | (5,19) |
| 4 | 55 -> 47 | (3,7) | (4,3) |
| 2 | 25 -> 19 | (1,13) | (2,5) |
| 1 | 207 -> 263 | (4,13) | (3,33) |
| 2 | 37 -> 7 | (1,19) | (3,1) |
| 3 | 91 -> 103 | (2,23) | (3,13) |
| 1 | 99 -> 7 | (2,25) | (3,1) |
| 1 | 65 -> 49 | (1,33) | (1,25) |
| 3 | 121 -> 91 | (1,61) | (2,23) |

The weighted source and target k-marginals are both

    {1:8, 2:5, 3:7, 4:4, 5:2},

and their u-marginals are both

    {1:3, 3:4, 5:2, 7:4, 13:3, 19:2, 23:3, 25:1, 33:1, 61:3}.

If every row strictly decreases F(k)+G(u), multiply by the positive
multiplicities and add. Every F and G term cancels, giving 0>0. Unit
decrease would give 0>=26. If one demands a decrease of k per complete
burst, counting odd shortcut steps, the same sum gives 0>=65.

This is a flow balancing separate coordinate marginals, not a cycle of
actual integers. It is precisely the loss of their interaction that creates
the contradiction.

## Exact reduction before separation

Factor u=3^s v with gcd(v,6)=1 and set j=k+s. For a fixed pair (j,v), its
integer representatives are exactly

\[
n_k=2^k3^{j-k}v-1,\qquad 1\le k\le j.
\]

All have the same actual burst successor oddpart(3^j v-1). Thus the map
pi(n)=(j,v) defines an exact quotient Q with pi(P(n))=Q(pi(n)), not a
word abstraction with freely chosen outgoing edges. Its minimum representative
is 2^j v-1; its fiber at (1,1) consists only of 1.

The paths

    37 -> 7 -> 13,
    223 -> 425 -> 319 -> 911

have quotient coordinates

    (1,19) -> (3,1) -> (1,7),
    (5,7) -> (2,71) -> (6,5) -> (5,19).

Strict decrease of H(j)+J(v) along the first path requires J(19)>J(7).
Along the second it requires J(7)>J(19). This proves the second obstruction.
Unit decrease would give J(19)>=J(7)+2 and J(7)>=J(19)+3, hence 0>=5.

## Controls and scope

For a control map with odd shortcut (an+c)/2, use x=(a-2)n+c. One odd
step multiplies x by a/2. On the four positive control cycles x is nonzero;
writing x=2^k a^s v and using j=k+s gives the same equal-successor reasoning
on positive integral representatives. The resulting quotient cycles are:

| Control | Burst cycle | Quotient cycle |
| --- | --- | --- |
| 3x-1 | 5 -> 5 | (2,1) -> (2,1) |
| 3x-1 | 17 -> 41 -> 17 | (4,1) -> (3,5) -> (4,1) |
| 5x+1 | 13 -> 13 | (4,1) -> (4,1) |
| 5x+1 | 17 -> 27 -> 17 | (2,13) -> (1,41) -> (2,13) |

These cycles also exclude a decreasing rank. The algebraic reduction alone
therefore does not falsely prove control convergence. For 3x+1, arbitrary
nonnegative ranks with unit decrease remain equivalent to convergence:
the remaining burst count supplies one if convergence holds. The proof above
excludes only the two additive restrictions. It neither establishes nor
refutes convergence, and uses no rational, 2-adic, or density substitute for
the displayed positive integer paths.
