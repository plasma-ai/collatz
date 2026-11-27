---
name: research/g0_cycles/trace_integrality/segment_filters/two_tail_absorption
desc: "A full-mode composition absorbs the fifth for paired tails two and three and strictly contracts maximum."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/two_tail_absorption

***

## Full-admission subcase: tails of length two or three

### Statement

Let b be a positive odd integer and let e be the primitive word of a positive
odd integer 3x+b cycle. Suppose e is a cyclic concatenation of blocks
`1122` and `11222`. Then replacing them by `2121` and `12122`, respectively,
gives a nonfixed positive odd integer cycle of rank strictly below that of e.
All count gcds and all source modes are retained. The target maximum is
strictly below `697M/768` (the weaker non-strict bound is sufficient).

For b=1 this excludes the shape for the least nontrivial ordinary source.
It does not supply arbitrary source-shape coverage.

### Full-algebra construction

First apply Gamma_1=4(Y^2+8)/(Y^2(Y+2)), the paired smoothing of L2663. Set B=21; its polynomial center is
`(Y+4)/(8-Y^2)` and its scalar center at Y=3 is -7. The intermediate blocks
are B squared and `P=B squared followed by 2`. Leave B squared unchanged
and replace P by Q=12122.

With `Phi_R=(8-Y^2)rho_R-(Y+4)(2^sum(R)-Y^len(R))`, exact expansion gives

```text
Phi_(B squared)=0,
Phi_P=-512,
Phi_Q=-2(256+64Y-Y^5).
```

Therefore the second multiplier is the polynomial

```text
Gamma_2=(256+64Y-Y^5)/256,
Gamma_2(3)=205/256.
```

The cocycle proves the identities for every ordering of the two block
types. The complete composite is

```text
Gamma = (Y^2+8)(256+64Y-Y^5) / (64Y^2(Y+2)).
V=Gamma W,  H=Gamma C.
```

Its only nonconstant denominator is `Y+2`, a unit when A>K. No inversion of
W or C, field projection, division by the period, or assumption about a
nonunit source mode appears. These are identities of every forcing and
cofactor row. They furnish simultaneous signed source transport, including
separate shift-orbit closure, through the retained full-algebra consumer.

The factor-five cancellation is an actual-source integrality statement; it
is not a claim that `Y+2` cancels as a polynomial factor of Gamma.

### Full prime-power integrality from one actual source

At every original block boundary, the two scalar laws compose to

```text
y-b=(68/45)(x-b),
z+7b=(205/256)(y+7b),
z=(697x-1039b)/576.
```

Here x and b are integers. Hence the reduced denominator of z divides
`576=2^6*3^2`. But z belongs to the explicitly constructed literal rational
cycle with determinant D, so its reduced denominator also divides D.
Since D is prime to six, z is an integer. The same is then true at every
target phase, and every state is odd. This proves all target prime-power
conditions at once, including cases with `25 | E`; it never assumes that
the intermediate y was integral.

Positivity follows from the target's positive word, b>0 and D>0.

### Original-rank bound

For a nonconstant binary source cycle put `u=x-b`. Its forward affine rows
have nonnegative additive terms, at least one positive, and product slope
`3^K/2^A<1`; consequently every u is positive. At a block's start its source
state after the two ones is

```text
source_peak=(9/4)u+(7/2)b.
```

The target starts at

```text
z=(697/576)u-(19/32)b.
```

Propagate these coefficients along 2121 or 12122, including the endpoint.
For every target coefficient pair `(a,d)`, exact arithmetic gives

```text
a <= (697/768)*(9/4),
d <  (697/768)*(7/2).
```

Thus every target state is strictly less than `697/768` times that block's
source peak, which is at most M. The primitive target period is at most K.
It is nonfixed because its positive literal word contains both ones and
twos. This proves lower original rank even if the target period decreases.

### Counterexample tests and their limits

`evidence/util/tail_pair.py` derives the two Phi identities, checks every coefficient
inequality, then checks every forcing/cofactor row and every literal row
on twenty-two fixed positive-density fixtures. The fixtures include:

| K | A | gcd(K,A) | E | Intermediate denominators |
| ---: | ---: | ---: | ---: | --- |
| 5 | 8 | 1 | 1 | 1 |
| 29 | 46 | 1 | 1 | 1 |
| 34 | 54 | 2 | 5 | 5 |
| 74 | 118 | 2 | 5 | 5 |
| 87 | 138 | 3 | 1 | 1 |
| 148 | 236 | 4 | 725 | 5 |

The last row has a genuine square of five in E, not merely in an irrelevant
determinant, and the final target is integral. The all-mode proof is not
limited to the gcds of these fixtures.

The minus controls through 5 and 17, their negative 3x+1 mirrors, and the
negative fixed point do not satisfy this positive binary paired-block
hypothesis. The five-map controls have multiplier five, whereas Gamma and
the boundary constants here use multiplier three. Positive changed-forcing
sources *do* satisfy the theorem and receive real lower cycles, as they
should. The conclusion is a least-source exclusion, not a universal claim
that these controls have no cycles.
