---
name: theory/spine_potential/L10835_complete_diagonal_green_consumer/_proof
desc: "Complete original diagonal energy controls every sampled coefficient and hence every distinct integer prefix."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-31T21:28:12Z
---

# theory/spine_potential/L10835_complete_diagonal_green_consumer/_proof

***

**Verification.** Author-recorded argument. No independent examination or
formal verification is asserted. All finiteness hypotheses remain explicit.

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Let
lambda_t(m)=3^o_t(m)/2^t, v(m)=2^v3(m+1)/(m+1)^(5/4),
p=7/5, s=1/4, sigma=sp=7/20 and w=v^p. Set
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), x_g=R^g(m),
tau_0=0 and tau_(g+1)=tau_g+ell(x_g). Define

```text
D=sum_(m>=1) sum_(g>=0) w(m)lambda_tau_g(m)^sigma.
```

These are powers of individual original amplitudes, before any merging.
Every original source keeps its complete actual future, including cycles.

Suppose D=C<infinity. Each summand is at most C, so for every m,g,

```text
lambda_tau_g(m) <= B(m)=C^(1/sigma)v(m)^(-4).
```

The initial term ensures B(m)>=1. The distinct-integer carry bound,
proved in full below and also used in
[[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|the proof of L8946, cited as lineage only]],
gives, on any finite ordinary prefix before its first repeat,

```text
T^t(m) <= m lambda_t(m) [6(t+1)]^(1/6).
```

Indeed, the carry is the product of 1+1/(3x) over the odd
states before t. The odd states in a distinct prefix are distinct
positive odd integers. After sorting, they are at least 1,3,...,2r-1.
For x>1, (1+1/(3x))^6<(x+1)/(x-1), since
(3x)^6(x+1)-(3x+1)^6(x-1)=243x^5+675x^4+405x^3+117x^2+17x+1>0;
multiplying these inequalities
and bounding the first factor by 4/3 gives carry^6<=6(t+1).
This is where one positive integer orbit, rather than a real or
2-adic trajectory or a family of independently chosen words, enters.

Let X be the largest sampled state in that finite prefix, including m.
There are at most X distinct sample starts. Every previous window has
length at most log_2(X+1), and the maximizing sample therefore satisfies
tau_g+1<=X log_2(X+1). Thus

```text
X^5 <=6[mB(m)]^6 log_2(X+1)
    <=12[mB(m)]^6 sqrt(X),
X <=12^(2/9)[mB(m)]^(4/3).
```

The elementary log bound holds for integer X>=1. At every ordinary
step T(x)+1<=(3/2)(x+1). Consequently, for 0<=u<=ell(x),

```text
T^u(x)+1 <= (x+1)^(log_2 3).
```

This includes the last incomplete window. All finite distinct prefixes
are therefore confined to a fixed finite interval depending on m and C.
An infinite nonrepeating positive orbit is impossible. Every positive
integer orbit repeats and hence is eventually periodic, proving the
conditional L529 conclusion. Since v(m)>=(m+1)^(-5/4), the displayed
bound is at most a constant times (m+1)^(8 log_2 3), uniformly in m.
The orbit after its first repeat has no new states, so this is also a
complete excursion bound. Nontrivial positive cycles are not excluded.

## Linear diagonal transfer and relation to stronger norms

Let B_K=[2^K,2^(K+1)) intersect positive integers and define

```text
(H_sigma a)(y)=sum_(R(x)=y)lambda_ell(x)(x)^sigma a(x),
e_(K,g)=H_sigma^g(w 1_BK),
D_K=sum_g ||e_(K,g)||_1,       D=sum_K D_K.
```

The predecessor sum uses actual integer R-predecessors. At the ordinary
one-step level the odd predecessor exists exactly when y=2 mod 3,
with x=(2y-1)/3 positive and odd; the even predecessor is 2y. Their
weights are (3/2)^sigma and 2^(-sigma). No mean over residues is
substituted for either branch.

For context, with G acting on the original scalar amplitudes,

```text
D <= (sum_g ||G^g v||_1)^p <= (sum_g N_p(G^g v))^p.
```

This follows by sum_i a_i^p<=(sum_i a_i)^p for nonnegative a_i.
The diagonal J_p term of the
[[theory/spine_potential/L8976_complete_merger_renewal/_index|complete merger renewal]]
also satisfies D_K<=J_p((v_K/x^s)^p)^p. Indeed its generation reward
F_p dominates the p-th root of that generation's diagonal mass, and
the sum of p-th powers is at most the p-th power of their sum.
These are comparisons, not premises of the consumer just proved.

Thus the replacement implication needs no collective merger cost.
Both the diagonal and collective norm-defect terms in
[[theory/spine_potential/L8977_merger_source_band_summability/_index|the original full-norm supplier]]
remain unpaid for that supplier's own conclusion. Neither D finite
nor its converse to a full ordinary Green norm is proved here.

Native minus has R(10)=10 with coefficient 9/8; its original positive
term alone makes D infinite. Native five has no proved diagonal
finiteness estimate. The present argument does not infer such an
estimate from positive carry alone.
