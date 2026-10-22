---
name: theory/g1_tower/L822_cascade_tower_seed_irrationality/_proof
title: "The cascade seed: a three-unit irrationality proof"
desc: |
  A run-end telescope, exact cascade geometry and a rational
  common-denominator estimate verify Corvaja–Zannier's fixed
  three-unit approximation theorem for the literal tower.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# The cascade seed: a three-unit irrationality proof

This is the author proof of
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]],
by Plasma AI. Its only non-elementary input is the published
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|exact-unit
specialization of Corvaja–Zannier (2002), Theorem 4]].
The [whole-conclusion review and passing grade](evidence/verify/_index.md)
independently examined this application and its exact source interface.
They do not assert a new independent verification of the source's entire
proof.

## 1. Well-defined word and seed identity

Use the card's L_i, kappa_i, D_{i,k}, u_{i,k} and R_i. For all i≥1,
`3L_i>kappa_i>=50`. While the recurrence runs, its D_{i,k} is
positive and the integer u decreases. It terminates at R_i≥1.
Writing D for one step and u,u' for its headrooms gives

```text
3u/5 - 4/5 <= u' <= 3u/5 + 4/5.                       (1)
```

Thus `u'-2 <= (3/5)(u-2)`. The stopping time satisfies R_i=O(i),
and the terminal headroom U_i:=u_{i,R_i} is O(i).
These estimates follow directly from exponential contraction and
`L_i=2^(i+4)`, `kappa_i=25(i+1)`. Each finite block is well-defined,
and their lengths tend to infinity. The word has one initial zero
and exactly one zero between positive one-runs.

Enumerate all its one-runs by j≥0. Let A_j be the start position,
d_j the length, E_j=A_j+d_j the exclusive endpoint, B_j the number
of preceding ones, and M_j=B_j+d_j. Define

```text
Y_j = 2^E_j/3^M_j.
```

The negative seed contribution of this run is

```text
sum_(l=0)^(d_j-1) 2^(A_j+l)/3^(B_j+l+1)
  = 2^A_j/3^B_j - Y_j.
```

Since A_0=1 and `A_(j+1)=E_j+1`, `B_(j+1)=M_j`, summing through
run J gives

```text
sum_(t<E_J) w*_t 2^t/3^O_(t+1)
  = 2 + sum_(j<J) Y_j - Y_J.
```

All E_j increase strictly. Passing to the 2-adic limit proves

```text
-nu(w*) = 2+F,       F=sum_(j>=0)Y_j.                  (2)
```

The constant 2 records the initial zero. Each Y_j has valuation E_j;
an infinite remainder after deletion of any finite set of terms
has a unique least valuation and is nonzero.

## 2. Positions of the three selected runs

Let n_i be the start of block i, t_i its anchor start, and
q_i=sum_(k=1)^R_i D_{i,k}. Telescoping the headroom recurrence gives

```text
2q_i = 3L_i-U_i-2R_i,
t_i-n_i = q_i+R_i+1 = (3L_i-U_i)/2+1,
n_(i+1)-n_i = (5L_i-U_i)/2+1.                         (3)
```

Here n_1=0. Since `sum_(h<i)L_h=L_i-32` and U_i=O(i),

```text
n_i=(5/2)L_i+O(i^2),      t_i=4L_i+O(i^2),
n_(i+1)=5L_i+O(i^2).                                   (4)
```

For sufficiently large i, the first two generated cascade lengths
exist, and (1) with the floor definition gives

```text
D_(i,1)=(3/5)L_i+O(1),
D_(i,2)=(9/25)L_i+O(1).                                (5)
```

They occur in reverse generation order. The last three one-runs
of block i are D_(i,2), D_(i,1), L_i. The start a_i of the first
of these satisfies

```text
a_i=t_i-D_(i,1)-D_(i,2)-2
   =(76/25)L_i+O(i^2).                                 (6)
```

The two subtracted units are the separating zero positions. All
three endpoints are at most n_(i+1). The next run is in block i+1;
its endpoint e_i therefore satisfies

```text
e_i >= n_(i+1)+1 = 5L_i+O(i^2).                        (7)
```

This lower bound is used only in its eventual sense. For example,
e_i≥(499/100)L_i for all sufficiently large i.

## 3. A real estimate for a hypothetical rational tail

