[cut]

## Statement used

Fix a number field K, a finite set S of its places containing the
archimedean places, and v in S. Normalize absolute values to give the
absolute logarithmic Weil height

```text
h(x) = sum_u log max(1,|x|_u),       H(x) = exp(h(x)).
Hhat(w) = product_(i=0)^N H(w_i).
```

For fixed N≥1, nonzero coefficients c_0,…,c_N in K, and δ>0,
there are only finitely many tuples w in (K*)^(N+1) satisfying
all of the following:

- w_0 is an S-integer;
- each w_i, i≥1, is an S-unit with h(w_i)>0;
- `|sum_(i=0)^N c_i w_i|_v < H(w_0)^(-1) Hhat(w)^(-δ)`;
- for every I⊆{0,…,N} containing 0, `sum_(i in I) c_i w_i != 0`.

This is a specialization, not the full printed statement. In that
statement the other coordinates may satisfy
`h_S(w_i)+h_S(w_i^(-1)) < ε h(w_i)`, the right side has the additional
factor `H_S(w_0)^(-(N+1))`, and δ>(N+2)ε. Here
`h_S(x)=sum_(u outside S) log max(1,|x|_u)`.
Choose 0<ε<δ/(N+2): exact units and integrality supply those conditions.
In particular Hhat is not projective height, and w_0 is not required
to be a unit. The source allows algebraic coefficients; the applications
here require only rational signs.

[cut]
