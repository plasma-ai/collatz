---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/periodic_coverage
title: Periodic-past coverage with its full coefficient cost
desc: Every finite P5 past has a periodic dictionary entry, but a primitive unrepeated past gives C equal to endpoint minus root.
tags: []
sources: []
created: 2026-10-27T09:08:46Z
updated: 2026-10-27T15:00:49Z
---

# Periodic-past coverage with its full coefficient cost

***

Take one actual positive P5 past from r to z with chronological word w=u^n,
where u is primitive and may equal w. Put

```text
t=sum_(d in u)(d+1), o=sum_(d in u)d, E=E_u,
Q=3^o-2^t > 0.
```

Composing the same affine map n times gives

```text
3^(no)(Q*r+E)=2^(nt)(Q*z+E).
```

Coprimality of the powers of two and three gives a positive integer C with

```text
Q*r+E=C*2^(nt),       Q*z+E=C*3^(no).               (1)
```

This derives the periodic family from the same literal root. C is fixed
at every future cut of that endpoint. It supplies exact algebraic coverage
of all finite pasts when arbitrary u and C are admitted.

For n=1, subtract the two equations in (1) to obtain C=z-r. There is
then no repeated-word compression. For a primitive word of increasing
length, r/z<=(8/9)^|u|, so C/z tends to one. If the past ends at a first
threshold crossing, its odd count lies between K_b and K_b+2 and 3^o
is comparable to z. The coefficient height is therefore of the same
leading order as the endpoint's power height. A theorem for fixed small
periods or fixed small C cannot absorb this stratum without paying it.

An exact primitive witness is

```text
z=12136127013995074894872572,
r=15769285956287090538216,
C=12120357728038787804334356,
u=3323222333222322333222,
n=1, t=76, o=54.
```

Both C and z have 84 bits. The evidence replays the whole greedy past,
checks primitivity and (1), and tests its actual future of time 23.
This is a finite height example, not an asymptotic exclusion.

## Canonical coefficient at a literal boundary

For a first boundary, [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|L4758 strengthens the dictionary to a unique coefficient residue]]:

```text
4<=r<2^(nt),  Q/54<C<Q,  4 divides C,
C=[E*2^(-nt)]_Q.
```

This removes an independent coefficient choice for each fixed word and
repetition count. It does not remove the leading height when u grows.
[[theory/g2_divergence/L4759_literal_233_boundary_exclusion/_index|The complete 233 cycle excludes every literal boundary in that family]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/periodic_classes|complete 23 and 223 lists]] leave four
progressions, including the literal C=940,n=213 test. The all-n bounds
on those progressions remain open.

## Literal first-boundary tests

At each endpoint let s=past(z)-K_b(z), d be the maximizing predecessor's
depth, kappa=K_b(z)-K_b(predecessor), delta=b(z)-b(predecessor), and
e=v_2(z). Retain all these guards; a ternary residue alone is not a
boundary. The same instrument as
[[theory/g2_divergence/L4750_joint_cut_lattice_height/_index|L4750]]
uses (lambda,c,gamma,P)=(Q,C,E,3^(no)). The six exact inputs give:

| u | n | C | t/o | (s,d,kappa,delta,e) | accepted P5 future |
| --- | ---: | ---: | --- | --- | --- |
| 23 | 58 | 68 | 7/5 | (0,3,0,0,3) | empty |
| 23 | 59 | 76 | 7/5 | (0,3,0,0,3) | empty |
| 223 | 151 | 268 | 10/7 | (0,3,1,1,3) | 33 |
| 223 | 149 | 352 | 10/7 | (0,3,1,1,2) | 23 |
| 233 | 33 | 2512 | 11/8 | (0,3,0,1,2) | empty |
| 233 | 37 | 2044 | 11/8 | (0,3,0,1,3) | empty |

The empty futures supply only their initial cut; they are not evidence of
a multi-cut separation. The two nonempty 223 histories supply actual pairs.
No comparison joins endpoints with different n or C.

The exact powers have accepted words 3232 at a=40806 (T=14,O=10)
and 2232232 at a=1778076 (T=23,O=16). At a=40806 one may also
retain the original root R=(28*16^a-8)/11 and its literal past 3^a2.
With (lambda,c,gamma,P)=(11,28,8,16^a), each past cut after j threes
has D_j=-8*16^j. The same lattice identities hold through the past,
the original endpoint and its future. Keeping both ends preserves the
power but does not defeat the height lower bound.

**Standing and gap.** The fully charged dictionary is proved at author
standing. Separation uniform in growing primitive u and C is open.
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101's finite-cylinder constructions with changing parameters]]
do not give fixed-parameter future bounds. Likewise
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024's runwise bounds]]
do not cover arbitrary switching of one fixed parameter. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|literal evidence]]
reconstructs all six periodic pairs and the original-root power test.
