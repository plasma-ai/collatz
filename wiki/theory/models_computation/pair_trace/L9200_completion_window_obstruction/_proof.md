---
name: theory/models_computation/pair_trace/L9200_completion_window_obstruction/_proof
desc: "Full inverse guards identify the least pair; exact slack recurrences and an all-odd family refute the displayed window closures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9200_completion_window_obstruction/_proof

***

Fix one actual positive odd source y and its complete valuation prefix
a_0,...,a_(n-1). Put A_n=sum a_i and x_n=S^n(y). The affine identity
and carry recurrence are

```text
2^A_n x_n=3^n y+B_n,
B_0=0, B_(n+1)=3B_n+2^A_n.                            (1)
```

By [[theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_index|L9188's full guard]],
the source class is y_0+2^(A_n+1)j, j>=0, where
1<=y_0<2^(A_n+1). The corresponding endpoints differ by 2*3^n.
Choose the word's unique positive odd endpoint representative
r in (0,2*3^n). The full inverse congruence guarantees every inverse
step is an integer. For a positive odd endpoint, an admitted predecessor
(2^a x-1)/3 is positive and odd, and its exact forward valuation is a.
Thus the inverse source of r is positive and equals
(2^A_n r-B_n)/3^n<2^(A_n+1). It is y_0. Consequently

```text
y<2^(A_n+1)  iff  x_n<2*3^n.                          (2)
```

This is an exact statement for the complete word, not an average over
unrestricted residues. In particular the two minimality conditions are
not independent restrictions. Both hold eventually for each fixed
source, since A_n>=n and its complete source guard is nested.

For an integer Lambda>=y, define D_n=3^n Lambda-2^A_n x_n.
When L_n<=Lambda, (1) implies

```text
0<=D_n=3^n(Lambda-y)-B_n<=3^n(Lambda-y),
D_n=3^n Lambda-2^A_n (mod 2^(A_n+1)),
D_(n+1)=3D_n-2^A_n.                                  (3)
```

The congruence retains terminal oddness. If A_n>v2(Lambda), the two
terms 3^n Lambda and 2^A_n x_n have different 2-adic valuations,
so v2(D_n)=v2(Lambda). Dividing the last identity by
2^A_(n+1)=2^(A_n+a_n) yields

```text
d_n=D_n/2^A_n,
d_(n+1)=(3d_n-1)/2^a_n,
denominator(d_n)=2^(A_n-v2(Lambda)).                   (4)
```

The normalized shadow is generally rational. At the actual convergent
source y=3, cap Lambda=4, the rows (x_n,A_n,D_n) for n=0,1,2 are
(3,0,1), (5,1,2), (1,5,4). Thus raw integer slack increases, while
d_1=1 and d_2=1/8. Both positive-time rows satisfy (2). Integer
descent claims for D and integer-orbit interpretations of d fail at
these actual states.

For the unbounded occupancy family, take y=2^(k+1)-1 and
Lambda=2^(k+1). Induction gives

```text
x_j=3^j 2^(k+1-j)-1, a_j=1 for 0<=j<k.
```

At time k, x_k=2*3^k-1, A_k=k and D_k=2^k. The admissible
residue in (3) is 2^k modulo 2^(k+1), in the interval [0,3^k].
Its number of points is

```text
floor((3^k-2^k)/2^(k+1))+1
 =floor((3^k+2^k)/2^(k+1)),                           (5)
```

which tends to infinity. This family changes its original source with
k and proves no divergent integer orbit. The other residues counted
in the interval are not asserted to realize the fixed complete prefix:
the fixed B_n determines one D_n exactly. Restoring that prefix
information does not produce an upper bound on its future.

More generally, the window-length/modulus ratio is
(Lambda-y)c_n/2. For a segment of length k with affine carry B_seg,
the full identity is

```text
D_(n+k)=3^k D_n-2^A_n B_seg.                          (6)
```

It forces exit only with the additional inequality
B_seg>3^k D_n/2^A_n, which is equivalent to L_(n+k)>Lambda.
No estimate supplying that inequality is asserted. The proof and
the finite controls retain author standing only.
