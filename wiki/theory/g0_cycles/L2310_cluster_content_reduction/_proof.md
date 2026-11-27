---
name: theory/g0_cycles/L2310_cluster_content_reduction/_proof
desc: "Literal cluster content yields conditional prime-adic tails and a uniform single-window real margin."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T16:52:22Z
---

# theory/g0_cycles/L2310_cluster_content_reduction/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

The unconditional word laws below allow either sign of the closed rational
orbit. They impose neither positivity nor a fixed exponent sum. The
single-window real-margin statement separately assumes all states exceed one.

## Pair tails including overlap

Let K cyclic exponent letters be independent, supported in {1,...,A}, each atom of each letter law at most p<1. Laws may differ by position. No positivity or total-sum conditioning is imposed.

For distinct positions, at their first forward disagreement l,

```text
v2(x_i-x_j)=sum_{t<l}a_(i+t)
           +min(a_(i+l),a_(j+l)).
```

Let delta be their cyclic displacement, g=gcd(K,delta), and L=max(0,ceil(m/A)-1). If L<K-g,

```text
P(x_i!=x_j and v2(x_i-x_j)>=m)<=p^L.
```

If L>=K-g the event is empty. The first L matching letters impose equality edges r -> r+delta. For L<=K-g these form a forest: a whole orbit of the shift spans K-g+1 consecutive possible starting positions, so a cycle cannot occur earlier. A component of q vertices has equality probability at most p^(q-1), giving p^L. At L=K-g every shift orbit is connected, forcing the periodic word and equal cyclic states. This proves the overlap and nonzero qualifications.

For multiplier three, offset c prime to three, and either parity mass bounded by theta<1, if n+delta<=K after orienting the backward arcs, then

```text
P(v3(x_i-x_j)>=n)<=theta^n.
```

Zero is included in this finite-depth bound. Expand

```text
x_i=c*sum_{r=1}^n 3^(r-1) 2^(-a_(i-1)-...-a_(i-r)) mod 3^n.
```

Reveal letters from the more recent endpoint backwards. At stage r the new oldest letter for x_i is unrevealed, while the corresponding digits for x_j are fixed. Its parity selects two different new digits; at most one matches. This supplies theta per stage, including overlapping arcs.

All 1024 binary words of length ten were checked at displacements 1,2,3,5, for both fair weights and exact weights P(1)=4/5, P(2)=1/5. No conditional mountain law is inferred from these unconditional lemmas.

## A raw-tail counterexample

On two exponent-one rows,

```text
3*x_0-5*x_1+2*x_2=0.
```

For H>=0 the vector

```text
((3+3^H)/2, -(5+3^H)/2, 1)
```

is integral, primitive and zero-sum. Its value is

```text
Z=(3^H/2)*(x_0-x_1).
```

Thus v3(Z)>=H while N(Z)=N(x_0-x_1). Taking H=floor(log2 x_0) gives one fixed height-dependent recipe in the broad bounded-support height-recipe class. At its 11 members, large valuation is forced despite coefficient gcd one. A geometric raw tail uniform in H after this local type is specified is false. The fixed-window completions test H=23,29,37, with v3(Z)=H+1.

This recipe is not asserted to be an original bounded-family member. It refutes the generic lemma for arbitrary recipes, not original bounded-family or the proposed global rational barrier. It requires retaining rule identities as well as literal primitive gcds.

## Cluster-content criterion

Fix an integer vector c on actual labels. Partition its support into consecutive clusters separated by unused arcs, and condition on letters internal to each cluster. Backward row-solving to each right endpoint and forward row-solving from each left endpoint give

```text
Z=sum_r A_(2,r)*X_(right,r)+B_2,
Z=sum_r A_(3,r)*X_(left,r)+B_3.
```

These are two exact representations of the same original value. The first coefficients are in Z[1/3]; the second are in Z[1/2]. Define, omitting zero entries,

