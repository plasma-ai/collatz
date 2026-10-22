[cut]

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

[cut]
