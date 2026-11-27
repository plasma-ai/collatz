---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/geometric_gaps
title: H1 permits geometric support gaps
desc: |
  Explicit formal H1 ramps refute a universal sublinear-gap premise and locate the raw positive-certificate threshold.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# H1 permits geometric support gaps

***

Let d_0=2 and d_(j+1)=ceil(r d_j), with 1<r<5/3. Concatenate
1^(d_j)0, and put S_j=sum_(i<j)d_i. This is a formal parity word; no
positive integer realizing it is assumed. Since rounding contributes
O(j) to the summed recursion,

    S_j=(d_j-d_0)/(r-1)+O(j),       d_j/S_j -> r-1.

Thus the relative support gap does not tend to zero. At the jth anchor,
t_j=S_j+j and

    3d_j-2t_j=(3-2/(r-1))d_j+O(j) -> -infinity.

These discounted values attain a finite maximum on every tail. Inside
a main run, a pd location of remaining depth a must dominate the next
anchor and therefore satisfy 5a>=3d_(j+1)-2. The right side tends to
infinity. Even locations have depth zero and are not eventually pd.
Consequently this word satisfies H1 and refutes a universal assertion
d_j/S_j->0 on H1. Its positive-integer realizability remains open
unless excluded by an additional certificate.

## Raw primitive certificate

For a hypothetical original bank N=x0+1 define

    P_j=3^S_j N+A_j,
    A_0=0,  A_(j+1)=3^d_j A_j+2^(S_(j+1)+j).

The prefix and the next odd run imply 2^(S_j+j+d_j) divides P_j.
For j>0, A_j is coprime to 3, so the pair (3^S_j,A_j) is primitive.
Its positive-cone bound is

    Q_j=2^(S_j+j+d_j)/(3^S_j+A_j).

Moreover

    A_(j+1)/3^S_(j+1)-A_j/3^S_j
      =2^(S_(j+1)+j)/3^S_(j+1),

whose sum converges because S_j grows geometrically. Therefore

    log2 Q_j=d_j-(log2 3-1)S_j+j-O(1).

For r>log2 3 this tends to infinity and excludes an integer realizer
in this subclass. For r<log2 3 it tends to minus infinity and this raw
certificate gives no exclusion. Products merely add their primitive
margins; they supply no automatic repair to the negative-margin case.

The exact tests use r=3/2 and r=8/5, with integer recursions through
j=19. Their displayed last margins are about -890.805 and 626.689 bits,
respectively. These numerical values illustrate the asymptotic proof;
no extrapolation from the finite table establishes it. The subclass
exclusion does not transfer to arbitrary H1 or to shallow-burst words.

This distinction helps choose the next input in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|whole-target sketch]]:
actual carries and the exact word rule must supply the missing gain,
not a false universal gap-to-prefix ratio.