```text
s_p=min(v_p(B_p), {v_p(A_(p,r))}),
gamma=2^s2*3^s3,  Z'=Z/gamma.
```

If all coefficients and the constant vanish, retain a formal zero. Otherwise s_p>=0. This only normalizes the evaluated value: N(Z')=N(Z). It does not re-primitivize or replace the original coefficient vector.

After dividing by p^s_p, either only the constant is a p-unit, giving valuation zero, or some cluster variable has a p-unit coefficient. If unused arcs supply m fresh independent letters after every right endpoint and n before every left endpoint, then

```text
P(v2(Z')>=m | internal words)<=p^floor((m-1)/A),
P(v3(Z')>=n | internal words)<=theta^n.
```

For two, an odd state modulo 2^m fixes at least floor((m-1)/A) complete future letters. For three, the backward digit argument bounds each residue atom by theta^n. Condition on the other clusters' cylinders and use the unit coefficient of one remaining variable. Their cylinders are disjoint because they fit in the unused arcs.

No joint independence of the two primes is needed. If |Z'|>=2^R and positive integers m,n satisfy m+n*log2(3)<=R, strictness forces v2(Z')>=m or v3(Z')>=n. Hence

```text
P(N(Z)<1 and |Z'|>=2^R)
  <=p^floor((m-1)/A)+theta^n.
```

Fresh arcs must contain random letters: the prescribed bottom is not itself entropy. Arc-sum conditioning is still charged separately. Single-label clusters give the separated-support version for arbitrary primitive vectors.

The test enumerates all 4096 binary length-twelve words. Four separated vectors pass fair and biased bounds. Four clustered recipes pass in every internal-word context, including (3,-5,2), (3282,-3283,1), and two four-label vectors on clusters (0,1),(6,7). The formal 11 context has 1024 zero words, explicitly retained. The padding context has s3=8; its normalized tails pass.

## Uniform single-cluster real margin

Suppose an original canonical or bounded member lies in one window of ell rows, exponent sum S, with at most C labels and multiplier bound B>=1. All states exceed one. Each step rises at most one height and drops at most a-1, so height spread is at most S. The actual primitive coefficients have absolute value at most 2B*2^S, including the equal-height fallback.

Write

```text
Z=A0*X+B0,  A0=a/2^S, a an integer,
|B0|<=2BC*2^S*(3/2)^ell,
```

with X the leftmost state. If a=0, the constant is in Z[1/2] and is integral at two because the original vector is integral. It is an integer; a nonzero such value is nonstrict.

If a!=0, the backward leading coefficient at the right endpoint is a/3^ell. Therefore gamma from [[theory/g0_cycles/L2310_cluster_content_reduction/_index|the cluster-content construction]] divides a. If

```text
X>=4BC*2^(2S)*(3/2)^ell,
```

the leading term dominates B0 by at least two, so

```text
|Z|/gamma>=X/2^(S+1),
log2(|Z|/gamma)>=h_max-ell-S-1.
```

This is a uniform theorem for the short-window class. When a<=A, its sufficient height threshold and margin loss are linear in ell. It does not bound cancellations between different clusters.

First test on the retained sparse source: K=190537 was rebuilt, every row and closure checked, and 256 fixed-seed five-state high windows tested. There are 2560 original canonical and 216 legal original bounded presentations, including zero vectors. They give eight formal zeros, one constant, and 2767 nonconstant values. All 2767 satisfy the theorem's premise and conclusion. They also satisfy the stronger sample-only inequality

```text
|Z|/gamma>=2^(h_max-6),
```

checked by exact integer comparison. No value is strict. Sampled contents have maxima s2=5,s3=3. This is not an all-label certificate.

The constant example is (3,-1,-2) on labels 31546,31547,31548, word (2,1), all at height 15595. Its value is exactly -2. A real-margin statement covering every high member must explicitly classify these constants; they are not negligible random cancellations.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
