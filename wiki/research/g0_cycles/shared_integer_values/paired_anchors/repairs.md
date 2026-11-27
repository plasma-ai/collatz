---
name: research/g0_cycles/shared_integer_values/paired_anchors/repairs
desc: >-
  Exact failures from wrong roots, repeated words and unrelated residue roots, with a full-divisor block perturbation identity.
tags: []
sources: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:50Z
---

# research/g0_cycles/shared_integer_values/paired_anchors/repairs

***

All definitions are those of the
[[research/g0_cycles/shared_integer_values/paired_anchors/_index|paired certificate sketch]].
These examples determine which hypotheses a uniform size estimate
must retain; they do not refute its normalized primitive form.

## The root matters

The primitive unit word (2,1,2) has D=5 and minimum 23/5. Its
unnormalized source polynomial is P=X^2+4X+8, and

```text
gcd(core Res(X^4-96,P), core Res(3X^2-32,P))=25>D.
```

The equivalent balanced forcing (2,2,1) at epsilon=(2,2,1) has the
same cores, since it multiplies P by two. The minimum-discrepancy
rotation is (2,2,1), whose balanced forcing is (1,1,1); its paired
certificate is one. Thus positivity, powers-of-two coefficients and
even monicity of the literal source polynomial do not replace the
root condition. This is the exact refutation of
[[theory/g0_cycles/L2511_unrooted_opposite_anchor_bound/_index|the unrooted bound]].

## Repeated sources have a larger paired divisor

For the normalized word (3,1,1)^r, let r be a positive multiple of six
and put D_r=32^r-27^r. The source repeats the values 49/5,19/5,31/5,
so g=D_r/5. Its balanced forcing repeats (1,2,1) and is already stable.
Its polynomial factors as

```text
P_f=(X+4)^2 G_r,
G_r=(X^(3r)-32^r)/(X^3-32), G_r(3)=D_r/5.
```

At a root alpha of G_r, F_+(alpha)=Q(alpha-3) and
F_-(alpha)=Q(3-alpha)/alpha. The leading coefficient of G_r is one
and its constant term is a power of two. Taking products over its
roots shows that the core of either resultant against G_r is
G_r(3). That integer is coprime to six. The remaining cores,
from the double root -4, are

```text
|(-1)^(r+1)*2^(r+2)-3|^2,
|3*(-1)^(r-1)*2^(r-2)-1|^2.
```

Write a=2^(r-2). Since r is a multiple of six, a=2 modulo seven;
the two unsquared values are 16a+3 and 3a+1. Their gcd is exactly
seven: 16(3a+1)-3(16a+3)=7 and both are divisible by seven.
Multiplicativity of the resultant therefore proves

```text
C_pm=C_pm0=49D_r/5>D_r.
```

The neutral norm is zero because of G_r, and h_0=f, so the stable
terms add nothing. This proves an infinite obstruction to dropping
primitivity. The evidence replays r=6,12,18. It is not a counterexample
to the primitive supplier.

## A primitive perturbation changes the true divisor

Replace some of the r blocks (3,1,1) by (2,2,1), at positions J,
numbered from zero at a block boundary. The block numerator is 49
for (3,1,1) and 37 for (2,2,1); both have three letters and total
exponent five. Summing their weighted contributions gives exactly

```text
5N=49D_r-60 sum_(j in J) 32^j*27^(r-1-j).
```

If J is nonempty, put a=min J and b=max J. Since g=gcd(D_r,N)
is coprime to six, the equation implies

```text
g divides 5 sum_(j in J) 32^(j-a)*27^(b-j).
```

Indeed g divides sixty times the original sum; cancel twelve modulo
g and then the invertible powers 32^a and 27^(r-1-b). This keeps
every prime power of g. A single changed block gives g<=5<D_r
for r>=2. With physical forcing c, the right side is multiplied by c.
The operation changes the actual source and its g; it is not a
return preserving integrality from the repeated source.

The sixteen retained examples use r=6,12,18,24 and defect sets
{0}, {0,1}, {0,2}, {0,1,3}. The exhaustive and seeded primitive
block tests in the evidence retain both the unit forcing and the
minimum-three condition; both opposite-anchor bounds survive them.

The displayed bound grows with the defect span and need not be
strict for widely spread defects. There is no reduction of arbitrary
unit words to these blocks. Moreover their balanced forcings are
bounded by the repeated (1,2,1) vector, so inverse positivity bounds
their actual heights by 49/5. This family is a useful calibration of
the failed norm construction, rather than a hard unbounded-height
instance of the target.

## Common primes need not use the same root

The anchor identity is

```text
3F_+-X^2 F_-=Q(X^2-9).
```

For a prime not dividing six, a common root of the two anchors is
therefore 3 or -3. A prime shared by their resultants can instead
arise at different roots. The primitive unit word (1,1,2,1,3,2)
normalizes to (3,2,1,1,2,1). It has D=295, minimum 1009/295, g=1,
and

```text
P_f=X^5+8X^4+32X^3+64X^2+128X+512,
A_+(f)=334571, A_-(f)=437, C_pm=19.
```

Modulo nineteen, gcd(P_f,F_+)=X+4 and gcd(P_f,F_-)=X+11.
The two roots are fifteen and eight, and the two gcd polynomials
are coprime. Thus the same-root identity does not bound the gcd
of the norms. C_pm0=1 removes this particular alias.

One stable observation still need not recover g exactly: the primitive
word (1,2,2,1,2,2,1,1,3) has D=13085, g=5 and C_pm0=25.
The needed conclusion is a strict upper bound below D, not a
universal equality with g. No such bound is proved here.
