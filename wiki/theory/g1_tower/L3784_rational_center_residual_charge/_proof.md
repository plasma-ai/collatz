---
name: theory/g1_tower/L3784_rational_center_residual_charge/_proof
desc: Clear two boundary denominators, remove the complete gcd, and apply Evertse to one nondegenerate signed pair.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-28T08:12:46Z
---

# theory/g1_tower/L3784_rational_center_residual_charge/_proof

Use the notation of the statement, and put
B=eta+log_2(M+1). Heights and logarithms below are base two.

## Denominators, content and clock

Write q_0=u/b and q_k=v/d in lowest terms. Since L/b<=d and L/d<=b,

```text
0<U<=(M+1)H(q_0)H(q_k)=2^B,
0<V<=(m+1)H(q_0)H(q_k).                            (1)
```

Also gcd(A,R)=gcd(A,Z). At every prime outside {2,3}, the powers
3^D and 2^K are units, so

```text
out(g)=gcd(out(U),out(V)),      out(P)<=U.            (2)
```

In particular v2(g)<=v2(A)=v2(U)<=log_2 U<=B. The residual precision
N=v2(Z/g) therefore satisfies N>=K-B. Clearing denominators or removing
outside content has not supplied a free dyadic clock.

The two source charges have a stronger joint account. Exactly,

```text
2^v2(g) out(P) = 2^v2(g) out(U)/out(g)
               <=2^v2(U) out(U)<=U.                 (2a)
```

There is no assumption that g is odd or that its outside part is small.
Since V is a positive integer, (2a) gives
v2(g)-v2(V)+log_2 out(P)<=log_2 U<=B. This combined charge may be
negative; no lower bound for it is needed.

## Height from the complete positive integer path

Let n be the number of actual shortcut steps between the two anchor
banks. Then n=K+d_0-d_k, and the number of odd steps is D<=n.
At a positive integer state, y=x+1 satisfies y_next<=(3/2)y:
on odd x this is equality, while on even x it follows from
y_next=(y+1)/2 and y>=1. Thus

```text
2^K m <= 3^n M <= 3^(K+d_0)M,     D<=K+d_0.         (3)
```

By (1)-(3), A and Z are at most 3^(K+d_0)2^B. They are positive,
so |R|=|Z-A|<=max(A,Z). Dividing by g can only lower the maximum.
For h_y=log_2 max(|P|,|Q|) this proves

```text
h_y <= a(K+d_0)+B.                                 (4)
```

Equation (3) retains every actual shallow step. An arbitrary formal
affine word without a positive integer realizer does not justify it.

## The fixed-dimensional literature input

Apply Evertse's Theorem 2, display (14), over the rational field, with
two coordinates P,Q, places {infinity,2,3}, and the selected place {2}.
The coordinates are primitive integers. All nonempty subsums are
nonzero: P>0, Q!=0 and P+Q=Z/g>0. The maximum of their 2-adic
absolute values is one. Their product of absolute values at the three
places is out(P)out(Q). Consequently that theorem states, for a
constant c_epsilon>0 depending only on epsilon and these fixed choices,

```text
out(P)out(Q) 2^(-N) >= c_epsilon 2^(-epsilon h_y).
```

Taking logarithms, and increasing an additive constant to be nonnegative
if necessary, gives

```text
N <= log_2 out(P)+log_2 out(Q)+epsilon h_y+C_epsilon.
```

Use the exact N=K+v2(V)-v2(g), then combine the two source terms by
(2a) and insert (4). Rearrangement proves

```text
log_2 out(Q) >= (1-a epsilon)K
 -(1+epsilon)(eta+log_2(M+1))-epsilon a d_0-C_epsilon. (5)
```

This uses a fixed number of coordinates. No quantitative dependence on
dimension, effectivity of the constant or moving-target conclusion is
inferred from the source.

## Fixed-source consequence and controls

If M,d_0 are fixed and eta=o(K),
[[theory/g1_tower/L3783_rational_center_boundary_height/_index|L3783 excludes
R=0]] once eta+log_2(M+1)<K. Divide (5) by K and take the lower limit
for each fixed epsilon>0. Then let epsilon tend to zero. This proves
liminf log_2 out(Q)/K>=1.

The algebra and the Evertse bound do not distinguish positive ternary
orbits from every other multiplier. The actual path supplies (3), and
the ternary-positive distinction in the whole-target route appears only
when an additional upper bound is compared with the positive complete
toll budget. Such an upper bound is not established here. The cyclic
controls and the excluded zero centered source remain admissible.

## Sharpness of the joint height coefficient

Start at seed seven with the complete bank prefix 1 -> 7 -> 1,
whose reset triples (D,K,C) are (3,2,1) and (2,7,65). Retain j
complete copies of the actual shortcut cycle 1 -> 2 -> 1. Each added
bank edge is (1,2,1), so the terminal bank is one, K=9+2j,
D=5+j, M=1 and d_0=3. Choose

```text
q_0=(2^K-3^D-1)/3^D, q_k=0.
```

The fraction is reduced because K is odd. Its centered source is
positive, eta/K tends to one, and exact primitive division gives

```text
g=3^D, P=2^K-1, Q=1.
```

If a fixed coefficient c<1 replaced the leading coefficient one in
front of B in (5), retaining an error epsilon B, choose fixed
epsilon>0 with (a+1)epsilon<1-c. The resulting right side would
tend to positive infinity, whereas log_2 out(Q)=0. Thus that uniform
improvement is impossible. The control has bounded depths and pays
eta asymptotic to K; it is not an excluded growing-depth orbit.
