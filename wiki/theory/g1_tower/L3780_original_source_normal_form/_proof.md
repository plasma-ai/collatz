---
name: theory/g1_tower/L3780_original_source_normal_form/_proof
desc: Complete-toll normalization, original-prefix cutoff, and paid source absorption.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3780_original_source_normal_form/_proof

***

All logarithms are to base two, and a=log_2(3). For a positive integer
shortcut orbit, put y=x+1. An odd letter sends y to 3y/2 and an even
letter sends y to (y+1)/2. An anchor starts a maximal odd run of depth
d=v2(y), has positive odd bank m=y/2^d, and exits after d letters.

Between one selected exit and the next selected anchor retain the complete
stretch, including all shallow runs. Its length is G, its odd-letter count
is o, and its map is (3^o y+A)/2^G. The stretch starts and ends with an
even letter, so A is positive odd. Retaining the first even contribution
and the last even contribution separately gives

```text
A >= 3^o,                 A >= 2^(G-1).
```

In particular the consecutive selected banks satisfy

```text
2^K_i m_(i+1)=3^D_i m_i+A_i,
D_i=d_i+o_i,   K_i=G_i+d_(i+1).
```

Eliminate every intermediate bank, without changing the original M=m_0:

```text
X=2^K m_k=3^D M+sum_(i=0..k-1)t_i,
t_i=2^beta_i 3^alpha_i A_i,
alpha_i=sum_(h>i)D_h,       beta_i=sum_(h<i)K_h.       (1)
```

The positive integers K_i make the beta_i strictly increase. Therefore any
consecutive toll block [l,r] has dyadic valuation exactly beta_l.

## Paid normalization of the complete tolls

Start with singleton blocks in chronological order. Merge adjacent blocks
whenever their exact ternary phases satisfy q_left<=q_right. Recheck the
preceding boundary after a merge. There are at most k-1 merges. At the
end the block phases strictly decrease.

Every block [l,r] created in this procedure has phase q_[l,r]>=alpha_l.
This holds for a singleton. At an allowed merge the new valuation is at
least q_left, so it preserves the invariant for the new first index.
Write its exact sum as 2^beta_l 3^q C_[l,r], with C_[l,r] positive and
coprime to 6.

Assume all internal depths d_1,...,d_(k-1) are at least s>=2. Set
rho_s=2(2/3)^s<1 and B_s=(1-rho_s)^(-1)<=9. For l<=i<=r, division by
the full toll product and the block's extracted powers gives

```text
t_i/(2^beta_l 3^q product_(h=l..r)A_h)
 <= product_(h=l..i-1) 2^(G_h+d_(h+1))
                         /(3^(d_(h+1)+o_(h+1)) A_h)
 <= product_(h=l..i-1) 2(2/3)^d_(h+1)
 <= rho_s^(i-l).
```

The first inequality uses q>=alpha_l and drops toll factors after i,
which are at least one. The second uses A_h>=2^(G_h-1) and o_(h+1)>=0.
Summation proves

```text
C_[l,r] <= B_s product_(h=l..r)A_h.                  (2)
```

A singleton satisfies the stronger bound C_[l,l]<=A_l. The blocks are
disjoint, so their product pays every raw toll once. This argument supplies
the normalization bound directly; no assumption about small moving targets
or a constant uniform in the block count enters it.

## The original source bounds the high-phase prefix

Put w=v3(M), c=out(M)=M/3^w and P=D+w. By strict order, the normalized
blocks with phase at least P form an initial segment. Let their union be
the raw indices 0,...,J-1. If it is empty set J=0. Write
D_J=sum_(i<J)D_i and K_J=sum_(i<J)K_i. Their sum is
3^(D-D_J)E_J, where the actual complete prefix obeys

```text
2^K_J m_J=3^D_J M+E_J.                              (3)
```

For J>0, divisibility of every high block by 3^P implies
v3(E_J)>=D_J+w and then v3(m_J)>=D_J+w. Ordinary positive integrality
now gives m_J>=3^(D_J+w).

Let lambda_J=log(1+E_J/(3^D_J M)). Multiplying the exact y maps over
that same complete prefix expresses lambda_J as a sum of
log(1+1/y_t) over its even steps. Every even positive integer state has
x_t>=2, so y_t>=3 and each correction is at most log(4/3)=2-a.
There are sum_(i<J)(G_i-o_i) even steps, which is at most K_J by
definition. Thus lambda_J<=(2-a)K_J.

Substitution in (3) and the lower bound for m_J give

```text
2^K_J <= c 2^lambda_J,
(a-1)K_J <= log c,          3^K_J <= c 2^K_J.        (4)
```

The assertions also hold for J=0. In particular c=1 forbids any high
block. These inequalities use the one original positive integer; arbitrary
word realizations or freely changing banks do not give a uniform cutoff.

## Source excess before absorption

Partition the unsplit source and normalized blocks arbitrarily into positive
groups. A toll-only group has a unique least phase and hence zero excess
valuation. The source group can have excess only if it contains the unique
block of phase P and no block of smaller phase. All its selected blocks
then lie in the high prefix J.

Factor out 3^(D-D_J). The resulting positive integer Z is the original
3^D_J M plus a subset of the prefix tolls, so
Z<=3^D_J M+E_J. If Gamma is the excess above the minimum phase P, then
3^(D_J+w+Gamma)<=Z. Using (3)-(4) yields

```text
a Gamma <= log c+lambda_J <= log c/(a-1).            (5)
```

There is only one source group, so (5) bounds the total excess for every
partition. Since a>3/2 it also gives the convenient integer check
3^Gamma<=c^2. No bound on the raw group charge relative to the alpha_i is
asserted: (2) has already paid for those block phase changes.

## Absorbing the bounded prefix

Add all high blocks to the source. By (3) this is exactly
3^(D-D_J)2^K_J m_J. Every remaining block begins at beta>=K_J. Divide
the full identity by 2^q with q=K_J. The new source phase is
p_0=D-D_J+v3(m_J)>=D+w, while all remaining phases are strictly below
D+w and still strictly decrease. They retain their consecutive ancestry.

The new outside source coefficient satisfies

```text
C_0=out(m_J) <= m_J/3^(D_J+w)
              = c 2^(lambda_J-K_J) <= c.             (6)
```

For J=0, (6) holds with equality. Its proof for J>0 uses the positive
integral bank and the exact paid prefix; this is not an arbitrary restart.
The remaining block coefficients are unchanged by division by 2^q.
Multiplying (2) over those m blocks and using the discarded toll factors
A_i>=1 gives product C_j<=c B_s^m product A_i. The first remaining
block starts at beta=K_J, giving b_1=0; subsequent beta values strictly
increase. If all blocks are swallowed then J=k and K=q. Finally every
positive group in the full normalized list has a unique least ternary
phase, so its excess is zero.

## Verification scope and controls

This is an author-recorded proof. Exact finite witnesses check nontrivial
merges, high prefixes, source ties and the absorbed identity in the shared
evidence linked from the card. The theorem does not bound m.

Seed seven has original bank M=1 and no high-phase toll block, as (4)
requires. For 3x-1 the tolls change sign; the positive subset comparison
and the toll-product estimate cannot be transferred. For multiplier five,
the favorable ternary coefficient in the separate H1 closing argument
fails. A partial normal form alone excludes none of the cyclic controls.
