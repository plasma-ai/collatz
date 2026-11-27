---
name: theory/g1_tower/L1464_three_phase_hankel_valuation/_proof
desc: |
  A three-phase Fourier moment expansion has seven nodes per packet block,
  with a unique least determinant term at orders divisible by seven.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:12:06Z
---

# theory/g1_tower/L1464_three_phase_hankel_valuation/_proof

***

## The seed and the determinant

Write `phi(j)=sum_(r=1)^j ceil(r/3)` for nonnegative j, with the
quadratic formula in the statement defining its extension to all integers.
Composing g=1 resets on `d_j=d+ceil(j/3)` gives the unique compatible
2-adic seed `rho=-3^(-d)F(z)`. This follows by dividing the composed
carry sum by its odd bank coefficient: its lth term is
`3^(-d) z^l q^(-phi(l))`. The omitted endpoint term tends to zero
2-adically. If one integer M realizes every prefix, M=rho in Q_2.
This is an implication from the integer hypothesis, not its converse.
The series also converges over the reals, but its two values are never
identified.

At M=rho, put `u_j=v_j/z^(j+1)`. Forward tail subtraction and then the
same backward recurrence give, for every integer j,

```
u_j=sum_(k>=1) z^(k-1) q^(-phi(j+k)+phi(j)).
```

This converges in Q_2, including at each negative j. Factoring the powers
of z from rows and columns gives `D_(n,a)=z^(n(n+a)) det(u_(i+j+a))`.
Auxiliary negative indices are rational forms in the same M; they are
not assertions that the integer orbit has a negative-time past.

## Fourier packets

Work in a finite extension containing a cube root of q and a primitive
cube root of unity. Each k in the tail contributes nodes
`q^(-k/3) zeta^t`. If 3 divides k, there is just t=0 and its weight
has valuation `(d+1)(k-1)+phi(k)`. Otherwise there are three nodes,
each with weight valuation

```
(d+1)(k-1)+phi(k)-2/3.
```

To see the latter exactly, remove the common factor `q^(-phi(k))`
from the three residue classes of j. For k=1 mod3 their phase factors
are `(1,q^(1/3),q^(2/3))`; for k=2 mod3 they are
`(1,q^(2/3),q^(1/3))`. In each Fourier coefficient the term of
valuation -2/3 is unique, so it cannot cancel. Division by 3 is a
2-adic unit. For k divisible by 3 the three phases are equal.

Each node at level k has valuation k/3. Differences within its packet
also have valuation k/3, since distinct cube roots of unity have unit
difference. Differences across packets have valuation the smaller k/3.
Thus a determinant term with sorted levels l_0,...,l_(n-1) has valuation

```
(d+1)n(n+a)+sum_i[(d+1)(l_i-1)+phi(l_i)
 -(2/3)1_(3 does not divide l_i)+(2(n-1-i)+a)l_i/3].
```

Every three consecutive k supply 3+3+1=7 nodes. At n=7b the first n
nodes are the complete packets 1,...,3b. Any other subset increases
at least one sorted level. For each position i its summand is strictly
increasing on levels at least k_i when a>=-n/4. Indeed
`k_i>=(3i-4)/7`, and increasing a level by one increases its summand
by at least

```
2-2/3+(i+1)/7+[2(n-1-i)+a]/3
 >=4/3+5n/84 > 0.
```

There is therefore a unique least-valuation Cauchy–Binet term, namely
the complete first n nodes. Its valuation is the formula in the statement.
The infinite expansion is justified first on finite moment sums and then
by convergence: weight valuations grow quadratically and all higher
subsets have valuations tending to infinity. The unique least term
survives the limit. This proves exact valuation and nonvanishing.

For a=0, `k_i=(3/7)i+O(1)`. The quadratic weight contributes
`n^3/98+O_d(n^2)` and the squared Vandermonde contributes
`n^3/21+O(n^2)`, giving 17/294. More generally, a/n tending to sigma
adds sigma/14 to this cubic coefficient; the z factor adds only quadratic
terms for fixed d and a=O(n).

## Primitive integer evaluation

Clearing rational denominators and dividing the gcd of all coefficients
preserves nonvanishing at rho. If M is a positive integer realizing the
whole tape, it equals rho 2-adically, so P(M) is a nonzero ordinary integer.
Consequently `2^V<=|P(M)|<=M^deg(P)||P||_1`. Here positivity is used
for the simple M^deg(P) height bound. If `H=bit_length(||P||_1)`, then
`||P||_1<2^H`; thus any M at most `2^floor((V-H)/deg(P))` is excluded.
There is no need to prove that P has no other integer roots.

Exact rational pencil construction, full coefficient gcd, and independent
modular evaluation at rho give these finite d=1 certificates:

| n | shift a | H | V | excluded M up to |
| ---: | ---: | ---: | ---: | --- |
| 7 | 0 | 169 | 213 | 2^6 |
| 14 | 0 | 1089 | 1276 | 2^13 |
| 21 | 0 | 3329 | 3755 | 2^20 |
| 28 | 0 | 7473 | 8228 | 2^26 |
| 35 | 0 | 14059 | 15275 | 2^34 |
| 42 | 0 | 23740 | 25469 | 2^41 |
| 70 | 0 | 104347 | 109250 | 2^70 |
| 14 | -2 | 891 | 1065 | 2^12 |
| 28 | -4 | 6055 | 6792 | 2^26 |
| 42 | -6 | 19169 | 20890 | 2^40 |

All these polynomials have degree n. The evidence recomputes them; cached
success is not a premise. No asymptotic margin follows from the table.

## Controls and scope

Changing the odd multiplier to 5 preserves the node valuations but worsens
the real-height cost. The actual chart then requires `2^d m=1 mod3`.
Changing the offset to -1 changes the seed substitution to `+3^d M`;
the exact valuation still gives nonvanishing at its compatible seed.
Known cyclic controls have bounded depths and are outside this schedule.
Shared parity algebra does not exclude them. The three-phase expansion
uses the specified quadratic phi, which arbitrary H1 tapes do not supply.
