---
name: theory/g1_tower/L1462_joint_carry_evaluation/_proof
desc: |
  Solvability of one congruence gives the exact joint ideal; two successive
  finite realizers identify every universal odd modulus.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:12:06Z
---

# theory/g1_tower/L1462_joint_carry_evaluation/_proof

***

## Exact intersection

Use evaluation coordinates `(e,u)=(UM+V,U)`. An element of J is
`x(h,a)+y(0,q)`. Its odd-congruence condition is

```
x(h-a Delta)-yq Delta=0 mod I.
```

It is solvable in y precisely when `delta=gcd(I,q Delta)` divides
`x(h-a Delta)`, which is equivalent to `e|x`. This proves the evaluation
ideal. At x=0, the least positive y is `I/delta`, giving the kernel.
Equivalently its coefficient is `lcm(q,I/gcd(I,Delta))`. The proof does
not require I odd; that restriction only describes the intended application.
If both q and Delta are units modulo I, e=1. The condition on q cannot
be dropped.

## An actual counterexample to dropping it

The shortcut map starts at x=129 and has depths `(1,1,1,3)` with all
three gaps 1. Its banks are `(65,49,37,7)`, since
`2^(d_(j+1)+1)m_(j+1)=3^d_j m_j+1`. The exact finite realizers are
`65+512t`, t>=0. Composition gives bank coefficient 27 and carries
`(9,12,16)`. Group carries 0 and 2 together, and put carry 1 with the bank.
The first group has outside part I=25; the other is `27M+12`, whose
root modulo 25 is R=19. Thus `gcd(25,65-19)=1`.

For this tape define J by the three integral row differences
`2^8(3^(d_j-1)m_j-M)`, j=1,2,3. Their coefficient vectors are
`(-64,64),(-112,112),(-13,333)`. In evaluation coordinates their
Hermite basis is `(512,3),(0,10)`. Therefore delta=5 and e=5. A basis
of the intersection in original coordinates is `(35,285),(50,-3250)`;
its evaluation ideal is `2560 Z`, its kernel coefficient is 50, and
its coefficient content is 5. The primitive form `(7,57)` evaluates
to 512 at M=65. Its nonzero dyadic evaluation implies
`7M+57>=512`, hence M>=65. Ignoring primitive normalization loses
this finite certificate.

## Universal odd moduli are coefficient content

Suppose odd H divides `U(r+t2^s)+V` for every nonnegative t. Subtracting
the t=0 and t=1 values gives `H|U2^s`. Since H is odd, H divides U,
and then V. The converse is immediate. Apply this to each lattice basis
vector. The gcd of all evaluations over the basis and over these two
realizers has odd part exactly the odd part of the coefficient gcd.
All prime powers are retained.

Dividing a joint form by such an odd content H preserves every universal
dyadic divisibility condition: H is a unit at 2. It puts the form in
the odd saturation of the original lattice. This assertion alone has no
asymptotic norm content. A modulus depending on one chosen M, rather than
on every finite realizer, is outside this universal-content statement.

## Integrality and controls

Each displayed finite chain uses one integer M throughout. Comparing
its different realizers refutes a finite tape-only claim; it does not
produce one integer realizing infinitely many prefixes. The lattice and
content statements apply unchanged to signed offsets and other odd
multipliers and therefore cannot alone exclude their cycles. Actual
3x-1 and 5x+1 cyclic controls are included in the evidence.
