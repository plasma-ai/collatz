---
name: theory/g0_cycles/L2660_unit_normalization_constraints/_proof
desc: "An explicit unit family, exact height minimization and a positivity certificate for one ordinary normalization."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2660_unit_normalization_constraints/_proof

***

Author-recorded proof, tier 0. Here alpha=2^(1/K)>0 and
Q(alpha) has degree K by Eisenstein at two. No ordinary-target existence
conclusion is asserted. The [[research/g0_cycles/trace_integrality/source_selection/_index|source-selection tests]]
show the distinction between height minimization and literal construction.

## Explicit period-dependent unit family

For odd K>=3 put r=(K+1)/2 and

```text
u_+=1+alpha+alpha^r, u_-=1+alpha-alpha^r.
```

Their product is 1+alpha^2 since alpha^(2r)=2*alpha. The norm of this
product is five: multiplication by two permutes the K roots of unity, so
N(1+alpha^2)=1+alpha^(2K)=5. Each u has positive real value and the other
embeddings occur in conjugate pairs. Their norms are positive integers,
one equal to one and the other to five.

To identify the unit, reduce modulo five. Any common factor of
X^K-2 and u_+ or u_- divides 1+X^2, whose roots are 2 and 3. Exactly one
of these is a root of X^K-2: 2 when K=1 mod 4, and 3 when K=3 mod 4.
Evaluation shows that

```text
u_K=1+alpha+epsilon*alpha^((K+1)/2),
epsilon=+1 for K=3,5 mod 8, and -1 for K=1,7 mod 8
```

does not vanish there. Its norm is not divisible by five and is therefore
one. This proves the unit identity family; exact determinants for odd
degrees 3 through 25 provide its first computational check. The degree-11 unit is 1+alpha+alpha^6. This is a field statement, not a substitute for
full component treatment at noncoprime counts.

### Global height minimum along a unit ray

A specific proposed selector chooses the power of each unit by the
coefficient height

```text
H(c)=sum_i c_i^2*alpha^(2i), alpha=2^(1/K)>0.
```

This selector can be implemented globally on the whole integer ray,
without a cutoff for its mathematical definition. If alpha_j are all
roots of X^K-2, Fourier orthogonality gives

```text
H(u^n*pi)=(1/K)*sum_j |pi(alpha_j)|^2*|u(alpha_j)|^(2n).
```

For a nonconstant integral norm-one unit, its positive-real embedding
does not have modulus one: otherwise a polynomial of degree below K
would annihilate alpha. The product of all embedding moduli is one, so
some are above one and some below one. The nonzero field element pi has
no zero embedding. The displayed height is consequently strictly convex
as a real function of n and tends to infinity at both ends. Its discrete
minimum is certified by the two adjacent height differences being
nonnegative. Walking toward the lower neighbor terminates at that global
integer minimum.

the research evidence helper `unit_height.py` makes every comparison exactly. Reduce H(c) to a
polynomial of degree below K and evaluate its sign using a rational
isolating interval for the positive root of X^K-2. No floating comparison
chooses a power. All 33 tested rays terminate at powers between -2 and 2;
the implementation's 512-step guard is never reached.

## Positivity obstruction for the natural unit

This calculation concerns coprime counts and the canonical ordinary
normalization pi=Y-3. For a nontrivial positive ordinary source,
K<A<2K and D>0. Put r=A-K. Since 2^(3/2)<3, D>0 implies r>K/2.
In alpha coordinates Y=2*alpha^r. The natural unit

```text
S=(alpha-1)^(-1)=1+alpha+...+alpha^(K-1)
```

therefore gives pi*S with coefficients +1 in positions below r and -1
in positions at least r. A binomial after this adjustment would have
coefficient vector a*pi*S+b*alpha^s*pi*S, for real a,b.

**Proved: no such vector is strictly positive.** For s=0 this follows
from the two signs. For 0<s<K write a coordinate's coefficient as the
dot product of (a,b) with its pair of signed coefficients. In each case
the following pairs occur at the listed coordinates and have the stated
positive linear dependence:

| range | coordinates | pairs | positive weights summing to zero |
| --- | --- | --- | --- |
| s<=K-r | 0,s,r | (1,-2),(1,1),(-1,1) | 2,1,3 |
| K-r<s<=r | 0,s+r-K,r | (1,2),(1,-2),(-1,1) | 1,3,4 |
| r<s<K | 0,r | (1,2),(-1,-2) | 1,1 |

All named intervals are nonempty because r>K/2. A strictly positive dot
product with every pair contradicts their positive weighted sum being
zero. Monomial shifts and positive dyadic scaling cannot repair this.
the research evidence helper `height_neighbors.py` checks all 42160 certificates with 3<=K<=64,
K/2<r<K and 0<s<K, using direct coordinates.

This is stronger than a failed search for this one unit adjustment. It
does not cover other units, higher powers of S, or higher-support final
multipliers. In particular it does not refute the successful quadratic
unit mechanism. It uses the multiplier three and the positive-density
inequality, but is only a sparse-family obstruction; no conclusion about
all cycles follows from it.
