---
name: theory/g1_tower/L3818_packet_root_price_comparison/_proof
desc: "A packet tree transfers to its complete root after the earlier clock is paid, and a root partition lifts with its original joining bank charged."
tags: []
sources: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T21:51:00Z
---

# theory/g1_tower/L3818_packet_root_price_comparison/_proof

***

## Conventions and one-active-node construction

Use the row and active cost of [[theory/g1_tower/L3817_source_path_height_account/_index|L3817]].
The source is t_0=3^S M and the first toll is t_1=3^(S-D_0)C_0.
For j>=2 add all tolls except t_1 to t_0 as one packet. Its binary valuation
is greater than zero, so this merge is inactive. Then add t_1. The first
child X-t_1 is odd and prime to three: X is prime to three while t_1 is
divisible by three. The full gcd is g_0=gcd(X,t_1)=gcd(m_j,C_0), so

    H=X/g_0, Q=(X-t_1)C_0/g_0^2, kappa=N_j.           (1)

Positivity gives t_1/X<=C_0/(3^D_0 M+C_0)<1, and g_0 divides the fixed
C_0. Therefore log Q=N_j+log m_j+O_(M,C_0,D_0)(1). On a path with
log m_j=o(N_j), this construction and L3817's lower estimate give
min_tree V=N_j+o(N_j), conditionally on that path's hypotheses. This is
not a fixed-bank return exclusion.

## Lifting an arbitrary root

Let p be the first toll omitted by the source group A. Then v2(A)=v2(B)=N_p,
as in L3817. First complete the original prefix p with (1); for p=1 just
use its only merge, and for p=0 use no merge. For p>=1 its active outside
product is at most 2^N_p m_p C_0. In the full row this prefix has a common
ternary multiplier, which cancels in every primitive merge price.

Add all remaining members of A as one packet. Each lies strictly beyond
the omitted toll, so its binary valuation exceeds N_p: the addition is
inactive. Finally add B. Thus the tree has at most two active nodes and

    V_lift<=N_p+log m_p+log C_0+log Q_root
           =P_root+log m_p+log C_0.                   (2)

For p=0 the sole active node is the root, giving equality V_lift=log Q_root.
All leaves are used exactly once; m_p is the original joining bank, not a
freshly chosen source. No assertion of optimality is made for this lift.

## Transfer from any cheap tree

At the root of an arbitrary tree let alpha=v3(A), beta=N_p. All earlier
active nodes lie on the source path ending at A, and their kappas sum to
beta. Stopping L3817's exact height account there gives

    H_before<=V_before+a(S-alpha)+log(A/t_0)
             <=V_before+a S+log(X/t_0)
             <=V_before+a N+c.

Its fixed-dimensional consumer gives, for each fixed epsilon>0,

    beta<=(1+epsilon)V_before+epsilon(a N+c)+j C_2(epsilon).

Add log Q_root. If V=V_before+log Q_root<=C N for one constant C,
the positive part of (P_root-V)/N is at most
epsilon(C+a)+epsilon c/N+j C_2(epsilon)/N. Let the prefix tend to infinity
and then epsilon tend to zero. This proves the uniform asymptotic transfer
P_root<=V+o(N), not the generally false finite inequality P_root<=V.

## Consequence for the open construction

The complete root gcd has out(g) dividing m_j. On the slow actual-word
branch with the toll floor, [[theory/g1_tower/L3814_positive_partition_source_position/_index|L3814 supplies the source-position and raw-cover bounds]]:
a putative V<=(1-delta)N cofinal tree would force root partitions with

    a alpha>=delta N-o(N),
    2 log out(g)>=log m_j+delta N-o(N).

These concern the final partition; intermediate merge gcds need not divide
the final bank. Conversely a root construction with
P_root+log m_p<=(1-delta)N supplies such trees by (2), after decreasing
delta. If N_p=o(N), the fixed-source bank envelope makes the joining charge
o(N). Without that hypothesis it can be macroscopic. The weaker general
bound V_lift<=a P_root+O(1) follows from log m_p<=(a-1)N_p+O(1).
None of these bounds supplies the required root partition.

**Verification record.** Author-recorded, tier 0. Exact finite evidence
checks every root partition of the declared eight-edge controls and the
joining-bank bound, including the at-most-two-active-node reconstruction.
The 4099 control refutes optimal-prefix-first equality, not inequality (2).
