---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/parameter_covers
title: Exact parameter covers and literal periodic boundaries
desc: A scaled dyadic isometry gives complete finite covers at fixed original parameters, and three low-residue classes have uniform immediate exits.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Exact parameter covers and literal periodic boundaries

***

**Standing.** The lifting identity is proved algebraically. The displayed
finite covers are author-recorded, computation-backed results. Their
bounded ranges do not imply an infinite-parameter separation theorem.
The three immediate-exit classes have the separate uniform proof
[[theory/g2_divergence/L4756_periodic_endpoint_immediate_exits/_index|L4756]].

## A parameter tree with a fixed source

Consider a positive ordinary integer progression
Z(j)=(C B^j-E)/Q, j>=0, with B=1 modulo four and
s=v_2(C)+v_2(B-1)-v_2(Q)>=0. For distinct j,j',

```text
v_2(Z(j)-Z(j'))=s+v_2(j-j').                           (1)
```

Thus the parameter classes modulo 2^m map bijectively onto the one
allowed dyadic residue ball modulo 2^(s+m). A literal departure word
of time T gives one root congruence modulo 2^T, so it determines
zero or one parameter class modulo 2^max(T-s,0). The tree explicitly
tests every extension lift. Every cut in a branch uses the same j.

For 0<=j<=J, stop refining a class when its modulus exceeds J.
It then has at most one parameter; exact modular replay determines its
future or explicitly reports it unresolved. Classes that exit earlier
are discharged as whole groups. Any small parameter whose comparison
threshold could precede this stopping precision is replayed separately.
All finite assertions below have no unresolved leaves.

For Z_a, the progression is a=10j+6, C=7*3^20, B=3^30,
E=7,Q=22,s=2. The complete cover through a=10^20 is
[[theory/g2_divergence/L4757_finite_exact_power_cover/_index|L4757]].
Its maximum future is 88 at a=83595597297259039846; all admissible
parameters satisfy fut(Z_a)<4a. Two additional exact-power fixtures have
accepted words 3232 and 2232232, at a=40806 and 1778076.

## Fixed periodic-past progressions

For a primitive word u put t=sum(d+1), o=sum(d), E=E_u,
A=3^o,Q=A-2^t. The root and endpoint are

```text
R_n=(C2^(nt)-E)/Q,  Y_n=(C A^n-E)/Q.                    (2)
```

Fix a progression n=n_0+hj ensuring integrality and A^h=1 modulo
four. Formula (1) applies with C_eff=C A^n_0 and B=A^h.
The six progressions are

| u | C | n_0 | h | s | Y_n modulo 2^s | Next block information |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 23 | 68 | 14 | 44 | 6 | 40 | f_3(Y)=0 modulo 4 |
| 23 | 76 | 15 | 44 | 6 | 8 | f_3(Y)=2 modulo 4 |
| 223 | 268 | 151 | 166 | 5 | 8 | f_3(Y) is even |
| 223 | 352 | 149 | 166 | 8 | 92 | f_2(Y)=8 modulo 32 |
| 233 | 2512 | 33 | 47 | 9 | 44 | f_2(Y)=50 modulo 64 |
| 233 | 2044 | 37 | 47 | 7 | 88 | f_3(Y)=5 modulo 8 |

Here j>=0. The 223 rows specify parity progressions, not all integral
n. The ratios t/o are respectively 7/5,10/7,11/8. The three rows
C=76,2512,2044 exit immediately for every displayed n by L4756.
The remaining rows have complete covers through n=10^18, with maxima

| u,C | Greatest fut(Y_n) | A parameter attaining it | Accepted word |
| --- | ---: | ---: | --- |
| 23,68 | 79 | 561455610111225250 | 33332322322322223222332 |
| 223,268 | 73 | 311451038269003379 | 32332333333232223323 |
| 223,352 | 75 | 763007017030369841 | 2332323322322232322322 |

Every parameter in all six finite ranges satisfies fut(Y_n)<nt.
The quantity nt is not silently identified with a slope-two root
threshold: the coefficient C changes the root height by an additive
constant in the logarithm. No later return after a P5 exit is excluded.

## Literal first-boundary guards

The named small fixtures were separately replayed through their complete
ordinary past, greedy root and first boundary. In the guard notation
(s,d,kappa,delta,e) of
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|the boundary reduction]],
the results are

| u | n,C | Guard | Accepted future |
| --- | --- | --- | --- |
| 23 | 58,68 | (0,3,0,0,3) | empty |
| 23 | 59,76 | (0,3,0,0,3) | empty |
| 223 | 151,268 | (0,3,1,1,3) | 33, time 8 |
| 223 | 149,352 | (0,3,1,1,2) | 23, time 7 |
| 233 | 33,2512 | (0,3,0,1,2) | empty |
| 233 | 37,2044 | (0,3,0,1,3) | empty |

Their integrality and guards are recomputed by the
[evidence](evidence/_index.md). All roots, past cuts and future cuts in a
fixture use one fixed u,n,C. The finite cover does not assert these
guards for every parameter in a row.

The exact dictionary for arbitrary pasts still permits n=1 and
C=endpoint-root, as explained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/periodic_coverage|the coverage calculation]].
Its growing coefficient and period costs prevent the displayed fixed
families from covering unrestricted boundaries at their old heights.
