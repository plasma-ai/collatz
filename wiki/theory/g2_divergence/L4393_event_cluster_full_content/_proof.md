---
name: theory/g2_divergence/L4393_event_cluster_full_content/_proof
title: "Proof: Finite event clusters have one complete primitive direction"
desc: "A zero-sum completion supported on one common boundary cluster has only its boundary primitive direction; the full content removes every scalar gain."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Finite event clusters have one complete primitive direction

***

## Conventions

Use the positive shortcut map x odd ->(3x+1)/2, x even ->x/2, and z=x+1.
The prefix identity is 2^t z_t=3^O(t)z_0+E_t. Put P_t=3^O(t),
c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)), k_t=O(t)-ell_t.
At a common refinement h>=0 use J_t=ell_t-h in [0,O(t)],
M_t=3^J_t, r_t=z_t mod M_t, u_t=(z_t-r_t)/M_t.
Original pd means a suffix maximum of 3v_2(z_t)-2t over the whole future.
For finite horizon N put xi_N=z_0+c_N and f_t=(P_t/2^t)(c_N-c_t).
For selected starts align v_i(s)=3^(Omega_s-k_(t_i+s)+k_(t_i))u_(t_i+s),
where Omega_s is the maximum modified count on the stated start set.
The innovation row is delta_s=2v(s+1)-3^(Omega_(s+1)-Omega_s)v(s).
For a selected vector N_s=gamma.v(s), T=max starts,
A=sum gamma_i 3^(h+k_(t_i))2^(T-t_i), B=2^T N_0-z_0 A.
Full primitive division always uses gcd(A,B); zero evaluation is never
assigned a finite precision or consumed.

## Argument

At an event write J=ell_t-h, M=3^J. Let
k^ev=M-(z_t mod M), the least positive distance to the next boundary.
Then 1<=k^ev<=f_t and z_t=qM-k^ev, with
q=u_t+1<=3^(h+1)z_0. If f_t<M this is the unique k in
[1,f_t] with that congruence. If f_t>=M other choices can occur.

The equivalent shadow condition is exactly

```text
frac(3^(h+k_t)xi_N/2^t) < f_t/M.
```

For f_t<M subtract the crossed integer; for f_t>=M both sides
of the event equivalence are automatic. No uniform bound on k^ev
has been proved: k^ev<=f_t is all that is available. Even a finite
total deposit gives only f_t/z_t ->0, not a bounded tail. Thus the
E-fixed formulation with **both** q and k bounded introduces an
additional missing hypothesis. Use the congruence, not an imprecise
description of where a run of ternary 2s starts at a digit boundary.

For two events t<t' with the same h and horizon, abbreviate their
distances by k,k', put D=t'-t and d=O(t')-O(t). Then

```text
2^D q'3^J' - 3^(d+J)q
       = 3^d(f_t-k)-2^D(f_t'-k').                       (C)
```

If the left side is zero, 2^D divides q. The relative deposit
equals 3^d k-2^D k', so z=-k obeys the same affine transport
and is congruent to z_t modulo 2^D. The parity-cylinder induction
shows that this negative integer follows the next D original branches
and ends at z=-k'. Necessarily D<=floor(log_2 q).

If the left side is nonzero it is an integer divisible by
3^min(J',d+J), proving

```text
3^min(J',d+J) <= |3^d(f_t-k)-2^D(f_t'-k')|
              <= 3^d f_t+2^D f_t'.
```

These alternatives follow without a tail-rate assumption. A quantitative separation of
different clusters requires additional level and tail bounds; the
'roughly J log_2 3' reading is not a theorem. The negative integer
need not lie in one of the listed negative cycles unless that finite
co-orbit has actually been checked.

## One cluster has one full primitive image

For an event at t define its integral boundary pair

```text
C_t=(A_t,B_t)
   =(3^(O(t)-J_t), (E_t+2^t k_t^ev)/3^J_t),
C_t(z_0)=2^t q_t.
```

Integrality follows from the full prefix identity and
z_t+k_t^ev=q_t3^J_t. Both entries are positive, and their gcd is
a power of three.

Two events are in the same cluster precisely when (C)'s left side
vanishes, equivalently when their boundary parameters

```text
beta_t=q_t2^t/3^(h+k_t)=z_0+B_t/A_t
```

are equal. This is an equivalence relation even for nonconsecutive
events. It is also equivalent to det(C_t,C_t')=0. Every pair in
a cluster is a positive integer multiple d_t of one positive primitive
pair C_*; the factors d_t are powers of three. Its primitive precision
is constant, since t+v_2(q_t) is constant in the zero case of (C)
and there is no dyadic content in C_t.

Now keep the **actual normalized quotient pair**, not just the boundary:

```text
F_t=(A_t,(E_t-2^t r_t)/3^J_t)=C_t-(0,2^t).
```

At a common endpoint T, for integer weights supported on one cluster
with sum gamma_t=0,

```text
sum_t gamma_t 2^(T-t) F_t
  =sum_t gamma_t 2^(T-t) C_t
  =(sum_t gamma_t 2^(T-t)d_t) C_*.
```

The zero sum cancels the complete constant offset
(0,2^T sum gamma_t). Thus either the whole polynomial vanishes,
or its fully primitive pair is +/-C_*, with the same primitive
precision as any boundary pair in that cluster. Additional scalar
divisibility is entirely lost to content. Combining more starts inside
one cluster buys neither a new primitive direction nor more precision.

**Scope:** every initial selected start must be in this one boundary
cluster, with a common refinement and the stated zero sum. The result
does not cover a bank just because some interior shifted positions are
events, nor added non-cluster/clean columns, uncorrected variable
refinements or nonzero-sum targets. It blocks the simple E-cluster
repair, not all of S1/S2.

The exact test checks 4,399 event pairs from three completed positive
orbits with a common horizon per case, retaining 1<=k<=f<M.
The 2,444 same-cluster pairs are checked for common primitive pair,
common precision, and the full original quotient difference with
gamma=(1,-1). All these sourceful differences reduce to +/-C_*.

### Across clusters the direct three-event elimination is zero

For three complete pairs the determinant relation is

```text
det(C_2,C_3)C_1+det(C_3,C_1)C_2+det(C_1,C_2)C_3=(0,0).
```

The naive elimination of the common real parameter and both boundary
coefficients therefore yields a zero polynomial, not a nonzero
original-seed certificate. On x_0=27, h=0, N=32, at event times
(9,11,14), the boundary pairs are

```text
(729,580), (2187,2252), (19683,22316),
12(729,580)-13(2187,2252)+(19683,22316)=(0,0).
```

The same-index evaluation vanishes exactly. This defeats counting that
specific elimination as a supplier, not every three-column choice.
Leaving a nonzero target or adding other columns restores the selected
height problem. This determinant relation is not silently identified
with a sum-zero GAPS selector at a common endpoint.

Nor does telescoping (C) create a fixed-coefficient S-unit equation for
free. The distances k and intervening deposits remain in coefficients,
or eliminating them cancels the whole polynomial. A group-count or
Subspace argument would still need the full charges and nondegeneracy
hypotheses. No such external theorem is imported in this attack.
