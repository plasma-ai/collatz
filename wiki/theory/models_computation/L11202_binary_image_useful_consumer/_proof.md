---
name: theory/models_computation/L11202_binary_image_useful_consumer/_proof
title: "Proof: A fully refunded binary-lattice consumer"
desc: "Gauss reduction gives a guarded primitive source pair in terms of the first minimum; unbounded first minimum is exactly irrationality."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: A fully refunded binary-lattice consumer

***

Choose a Gauss-reduced basis u,v, so ||u||<=||v|| and
|<u,v>|<=||u||^2/2. Its determinant has magnitude 2^kappa. Such a
basis has u shortest: for coefficients A,B, |B|>=2 gives a perpendicular
component larger than ||v||, while for |B|=1 the reduced projection
minimizes over integer A. The case B=0 is immediate. Therefore
ell=||u||, and

```text
2^(2kappa)=||u||^2||v||^2-<u,v>^2
          >=(3/4)||u||^2||v||^2,
||v|| <= (2/sqrt(3))*2^kappa/ell.
```

Since the determinant is a unit modulo 3, one of u,v,u+v,u-v has
first coordinate divisible by 3 and second coordinate prime to 3.
Indeed take the nonzero kernel line of the first-coordinate functional
on F_3^2 and represent its coefficients by -1,0,1. Call this vector w.
It has

```text
H_raw=||w||_infinity <= ||u||+||v||
                       <=(4/sqrt(3))*2^kappa/ell.
```

Let g=gcd(w_1,w_2), put (a,b)=w/g and K=kappa-v2(g). Since
3 does not divide g, the ternary guard survives. Also K>=0: if both
coordinates of w were divisible by 2^(kappa+1), its determinant with
the other basis vector would be divisible by that power, contrary to
the basis determinant. The same reasoning applies to u+v and u-v.
The source congruence gives v2(a*xi+b)>=K, and

```text
K-log2 max(|a|,|b|)
 =kappa-log2 H_raw+log2 g-v2(g)
 >=log2 ell-log2(4/sqrt(3)).
```

The odd part of g only improves the price. The lift in
[[theory/models_computation/L11201_left_image_odd_saturation/_index|L11201]]
realizes exactly this primitive pair; it does not bound the coefficient
vector's height or a higher-dimensional successive minimum.

For any ordinary integer M the ternary guard ensures aM+b!=0. If
xi=M and the displayed margin exceeds log2(M+1), then

```text
0<|aM+b| <= (M+1)max(|a|,|b|) < 2^K <= 2^v2(aM+b),
```

which is impossible for a nonzero integer. One fixed M is used at all
precisions, so any cofinal unbounded ell suffices; no specified rate
of growth is needed.

Finally the lattices are nested, so their first minima are nondecreasing.
If they remain bounded on a cofinal sequence, a finite ball contains all
possible shortest vectors. One fixed nonzero integer pair occurs at
arbitrarily large precisions, hence a*xi+b=0 exactly. Necessarily a!=0,
so xi is rational. Conversely for rational xi=A/B in lowest terms in
Z_2, B is odd and (B,-A) belongs to every lattice. This proves the
equivalence and identifies, rather than resolves, the arithmetic input.

The fixed positive control xi=1895 retains (1,-1895) at every
precision. Its minima cannot grow unboundedly. The four native cycle
originals have the same obstruction; their paid finite tests are in
L11203. Thus the generic construction does not exclude known cycles.
