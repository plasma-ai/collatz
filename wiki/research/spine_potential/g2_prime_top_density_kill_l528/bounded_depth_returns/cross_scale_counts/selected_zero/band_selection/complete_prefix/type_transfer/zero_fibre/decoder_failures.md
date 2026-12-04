---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/decoder_failures
title: "Why interval and short decoder relaxations fail"
desc: |
  Literal complete-future examples pass range and terminal guards but fail later discrete carry membership.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Why interval and short decoder relaxations fail

***

The complete membership test is proved by [[theory/g2_divergence/L4978_p5_normalized_carry_decoder/_index|L4978]]. The following failures concern stated relaxations of that test.

The first cheap proposal was to replace the discrete carry membership in
L4978 by the interval (N8). Its initial test gives many false positives.
Freezing the last letter, checking its first crossing and canonical guard,
and using its tighter residual type interval does not repair the problem.

An exact counterexample to this stronger relaxation is

```text
b=27, z=183899228, u=5108312,
future word=(2,3,3,2,2,2,3,3), terminal=2388719336,
past type A=3,B=4, J=25,K=18,
v=3981872, z_old=15927484,
Dtarget=25402928 in [21685760,30876795].
```

The proposed oldest point has depth two, is not divisible by three, and
lies in the original common interval [11624578,23249154]. Its last letter
two satisfies the original first-crossing cut. After removing that frozen
last letter, the residual 3175366 lies in the tighter full-type interval
[2710720,3430755] for (A,B)=(2,4). But it is even and equals 6 modulo 8.
It can be neither a last-two carry nor an odd last-three carry. There is
no such complete word. The actual source passes the full future and
interior guards; the failure is exactly missing discrete carry membership.

The repaired complete decoder was then tested, rather than stopping with
this counterexample. It reproduces all actual pasts on the union of the
known complete P* and the lattice-restricted complete F* at the same five
labels. The generators independently prove completeness of those inputs.

```text
b                       12   18   27    40     60
|F*|                     2    1   19   188   9601
|Fbar|                   0    0    5    21   1085
|P*|                     0    2    6    71   1550
range-only typed pairs   0    0    9    52   6585
frozen-last false pairs  0    0    1     9    698
complete zero hits       0    0    0     0      0
```

The last two nonzero rows are counts of proposed typed candidates, not
ordinary intersections. They cannot be used as N_b or as word-free hit
bounds. The checker separately verifies the full signed decomposition
(N3), (N4) on three refinement paths, and the retained nonzero edge.

A fixed small number of oldest-end decoder checks is not enough even in
these data. At b=60, z=1894678419396876008 and type (A,B)=(11,6), the
candidate has J=57,K=40, oldest=22459240852957864 and
Dtarget=852055792243405939. All frozen-last and original common-interval
guards hold. The oldest-end letters 3,2,2,2,3 pass their binary guards and
remaining-type intervals. Removing the next letter, which is two, gives

```text
remaining type (7,4), residual=204434588014,
allowed remaining interval [88824872960,202582651995],
```

and fails. The entire original future word and terminal are retained with
this fixture in the fresh evidence output. This refutes a five-check shortcut; it
does not refute every possible constant-depth oldest-end estimate. No
uniform oldest-end cutoff is proved or asserted.
