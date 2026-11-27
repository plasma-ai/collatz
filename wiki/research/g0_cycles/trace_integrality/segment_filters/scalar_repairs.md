---
name: research/g0_cycles/trace_integrality/segment_filters/scalar_repairs
desc: "Complete five-center scalar tests and closed-offset controls distinguish scalar failure from polynomial repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/scalar_repairs

***

## Attack the missing fifth by composition, including the failed repair

The first paired smoothing has multiplier

```text
Gamma_1=4(Y^2+8)/(Y^2(Y+2)),
11 2^t -> 2121 2^(t-2),  t>=2.
```

At block boundaries its rational states satisfy
`y=b+(68/45)(x-b)`. From one integer source, the only possible remaining
target-state denominator is five. The intermediate need not be an integer
cycle for a second algebraic operation to act on it.

### Complete five-center scalar absorption test

Try a second scalar ratio `mu=5r/q`, reduced, q supported on {2,3}, at one
of the integer centers `c in {-7,-5,-1,0,1}`. At each intermediate phase put
`T=5(y-cb)`. In the obstructed fixtures T is a nonzero integer prime to
five. For an integer target start

```text
z=cb+rT/q,
```

one must have `q | T`. This makes the same-period test complete: enumerate
all 6-smooth divisors q of T and all r giving `0<z<M`, then run the actual
map for at most K odd steps. There is no segment-length cutoff and no bound
on an unexamined smooth denominator.

Shorter primitive periods need a separate test because their maximum may
increase. Enumerate every proper divisor count pair `(k,Ak/K)` and all its
primitive positive words, without a maximum bound. If h is the 6-free part
of T, the existence of a smooth scalar ratio is exactly `h | z-cb`.

Results from `evidence/util/scalar_absorption.py`:

* Genuine E=5 fixture, tails (4): `K=6,A=10,D=295,b=59,M=571`.
  Ninety-four distinct starts and all six primitive (3,5) words are checked.
  Two starts represent one lower target cycle, of maximum 559. One is
  `z=217`, center -7, phase zero, `mu=225/256`, word `(1,2,1,2,1,3)`.
  The composed boundary law is `z=(85x-83b)/64` at source start x=221.
  Both target representations have full rational support.
* E=25 fixture, tails `(2,3,3,4,4)`:
  `K=26,A=42,D=1856180682775,b=74247227311,M=2186371203503`.
  All 10,655 distinct starts and all 125,970 primitive (13,21) words are
  checked. There is no lower target in this five-center smooth-ratio class,
  including every proper-period exception.

This is an exact failure of the stated scalar repair on E=25. It is not a
counterexample to an ordinary source or to a full-algebra repair. The full-determinant polynomial construction
repairs this obstruction by using polynomial filters and a full-D unit.

### Nonconstant boundary offsets: exact law, supplier still missing

Another repair abandons a single center. For a segment P->Q of equal
length l and sum s, propagate integer offsets by

```text
y=(p x+b t)/q,
2^s t_next = 3^l t + q rho(Q) - p rho(P).
```

A closed offset system with `gcd(q,D)=1` supplies integer target states;
the displayed affine equation and literal closure prove this, rather than
separate scalar modes. It still needs a useful closed offset system.

`evidence/util/offsets.py` tests seven explicit source-derived rational slopes
and all corresponding positive integer-offset starts below M at a minimum
source phase. No start cap truncated a test. The 5x+1 source through 13
recovers the genuine period-three descent to the cycle through 17 with
offsets `(4,10,4)`. The minus-5, minus-17, five-map-17, E=25, mixed-single-one
and four fixed generic controls supply no new same-density descent in this
family. This does not test the cross-density minus-17-to-minus-5 descent.
Closed-offset existence for an arbitrary ordinary source remains open.