Through block i there are
`sum_(h<=i)(R_h+1)=O(i^2)` zeros. At an endpoint E_j in that block,
E_j is comparable to 2^i for large i by (4), so

```text
E_j-M_j=O((log E_j)^2).
```

Consequently
`Y_j=(2/3)^E_j 3^(E_j-M_j)` decays exponentially at the real
place. Since the E_j are distinct positive integers, the real sum
of the positive Y_j converges. Its partial sums are bounded by
some constant C.

Suppose for contradiction that F=p/q is rational, with q>0. Let
k_i index the run starting at a_i, and put

```text
P_i=sum_(j<k_i)Y_j,        R_i^*=F-P_i,
b_i=number of ones strictly before a_i.
```

Every denominator of a term in P_i divides 3^b_i. Write
`P_i=A_i^*/3^b_i` with an integer A_i^* satisfying
`0<=A_i^*<=C 3^b_i`. Then

```text
R_i^* = (p 3^b_i-q A_i^*)/(q 3^b_i),
H(R_i^*) <= C_F 3^b_i <= C_F 3^a_i                    (8)
```

for a fixed C_F>0. Reduction of the fraction can only decrease its
height. There is no identification of the real sum with the
2-adic value F. Its real boundedness is used only to bound A_i^*.
R_i^* is nonzero by Section 1.

The exact inequality `3^5<2^8` gives log_2(3)<8/5. Combining
(6) and (8),

```text
log_2 H(R_i^*) <= (608/125)L_i+O(i^2).                 (9)
```

Each of the next three Y_j has height
`max(2^E_j,3^M_j)` and E_j≤n_(i+1). Hence

```text
sum_(j=k_i)^(k_i+2) log_2 H(Y_j) <= 24L_i+O(i^2).
```

In particular, eventually

```text
log_2 H(R_i^*) <= (49/10)L_i,
log_2 [H(R_i^*) product_(j=k_i)^(k_i+2) H(Y_j)] < 30L_i,
e_i >= (499/100)L_i.                                   (10)
```

All constants in these eventual bounds are fixed for the one word
and the hypothetical rational value.

## 4. Apply the finite-unit theorem

Take K=Q, v=2, and S containing infinity, 2, 3, and the primes
dividing q. For each sufficiently large i use N=3 and

```text
(w_0,w_1,w_2,w_3)=(-R_i^*,Y_(k_i),Y_(k_i+1),Y_(k_i+2)),
c_0=c_1=c_2=c_3=1,        δ=1/1000.
```

w_0 is an S-integer, and the other coordinates are exact S-units
of positive height. Their sum is the negative omitted infinite tail,
whose exact valuation is e_i. Equation (10) gives

```text
-log_2 |sum_(j=0)^3 w_j|_2
  = e_i >= (499/100)L_i
  > (493/100)L_i
  >= log_2 H(w_0)+δ sum_(j=0)^3 log_2 H(w_j).            (11)
```

Thus the theorem's strict smallness inequality holds.

Every subsum containing w_0 is the negative infinite remainder
after deletion of some of the three selected Y terms. It is
nonzero by the strict valuation order. The anchor endpoint is
n_(i+1), increasing with i, so the tuples are infinitely many
distinct tuples. The published theorem makes this impossible.
Therefore F, and by (2) nu(w*), is irrational.

The raw asymptotic margin before the freely small δ penalty is

```text
5-(8/5)(76/25)=17/125>0.
```

It prices a moving rational tail and three units. It does not
contradict the failure of the single-truncation height ratio.
The argument uses K=Q; (8) is not an arbitrary-number-field
estimate that would prove transcendence.

## 5. Integer-orbit consequence and scope

For the shortcut map T(x)=x/2 on even integers and
T(x)=(3x+1)/2 on odd integers, direct iteration gives

```text
m = 2^n T^n(m)/3^O_n
    - sum_(t<n) w_t 2^t/3^O_(t+1).
```

If m and its iterates are nonnegative integers, the first term
tends to zero in Q_2. Its parity word must therefore have seed m.
The irrational seed just proved cannot arise in this way.

No DIV*/H1 assertion, measured beta table, or formal-series
obstruction was used. The proof applies to exactly the recurrence
in the card. The separate
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|lacunary-run
criterion]] covers all bounded-gap paired dyadic words, whereas
general DIV*/TENDING schedules need another argument.
