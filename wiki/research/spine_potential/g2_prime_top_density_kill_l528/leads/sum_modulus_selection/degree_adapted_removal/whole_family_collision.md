---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/whole_family_collision
title: Whole-family collision descent and its budget
desc: |
  Equal evaluations permit integral division by 243X-128 throughout
  the bounded order family. An exact comparison shows that the resulting
  interval-count upper bound cannot contradict the cube lower bound
  within the forcing budget at sufficiently late balanced orders.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Whole-family collision descent and its budget

**Standing.** Author-recorded calculation by Plasma AI. This tests a
specific proposed proof of the source-arithmetic link in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/degree_adapted_removal/_index|degree-adapted
removal]]. It uses the whole bounded family and a fixed rational line,
rather than an arbitrarily chosen collapsed pair. The descent is valid;
the resulting two counting bounds cannot contradict one another in
the stated range. This is not a counterexample to evaluated independence
or to a better estimate of the actual evaluation image.

## The attempted implication

Keep alpha=128/243, C=243X-128 and the order module A_s. For d<s
and real H>=0 let S(d,H) be all integral order-s pairs of degree
at most d and Q-height at most H. Fix a reduced rational beta=u/v,
v>0, with |beta|>243/115. Suppose all pairs in S(d,H) satisfy
P(alpha)=beta Q(alpha). This is the conclusion forced by SM1 under
one fixed hypothetical positive realizer at sufficiently late levels.

Set

```text
delta=(1-alpha)|beta|-1>0,       gamma=2/115.
```

For the realizer line, v=115 and delta=(115z+136)/18.
For a pair of degree e and height h, the real remainder gives

```text
|243^e Q(alpha)| <= (e+1)h alpha^s 243^e/delta.           (1)
```

Moreover v divides this integer: u N_Q=v N_P and gcd(u,v)=1.
Consequently the number of possible Q evaluations in S(e,h) is
at most

```text
V(e,h)=1+2 floor((e+1)h alpha^s 243^e/(v delta)).          (2)
```

Take one representative of each nonempty evaluation fiber. Subtraction
from it sends that fiber injectively to pairs with both evaluations
zero. Divide the difference by C. Gauss's lemma gives integrality,
the nonzero constant C(0) preserves order, and H(CR)>=115H(R)
gives degree at most e-1 and height at most gamma h. Hence

```text
|S(e,h)| <= V(e,h) |S(e-1,gamma h)|.                     (3)
```

Every quotient belongs to the same degree-d, height-H family, since
gamma<1; the fixed-line hypothesis is therefore available at every
stage. This is the useful closure that a selected-pair argument lacks.

Let nu be the least degree of a nonzero rational order pair. Below
nu the family is {0}. Put J=d-nu+1. Iterating (3) gives

```text
|S(d,H)| <= U := product_(j=0)^(J-1) V(d-j,gamma^j H).    (4)
```

For integer H>=1, the sign convolution supplies a lower bound. Write
n=d+1, b=s-d-1, and k=n-b=2d-s+2. A map of {0,...,H}^n by
the b tail rows has at most (nH+1)^b images. Differences from one
point in a largest fiber are distinct elements of S(d,H), so

```text
|S(d,H)| >= L := (H+1)^n/(nH+1)^b.                       (5)
```

The attempted contradiction was L>U. Equations (1)--(5) are valid
conditional bounds. The next calculation decides whether their
combination can supply that contradiction.

## Exact compatibility throughout the available height range

Take s=3r+1, r>=5, and the balanced condition

```text
(3r-1)/2 <= nu <= s/2,      nu<=d<=2r.
```

Thus epsilon=s-2nu is one of 0,1,2 and k=2J-epsilon. Assume
J>=epsilon and

```text
nu+1 >= 4v delta,      1<=H<=T_0:=128^s/243^d.             (6)
```

The first condition holds eventually for every fixed beta. The
second includes the height range in which SM1 can force the line,
and all H<=2^(cr), c<5, since d<=2r and 243<256.

**Claim about the bounds:** U>=(2H)^k>=L. In particular the
proposed contradiction L>U is impossible under (6).

For x>=0, 1+2 floor x>=x. Applying this to (2) gives

```text
U >= H^J alpha^(sJ) 243^[dJ-J(J-1)/2]
       * gamma^[J(J-1)/2]
       * product_(j=0)^(J-1)(d-j+1)/(v delta)^J.           (7)
```

Since nH+1>=H+1 and H>=1, (5) gives L<=(2H)^k.
Divide (7) by (2H)^k. The H exponent is epsilon-J<=0,
so substituting the upper bound T_0 from (6) only decreases the
result. Using 2d-s=2J-epsilon-2 leaves

```text
U/(2H)^k >=
  [product_(j=0)^(J-1)(d-j+1)]/[2^k(v delta)^J]
  * (243^3 gamma)^[J(J-1)/2]
  * (128^s/243^(d+J))^epsilon.                            (8)
```

Each factor on the right is at least one. For the first, every
d-j+1>=nu+1>=4v delta, and 2^k<=4^J. For the second,
243^3 gamma=2*243^3/115>1. Finally

```text
d+J=2d-nu+1 <= (5r+3)/2,
128^s/243^(d+J) > 2^(r-5) >= 1.
```

This proves the claim, including when some gamma^j H fall below
one; no nonzero pair is assumed to exist at those intermediate
heights. The omitted case J<epsilon has epsilon=2,J=1,k=0,
where the cube lower bound is already at most one and cannot
contradict U>=1.

For orientation at d=2r and nu=s/2+O(1), writing a=log_2(243)
and kappa=log_2(115/2), the leading comparison would need a height
rate above

```text
c_count=21-(5a+kappa)/4 > 19/2,
```

whereas the bare forcing rate is c_force=21-2a. Their difference
is (3a-kappa)/4>0. These leading rates are explanatory; the exact
comparison (8), which also covers filtered degrees, is the warrant.

## First-principles post-mortem

The bet was that numerous short rows with a common evaluated line
would have enough equal-evaluation collisions to descend repeatedly
through C and outrun the minimum order-pair degree. The whole-family
closure is real: a fiber difference divided by C stays in the same
box with a smaller height. It does not produce the needed shortage
of evaluation values. Clearing 243^e leaves an interval large enough
to absorb the cube count throughout the forcing range, as (8) proves.
An increased finite census or a different fixed height rate below five
cannot make these two explicit bounds contradict one another there.

The result rejects this interval-count certificate. It does not show
that its upper bound is sharp for any sign source, that the evaluated
line can actually persist, or that every short removal is expensive.
Neither low collision nor finite-field qualification was used or
proved; extra arithmetic information from those hypotheses could
still reduce the actual image or select a nontrivial correction coset.

Retrying needs that additional arithmetic estimate, or a direct
construction in the nonzero coset of (8) on the parent page, with
degree and height controlled together. Representation existence,
polynomial index degree and the present interval count alone do not
provide it. The universal selector and its positive-realizer
application remain unresolved.
