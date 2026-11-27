---
name: theory/g2_divergence/L4100_good_root_boundary_reduction/_proof
title: Proof of the good-root boundary reduction
desc: |
  Positive inverse descent gives exact rooted boundary histories and the conditional logarithmic sandwich.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Proof of the good-root boundary reduction

***

All statements use the conventions of
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]].
Write K(z)=K_b(z). A complete block has time d+1 and odd count d.

## Greedy maximality and descent

Every admissible u=g_d(z) has exact valuation d and satisfies
`z/2<u<z`. The inequalities follow directly for d=2,3 and z>=4.
Thus every inverse history is finite. If both inverses exist, then
`g_2(z)=(3/2)g_3(z)` is divisible by three. It has no admissible
predecessor, since `2g_2(z)-1` is not divisible by three. That branch
has total odd count two; the depth-three branch already has count
at least three. The maximizing choice is therefore unique, with

```text
past(z)=d+past(g_d(z))
```

on the greedy edge, and past(z)=0 if there is no edge.

Since `z/2<u<z`, the band decrement delta is zero or one.
The threshold increases by zero or one when a band increases by one,
because `log_3(2)<1`. Hence `0<=kappa<=delta<=1`. Define
`sigma_P(z)=past(z)-K(z)` and `sigma_F(z)=fut(z)-b(z)-1`.
On the greedy edge,

```text
sigma_P(u)=sigma_P(z)-d+kappa,
sigma_F(u)=sigma_F(z)+d+1+delta.
```

The second identity uses the actual forward block from u to z, with
both endpoints in D. It remains valid for infinite future by the
corresponding inequalities. A full hit therefore remains full under
greedy descent until its predecessor fails the past condition. A root
has negative past surplus, so finite descent reaches a full boundary.
A boundary has `0<=s<d-kappa`: eight triples (s,d,kappa), thirteen
quadruples after delta, and 26 classes after e=v_2(z).

## Roots and first crossings

Every forward P5 image is two modulo three. The only depth-two edge
that could lose a greedy comparison has its predecessor divisible
by three. It follows that every forward chain from a good root is
its greedy chain. Conversely a nontrivial greedy chain cannot start
at a depth-two root divisible by three: the competing depth-three
predecessor of its first image would be `2rho/3>=8` and would win.
These facts prove that all boundaries have good roots.

For a good root rho and its valid j-th forward anchor write

```text
J_j=sum_(i<j)(d_i+1),  O_j=sum_(i<j)d_i,
P_j=3^O_j/2^J_j,
z_j=P_j(rho+sigma_j).
```

The affine recurrence is `z_(j+1)=lambda_(d_j)z_j+1/2`, where
`lambda_d=3^d/2^(d+1)>=9/8`. Hence

```text
sigma_j=(1/2)sum_(i=1)^j P_i^(-1),  0<=sigma_j<4.
```

Past surplus starts negative and rises by `d-kappa>=1` on each
edge. Its first nonnegative index j_* is unique if it occurs before
exit. Conversely every boundary is such a first crossing, because
all earlier surpluses are smaller. This proves the bijection.

At the crossing, `fut(z_*)=fut(rho)-J_*`. Since future time is an
integer or infinity, a full boundary is exactly
`fut(rho)>=J_*+b(z_*)+1`. This is the asserted equivalence.

## Quantitative sandwich, including roots without a crossing

Put `eta_minus=(2log_2(3)-3)/3` and
`eta_plus=(3log_2(3)-4)/4`. Then

```text
eta_minus J_j <= log_2 P_j <= eta_plus J_j.
```

A crossing means `3^O_j>2^(b(z_j)+1)`, and therefore implies
`2^J_j>rho+sigma_j`. Conversely, `2^J_j>2(rho+4)` implies a
crossing because `2^(b(z_j)+1)<=2z_j`. The preceding valid anchor
fails to cross, and the next block costs at most four units. Thus

```text
log_2 rho < J_* <= log_2(rho+4)+5,
Theta(rho)>(2+eta_minus)log_2 rho.
```

For the second inequality use `b(z_*)+1>log_2 z_*` and
`log_2 z_*>=log_2 rho+eta_minus J_*`. The sufficient root bound
in the statement now implies the absence of full boundaries.

Assume that absence. For a good root with a crossing,

```text
fut(rho) <= J_*+b(z_*)
          <= (1+eta_plus)J_*+log_2(rho+4)
          <= (2+eta_plus)log_2(rho+4)+5(1+eta_plus)
          <  (2+eta_plus)log_2(rho+4)+6.
```

Here `5(1+eta_plus)<6`. If a good root has no crossing, every
valid time J satisfies `2^J<=2(rho+4)`. An infinite chain would
have unbounded J, so its future is finite and
`fut(rho)<=log_2(rho+4)+1`. No undefined crossing index is used.

For a bad root rho, the first block has depth two. If it exits,
fut(rho)=0. Otherwise let y be its image and r the good greedy root
of y. The competing predecessor `2rho/3` gives `r<=2rho/3`, and
the path from r to y has time at least four. Consequently

```text
fut(rho)=3+fut(y)<=fut(r)-1.
```

The bound for r gives the same bound, with constant six, for rho.
Finally any nonroot z lies after its good greedy root r, with
`fut(z)<=fut(r)` and `r<z`. This proves the statement for every z.
In particular the absence excludes infinite positive P5 chains.
The converse from qualitative exclusion is not proved.

## Exact word classification

Build a backward word from z, recording
`rho=(2^J z-C)/3^O`. Appending an inverse of depth d updates

```text
(J,O,C) -> (J+d+1,O+d,2^(d+1)C+2^d*3^O).
```

At a boundary `O=K(z)+s`, with `0<=s<=2`. Since

```text
z<2^(b(z)+1)<3^O<27*2^(b(z)+1)<=54z,
```

its only possible positive endpoint is the least residue
`z=C*2^(-J) mod 3^O`, and `1/54<z/3^O<1`.
For each word this is one candidate, not a claim that the candidate
is legal. Test D, positive integral inverses, the terminal root,
greedy maximality, and the boundary inequality. These conditions
are necessary and sufficient and cover every finite boundary
history. They do not bound its number of runs.

The literal benchmarks are:

| z | root | forward greedy word | (s,d,kappa,delta,e) | fut |
|---:|---:|---|---|---:|
| 1292 | 604 | 232 | (0,2,0,0,2) | 0 |
| 14756 | 6140 | 2223 | (0,3,0,0,2) | 0 |
| 1109431400 | 42705640 | 3333332 | (0,2,1,1,3) | 0 |

## Integrality and controls

Strict descent is on positive integers, so it terminates at one
literal root. No compactness, density of formal words, or rational
realizer replaces this argument. For 3x-1, in coordinate z=x-1,
`g_2(4)=4`; the positive cycle defeats strict inverse descent.
For 5x+1 the coordinate is `z=3x+1`, with lattice `z=1 mod 3`.
Replacing three by five gives forward multipliers 25/8 and 125/16:
the inverse bound `z/2<u` and the 26-class conclusion fail. Greedy
maximality alone transfers, because the losing depth-two inverse
is divisible by five. These reductions prove no exclusion for either
control and no distinction sufficient to settle the Collatz target.
