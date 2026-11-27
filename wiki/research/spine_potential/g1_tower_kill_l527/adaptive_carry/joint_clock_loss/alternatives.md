---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/alternatives
desc: Logarithmic-window concentration, exact residue and lattice tests, and the missing pointwise arithmetic estimates.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/alternatives

***

These are tested alternatives within the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint-clock
sketch]]. Their finite calculations do not supply the estimate for growing
support. The notation a=log_2(3), p=(a-1)/a and R_epsilon is as there.

## What the fixed-term input already forces

Fix epsilon>0 with p+epsilon<2/5 and a fixed count k of future pd
anchors. Starting at a sufficiently late pd anchor c, let N be the time
between its exit and the kth future pd exit, F the sum of those future
depths, and

```text
H=(1+epsilon)log_2 m_c+epsilon a d_c+c(k,epsilon),
gamma=1-3a/5-a epsilon>0.
```

L1452 and L1453 give 2N/5<F<=(p+epsilon)N+H/a. Thus
N<=H/gamma and F<=2H/(5gamma). Since
c^(k)-c=N+d_c-d_(c^(k)), its bound has coefficients
(1+epsilon)/gamma on log_2 m_c and 1+epsilon a/gamma on d_c.
For a sufficiently small fixed epsilon these are both below 21; the
corresponding F coefficients are below 41/5. These strict inequalities
follow, for example, from 3^41<2^65.

Consequently, for every fixed k, all sufficiently late pd anchors c have
k following pd anchors before c+21 log_2(x_c+1), and those future
depths sum to at most (41/5)log_2(x_c+1)+C_k. The number in that
window therefore tends to infinity. To compare a small future depth with
its own state height, choose c to be a future minimum of x among pd
anchors; such c are cofinal because the orbit diverges. Averaging over
arbitrarily large fixed k then gives

```text
liminf_(pd anchors c) d_c/log_2(x_c+1)=0.
```

This is not uniform diffuseness of every run or every fixed collection
of depths in every prefix. In particular it does not justify dropping
the uncovered-depth charge of L3782 on all H1 chains.

## Word count is not a small-residue estimate

For a complete prescribed word the least positive initial bank is obtained
from its affine row by

```text
M=(2^K-E)3^(-D) modulo 2^(K+1),       0<M<2^(K+1).
```

The extra bit makes the endpoint bank odd. The ordinary parity-cylinder
construction provides an independent way to recover the same realizer.
The evidence enumerates stretches of length at most four starting and
ending with zero. There are eight choices; with each subsequent depth in
{s,s+1}, the count is 16^k. Its full domain has 1,933,312 finite words
over the seven documented grids. Numerical losses are diagnostic, not
certified estimates of extrema. One concrete input in the
depth-{3,4}, k=5 grid is M=1343, depths (3,4,4,3,4,4), stretches
(0010,000,00,010,0), with K=32, D=20 and X=4685809319936.

The missing step is pointwise: counting residues says nothing about their
smallest positive representative or whether one fixed integer survives
nested cylinders. A bound
log_2 M>=K-sum log_2 A_i-epsilon log_2 X-O(k) is exactly the needed
loss estimate in residue coordinates. Its reformulation and finite tests
give no proof, and an almost-everywhere estimate would not decide the
original positive integer.

## Exact coefficient lattice, still growing dimension

Put n=k+1, a_vec=(3^D,3^alpha_0 2^beta_0,...),
c_vec=(M,A_0,...), and

```text
Lambda={z in Z^n:a_vec dot z=0 modulo 2^K},
B={z in R^n:|z_i|<=c_vec_i}.
```

The positive vector c_vec belongs to Lambda, so the first successive
minimum is at most one. Since the first coefficient is odd,
det Lambda=2^K. A basis consists of (2^K,0,...) and
(-a_i/a_0 modulo 2^K,e_i) for i>0. Scaling coordinate i by
W/c_vec_i, W=lcm(c_vec_i), makes an integer lattice and a cube.
The evidence checks exact rational LLL transformations, unimodularity
and all unscaled congruences. Its sorted sup norms are upper bounds for
the successive minima, not exact minima.

Minkowski's second theorem gives, with R_0=K-sum_i log_2 c_vec_i,

```text
R_0-log_2(n!) <= sum_i log_2 lambda_i <= R_0.
```

An upper loss bound would therefore require control of the product of
the minima after paying the factorial term. The known positive vector
supplies only one minimum. Neighboring-carry relations cost depth-size
coefficients per reset, rather than o(s). No bound for the remaining
independent short vectors is proved. The ramp, shallow-burst and fixed
seed tests leave this input open.

## Exact failure scopes

The unrestricted positive smooth-sum inequality is false by L1457, but its
arbitrary exponents do not automatically satisfy both joint-clock
increments of an actual reset chain. Raw grouping and prefix-only restart
savings are constrained by L1459-L1460. L3782 shows precisely why general
tolls require an extra cancellation charge. L3780 pays and removes that
charge in its full normalized representation, so the earlier failures do
not close the present route.

The open supplier must concern actual word-derived rows with their original
source fixed. Testing an unrelated smooth sum, a finite family with changing
sources, or an unpaid moving bank does not refute it. Conversely, target
equivalence and favorable finite counts do not prove it.
