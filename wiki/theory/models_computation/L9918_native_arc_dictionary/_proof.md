---
name: theory/models_computation/L9918_native_arc_dictionary/_proof
title: "Proof: Actual integer arcs for three native block languages"
desc: "Three literal block systems have exact positive arc coordinates with native cosets, finite inverse roots and qualified nearest-error dictionaries."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: Actual integer arcs for three native block languages

***

For coprime integers p>q>=2, an arc state is (K,e), K>=1 and
e in {0,1}, with allowed edge

```text
q K'=p K+e'-e.
```

Put h=p-q, y=qK-e. Then qy'=py+he, and y is strictly positive.
Every edge strictly increases y. Solving for a predecessor gives at
most one positive K: the two possible numerators differ by one and
p>=3. Thus the entire inverse history is unique and finite, since
its integer y decreases. K itself may stay equal on (1,1) to (1,0)
at 9/8; using y avoids that boundary error. Also y mod h is invariant,
because gcd(q,h)=1. All histories below retain this native coset.

Let x=q/p. Finite summation, with one actual binary word, gives
K_j in [ (p/q)^j(k-1/p), (p/q)^j(k+1/p) ], where k=K_0.
Indeed the scaled perturbation is (1/p) sum_(i<j)(e_(i+1)-e_i)x^i,
whose absolute value is at most 1/p by summation by parts. For an
infinite path, eta=lim K_j x^j exists, is at least k-1/p>0, and

```text
z_j=eta (p/q)^j-K_j
   =[-e_j+(1-x) sum_(i>=1) e_(j+i) x^(i-1)]/p.
```

An eventually constant binary tail would require q^N to divide a fixed
positive K for every N. Hence the errors are strictly between 0 and
1/p for e_j=0, and between -1/p and 0 for e_j=1.

Conversely, suppose eta>0 and its nearest-integer errors satisfy
|z_j|<1/p for all j. The integer
qK_(j+1)-pK_j=pz_j-qz_(j+1) has absolute value less than 2.
Equal nonzero signs force it to be 0; a positive/negative pair forces
1; a negative/positive pair forces -1. If an error vanishes, the next
error and this integer must vanish, and so must all later errors.
Coprime divisibility then forces K_j=0, contrary to eta>0. Thus
e_j=[z_j<0] reconstructs the arc relation. The same relation rules
out K_0=0. This proves the infinite nearest-error dictionary without
an external assumption. Finite prefixes give only the closed bands,
using eta_L=K_L x^L; strict signs require the infinite hypothesis.

The three native correspondences, with the source label e, are:

| Pair p,q | Original source n | Coset for y=qK-e | Block for e=0; e=1 |
| --- | --- | --- | --- |
| 243,128 | 36(y+9)/115-5 | y=106 mod 115 | 1110110; 1101110 |
| 9,8 | 2y-5 | no restriction | 110; 101 |
| 2187,2048 | 128y/139-17 | y=0 mod 139 | 11110111000; 11110110100 |

Direct substitution gives the affine block recurrence. For completeness,
continuation supplies the needed normalizing divisibilities. In the
9/8 case set u=n+6 and sigma=2e-1. Then 8u'=9u+sigma, and
M=(u+sigma)/8 is an integer. A second continuing vertex gives
8M'=9M+2(e'-e), so M is even and K=M/2. Therefore
u=16K-2e+1. The source residues are u=1 or 7 modulo 8; the halted
source u=7, n=1 is explicitly excluded. An unnormalized source can
contribute only a finite last boundary to a continuing path.

In the eleven-step case put u=n+17 and h=139. The exact recurrence is
2048u'=2187u+128e. At a continuing source,
M=(139u+128e)/2048 is integral. At two consecutive continuing
sources, 2048M'=2187M+128(e'-e) forces 128|M. With K=M/128,
u=128(2048K-e)/139. The original source residues are
u=0 or 1664 modulo 2048. Every reverse state in the table has n>1.

For the first language an incoming block gives n=4 modulo 9 and
the next block's first two odd bits give n=3 modulo 4. Thus, after
discarding at most one initial block of an infinite path, n=36t-5.
The continuing t-map is

```text
128t'=243t-d,
d=8 for t=88 mod 128; d=9 for t=19 mod 128,
e=9-d,    K=(115t-d)/128,    y=115t-9.
```

The t digit also reads the next boundary's odd-bit guards. A last
native block need not have that outgoing t digit. Arc edges join
vertices whose relevant outgoing digits exist; the last exit edge
is accounted for separately. These entry/exit qualifications prove
equivalence of infinite-survivor exclusions with the three arc cosets,
not a bijection of all finite paths with unchanged endpoints.

For a fixed e, exactly two K residues modulo q allow a next edge.
Iterating gives 2^L compatible residues modulo q^L for a fixed e_0
and L transitions. This is a finite-cylinder count, not independence
along one integer orbit. At q=2 and odd p every positive state has
a positive successor: even K preserves e and odd K switches it.
These genuinely infinite controls prevent any universal termination
deduction from the dictionary alone.

With e=9-d the 2-adic power series E(x)=sum e_j x^j, x=128/243,
satisfies E(x)=-243y_0/115 on an infinite native path. Complementing
the bits changes it to 243/115-E(x), which equals
243(115t-8)/115. These bit conventions are not interchangeable.
Neither identity by itself excludes an ordinary infinite path.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
