---
name: theory/g1_tower/L3756_frozen_shifted_limit/_proof
desc: A finite integer-prefix census gives reciprocal summability, convergence of the shifted product, and the precise height-dependent infinite-tail bound.
tags: []
sources: []
created: 2026-10-28T21:41:17Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L3756_frozen_shifted_limit/_proof

***

## Finite reciprocal estimate

Let x_0,...,x_L be pairwise distinct positive states of the shortcut
ternary map. For k>=0, the length-k parity words biject with residues
modulo2^k. Indeed the two lifts of a residue modulo2^j have j-step
endpoints differing by the odd affine numerator coefficient, so exactly
one realizes each next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Represent residue zero by 2^k.

For n<=2^k with a odd inputs, the homogeneous endpoint contribution is
at most 3^a. An odd injection contributes 1/2 times the subsequent
branch factors. Dropping even halvings bounds all injections by
(1/2)sum_(r<a)(3/2)^r=(3/2)^a-1. Thus
T^k(n)<=3^a+(3/2)^a-1<2*3^a.

Call a word exceptional when a>3k/5. Summing the weights (3/2)^a gives
at most (5/2)^k(3/2)^(-3k/5) such words. The exact inequalities

```text
5^40<2^55*3^24,       3^24<2^39,       3^40<2^79
```

put both this exceptional bound and 3^(3k/5) below 2^(39k/40).
For i<=L-k, ordinary starts x_i<=2^k inject into their distinct indexed
endpoints x_(i+k), each below 2*3^(3k/5). This uses distinctness inside
the same prefix, not global injectivity of T. Exceptional starts are
bounded by their residue census. The final k indices cost at most k.
If k>L, the entire prefix has at most k indices. Hence, for k>=1,

```text
#{i<=L:x_i<=2^k}<=k+3*2^(39k/40)<=4*2^(39k/40).
```

The last inequality follows at k=1,2 and then by induction from
(k+1)/k<=3/2<2^(39/40). The case k=0 is immediate. This retains the
terminal correction even when the next state after the prefix repeats.

If every x_i>=M>=1, put J=floor(log2 M) and sum the dyadic shells
[2^j,2^(j+1)), j>=J. Each contributes at most
4*2^(39/40)*2^(-j/40). Therefore

```text
sum_(i=0)^L 1/x_i<=K M^(-1/40),
K=8/(1-2^(-1/40)).
```

This is a re-derivation of the preserved finite-prefix estimate at
`wiki/theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/assets/carry_width_reading/subject/wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof.md`.
Its argument and all its constants are included above; no outside
standing is inferred by this reuse.

## Applying the estimate to one divergent source

A repeated state of a deterministic orbit makes the subsequent orbit
periodic and bounded. Thus the divergent orbit has distinct states and
eventually leaves every finite set. Its future minimum m_t exists and
tends to infinity. Apply the finite estimate to each segment beginning
at t and let its final index increase. Monotone convergence gives

```text
sum_(i>=t) 1/x_i<=K m_t^(-1/40).
```

For y=x+1, an odd step sends y to3y/2, while an even step sends y to
(y+1)/2. With H_t=2^t/3^o_t and Y_t=H_t y_t, odd steps preserve Y
and even steps give

```text
Y_(t+1)=Y_t+H_t=Y_t(1+1/y_t).
```

The increasing product has log growth at most
sum_(even i)1/y_i<=sum_i1/x_i<=K. It therefore converges to a positive
finite xi_n, bounded above by (n+1)exp(K). Applying the same argument
to its tail gives

```text
0<=log(xi_n/Y_t)<=K m_t^(-1/40),
(xi_n-Y_t)/H_t
 =sum_(i>=t, x_i even) H_i/H_t
 =y_t(xi_n/Y_t-1)
 <=y_t(exp(K m_t^(-1/40))-1).
```

All series and minima belong to this original integer orbit. At an even
input the first tail summand is one.

## What is not supplied

If an odd run of depth D starts at t with y_t=2^D m and b=o_t, then
at t'=t+D the exact identity is

```text
Y_(t')=2^(t')m/3^b,
xi_n-Y_(t')=2^(t')3^(-b-D) epsilon_(t').
```

The tail is now proved finite. Its upper bound still contains the
run-end height and the future minimum. No comparison obtained here
makes log epsilon_(t')=o(b). No arithmetic class for xi_n is proved.
Neither H1 nor a Diophantine exclusion follows from its existence.

On the native repeated cycle Y_(2k)=2(4/3)^k, so an all-orbit limit
statement would be false. The signed cycles also lose the distinctness
hypothesis. The quinary threshold would need p>1/2 for a parity saving
and 5^p<2 for compression; those conditions are incompatible. The
ternary gain is the compatibility of these two threshold conditions,
not a small-character-error estimate. This proves the stated scope.
