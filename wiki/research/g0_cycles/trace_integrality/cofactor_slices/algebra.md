---
name: research/g0_cycles/trace_integrality/cofactor_slices/algebra
desc: "Exact safe forcing image, stacked prime-power cancellation, singular support and separate shift-orbit return."
tags: []
sources: []
created: 2026-10-28T01:11:11Z
updated: 2026-10-28T01:11:11Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/algebra

***

## The source and its complete safe image

Let m and b be odd integers with m>1, let e be a positive word of length K
and total A, and suppose its rational cycle is one actual integer source:

```text
m*x_i+b=2^e_i*x_(i+1),             indices modulo K.
D=2^A-m^K != 0.
```

For the ordinary problem m=3, b=1 and all x_i are positive. Other signs and
multipliers are controls. Define R=Z[1/2][Y]/(Y^K-2^A), B=Q tensor R and
pi=Y-m. The determinant D makes pi invertible in B. Put

```text
S_i=sum_(j<i)e_j,
W=rho_e=sum_i 2^S_i Y^(K-1-i),
X=sum_i x_i*2^S_i Y^(K-1-i).
```

The actual ordered source rows, including the closing row, give bW=pi X.
The full monomial change of basis T=Y^j/2^h, where Aj-hK=d=gcd(K,A) and
gcd(j,K)=1, has T^K=2^d and retains all K coordinates. Dyadic global
normalization of W and X changes none of the following assertions.

Let E=|D|/gcd(|D|,|b|). Evaluation at Y=m identifies R/pi R with Z/|D|,
since two is a unit modulo the odd determinant. Consequently

```text
A_b={F in R: bF in pi R}={F in R: F(m)=0 modulo E}.
```

The exact set of forcing vectors attainable with an integral forcing and
cofactor is

```text
{Gamma W: Gamma in B, Gamma W in R, Gamma X in R}
    = A_b intersect W B.
```

For the forward direction, b Gamma W=pi Gamma X. Conversely, if F=Gamma W
lies in A_b, the unique cofactor b*pi^(-1)F belongs to R and equals
Gamma X. This proof does not invert W. If W is regular, W B=B; if it is
singular, the rational-support condition remains essential. In polynomial
coordinates it is divisibility by gcd(W,T^K-2^d), or equivalently membership
in the column space of the full multiplication matrix. No component is
discarded, and no target integrality is assumed.

If F is a positive literal power vector, its cofactor ratios are dyadic.
The same literal cycle has denominator dividing the odd D. Its states are
therefore integers. The positive exponents and odd m,b make every state
odd. Positivity is checked with the actual cofactor; a rational or 2-adic
source alone does not provide the source identity with X in R.

## Constructing safe prime-power cancellations

Start with an integer column basis L of the source multiplication image,
after clearing only powers of two, and keep its full companion matrix
Z=b*pi^(-1)L. The actual source makes every Z coordinate dyadic. For an
odd prime p, clear dyadic denominators in Z and take the complete kernel
modulo p of the stacked matrix with blocks L and Z. A lifted kernel vector
n gives the new pair

```text
(L*n/p, Z*n/p).
```

Both vectors are dyadic integral. Conversely, every safe pair in p^(-1)L
arises from such a kernel class. Adjoin a basis of these pairs, recompute
an integer column basis and repeat at p. Every strict enlargement decreases
the relevant lattice index by a positive power of p; thus the process
terminates without an arbitrary valuation cutoff. For deficient rank use
the top nonzero determinantal divisor in the unchanged rational span.
The image stays in W B. Repeating at the needed odd primes gives the
corresponding simultaneous saturation; clearing a single residue layer
cannot replace the repetitions. Primes dividing K need no exception.

For comparison, F belongs to W R exactly when the inverse coefficient
vector is dyadic in the regular case. In deficient rank it must have the
same rational column span, and adjoining F must leave the odd part of the
top determinantal divisor unchanged. This decides the dyadic multiplier
class, which can be smaller than the full cofactor-safe class.

## Localization has hypotheses

Suppose W is regular and the odd lattice index [A_b:W R] is prime to E.
Inverting all integers prime to E makes W generate A_b after localization.
Under these hypotheses every E-admitted literal target belongs to the
localized source image. Regularity and index coprimality cannot be dropped.

The retained example

```text
e=(1,1,1,2,2,1,2,2,2,1,2),
v=(1,1,2,2,1,2,1,2,2,1,2),
m=3, b=-485, (K,A)=(11,17), D=-46075, E=95
```

has ranks (11,11771) and (11,9467). The odd source and target norms are
5415=95*57 and 95. In the normalized T basis the unique quotient is

```text
(28/57,8/57,-14/57,-4/57,7/57,2/57,
 -7/114,-1/57,16/57,1/114,-8/57).
```

Its denominator requires nineteen, a divisor of E. Nevertheless its product
with the actual source cofactor is dyadic in every coordinate, and the target
is literal. Thus prime-to-E localization is sufficient only under its
hypotheses; it is not a prohibition on this safe cancellation.

The singular sources at (8,12) give another useful distinction. For
e=(1,1,1,2,1,2,2,2), b=-85, the source factor is T^2+2T+2 and the odd top
determinantal divisor is seven. Cancelling only the admission prime 29 does
not enlarge the module; cancelling seven produces the retained lower-period
targets. For e=(1,1,2,1,2,2,1,2), b=-145, the source factor is T^2+2 and
the odd top divisor is one. Its target (1,2) repeated four times, rank
(2,1015), is already dyadically reachable. A decoder that misses it has a
selection defect, not a source-mode incompatibility. The complete support
check on these two cells confirms these statements.

## Primitive return without merging shift orbits

For source prefix E_s(i)=sum_(j<i)e_(s+j), target prefix E_v(i), and mass
coefficients c_s, the signed trace weights are
`c_s*2^(E_s(i)-E_v(i))`. Keep every mass row and actual source trace row.
If the literal target has primitive period t dividing K, put
`A_t=sum(v[:t])` and define

```text
(P_t c)_(s+t)=c_s*2^(E_s(t)-A_t).
```

The target's repeated word makes P_t preserve the solution system. It has
order K/t: its accumulated exponent is A-(K/t)A_t=0. Averaging its finite
orbit gives an invariant solution even when the source matrix is singular.
Each distinct shift orbit remains separate. The target cofactor is unchanged
because pi is invertible, and hence the same literal states are returned.

For b=-85, the period-four target (1,1,2,2) repeated twice admits
`(5/7,1/14,-1/7,1/28,5/14,1/28,-1/7,1/14)`.
The period-two target (1,2) repeated four times admits
`(4/7,-1/7,2/7,-1/14,2/7,-1/14,2/7,-1/7)`.
The complete certificate checks the invariant identity on every shift, not
only the sum of coefficients.

## What these identities do not supply

The image theorem and saturation algorithm do not select a literal word or
prove rank decrease. The
[[research/g0_cycles/trace_integrality/cofactor_slices/slices|source slices and support cuts]]
make those requirements explicit. Finite admission counts do not prove
absence of source-conditioned correlations. Equivalence of a full descent
supplier with L526 does not rule out constructing the supplier.

Nor do all genuine control descents terminate at determinant at most three.
The 5x+1 sources with words (1,1,5) and (1,3,3) descend in original rank to
the period-two word (1,4), states (1,3), whose determinant is 32-25=7.
This is a changed-density return and retains its new full modulus.

These arguments and their limitations are author-recorded. Their finite
instances are checked in the
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|cofactor evidence]];
that computation is not an independent proof review or an ordinary-source
existence theorem.
