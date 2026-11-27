---
name: theory/spine_potential/L8952_finite_norm_excursion_consumer/_proof
desc: "Finite fixed-weight Green norms and bounded sampled maxima give explicit orbit-height bounds, with every incomplete sampling block retained. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8952_finite_norm_excursion_consumer/_proof

***

For fixed positive w(m), q>0, and finite integer
t0(m), assume

```text
G=sum_m w(m) sum_(t>=t0(m)) lambda_t(m)^q < infinity.
```

Every term is at most G. Therefore lambda_t(m)<=B(m) for all t, where

```text
B(m)=max((G/w(m))^(1/q), (3/2)^t0(m)).
```

For a distinct prefix x_0,...,x_L with maximum M_L, L13350 gives
M_L<=mB(m)[6(L+1)]^(1/6), and L+1<=M_L. It follows that

```text
L+1, M_L <= 6^(1/5)[mB(m)]^(6/5).
```

This proves repetition, then the same bound for the full height.
The conclusion is a
uniform bound expressed in terms of w and t0; it is polynomial only
when those data have the requisite polynomial/exponential-in-log bounds.
Arbitrary positive weights do not supply a fixed polynomial exponent.

For L7773, t0(m) is the bit length of m, since m<2^t is strict, and
w=v. We have B(m)<=max(G^4,3/2)(m+1)^5. Thus EXC(36/5) follows,
up to its constant, independently of L6000/L6001. The same integer
distinctness argument gives the direct divergence consumer.

For SQPACK, write S=sum_y K(y)^2. Then sup_y K(y)<=sqrt(S), and the
original-source dominance gives

```text
lambda_t(m)<=S^2/v(m)^4<=S^2(m+1)^5.
```

Consequently EXC(36/5) holds for every m. Neither an exceptional 3-adic
case nor a 37/5 exponent is required. S here is the sum of squares,
not an ambiguously normalized sup or square root.

## Sampled maxima and their final incomplete block

Use the definitions in L8942: S_map=R^N, sampled times s_j=T_(Nj)(m),
and H_N(y)=sup_(S_map^j(m)=y) v(m)lambda_(s_j)(m)^(1/4).
Assume M=sup_y H_N(y)<infinity; summability is a stronger hypothesis.
Then at every sampled time

```text
lambda_(s_j)(m)<=B(m)=(M/v(m))^4<=M^4(m+1)^5.
```

Put d=log_2(3), a=d^N, c_N=1+d+...+d^(N-1). One complete size
renewal, including all its intermediate points, satisfies

```text
T^r(x)+1 <= (x+1)^d  (0<=r<=tau(x)).
```

For x>=2, this follows from the +1-coordinate bound and
tau(x)<=log_2(x+1); x=1 is checked directly. Thus a block of N renewals
has height at most (x+1)^a and duration at most c_N log_2(x+1).

Fix a finite ordinary distinct prefix, and retain only sampled times
inside it. Let X be their maximum value and J their largest index.
The sampled states are distinct, so J+1<=X. For j<=J,

```text
s_j+1 <= c_N X log_2(X+1),
X^5 <= 6c_N [mB(m)]^6 log_2(X+1).
```

Here the second inequality uses the distinct-prefix carry bound only
at ordinary times that really precede the first repeat. It does not
apply that bound to a sampled endpoint beyond the repeat. Since
log_2(X+1)<=2sqrt(X),

```text
X <= (12c_N)^(2/9)[mB(m)]^(4/3)
  <= (12c_N)^(2/9) M^(16/3)(m+1)^8.
```

The initial segment, every intersample segment, and a final incomplete
block all have height at most (X+1)^a. This also covers a repeat before
the first postinitial sample (for example the small cycle at large N).
It uniformly bounds every finite distinct prefix, hence forces a repeat
and gives EXC(8d^N), with a constant depending on M and N. Using
log(X+1)<=C_epsilon X^epsilon gives exponents arbitrarily close above
(36/5)d^N, but that refinement is not needed for the implication.

The conclusion is conditional. It does not establish PACK_N or any
unconditional polynomial excursion bound.
