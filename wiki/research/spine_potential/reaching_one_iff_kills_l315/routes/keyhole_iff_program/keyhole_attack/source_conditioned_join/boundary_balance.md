---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/boundary_balance
desc: |
  Exact inverse-tree boundary balances retain the ternary discrepancy and
  literal positive-one correction. Boundary cardinality is nondecreasing,
  the reciprocal correction is summable above a fixed minimum, and an
  arbitrarily deep actual pd family defeats positive boundary descent.
tags: []
sources: []
created: 2026-10-21T10:39:12Z
updated: 2026-10-21T10:39:12Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/boundary_balance

This author-recorded argument by Plasma AI tests a boundary mechanism for the
[original-source availability theorem](_index.md). The proposed mechanism
would charge source advances to omitted doubling edges and force the
[complete inverse controller](source_height.md) to acquire a vertex below
the original seed. The identities below are exact, but neither boundary
cardinality nor accumulation of their positive reciprocal correction gives
that conclusion. The signed ternary term remains uncontrolled.

## The exact finite cut

Let `x` be a positive integer, `H>=x`, and let `A=A(x,H)` contain precisely
the positive ancestors of `x` whose entire joining paths lie in `[1,H]`.
Suppose `x` has no positive-time return to itself within that interval.
In particular this holds at every endpoint of a nonperiodic source.
Put

```text
B={z in A: 2z>H},                 O={z in A: z=2 mod 3}.
```

Every positive odd inverse `(2z-1)/3`, for `z in O`, belongs to `A`.
All other inverse edges are doubles; precisely those based at `B` leave the
height interval. Every vertex other than `x` has exactly one outgoing edge
within `A`, its actual shortcut step. The endpoint has none: an outgoing
edge back into `A` would give a return to `x`.

Consequently there are `|A|-1` internal edges and

```text
|A|-1=(|A|-|B|)+|O|,             |B|=|O|+1.             (1)
```

At actual source cuts `A_t=A(x_t,H_t)`, the sets `A_t` are nested.
Thus `O_t` is nested and **boundary cardinality is nondecreasing**, even
though individual boundary vertices leave the boundary when a new double
becomes admissible. More explicitly, with `N_t=A_(t+1)\A_t`,

```text
B_(t+1)\B_t={z in N_t:2z>H_(t+1)},
B_t\B_(t+1)={z in A_t:H_t<2z<=H_(t+1)}.              (2)
```

Both newly admitted doubles and the resulting odd quotients are present in
the full new closure. In particular, the net boundary count is exactly
`|O_(t+1)\O_t|`, not the negative of the number of newly opened doubles.

For any real-valued function `f` on positive integers define

```text
R_f(z)=f(z)-f(2z)-1_(z=2 mod 3)*f((2z-1)/3).
```

Counting each internal child once gives the general identity

```text
sum_(z in A) R_f(z) + sum_(z in B) f(2z) = f(x).       (3)
```

No residue distribution assumption enters (3). If the same `f` is used at
successive cuts, the change of its entire left side is just
`f(x_(t+1))-f(x_t)`. Adding the interior correction to make an exact
boundary balance therefore recovers an ordinary source-state potential;
it does not create a further independent term. This does not classify all
functions `f`, or resources depending on path history or the whole set.

The return assumption matters. At `x=1,H=8` the closure contains the
two-cycle. Every vertex has an internal outgoing edge, so (1) instead has
`|B|=|O|` and the left side of (3) is zero. A natural H1 source is
nonperiodic, so this exception is absent in the intended application.

## The positive-one correction has a finite total budget

Take `f(z)=1/(z+1)` and define

```text
b(A,H)=sum_(z in B) 1/(2z+1),
q(A)=sum_(z in A) (3*1_(z=2 mod 3)-1)/(2(z+1)),
e(A)=sum_(z in A) 1/(2(z+1)(2z+1)).
```

The literal `+1` gives the exact inverse identities

```text
f((2z-1)/3)=3/(2(z+1)),
f(2z)=1/(2(z+1)) + 1/(2(z+1)(2z+1)).
```

Substitution into (3) yields

```text
b(A,H)=1/(x+1)+q(A)+e(A).                            (4)
```

The correction `e(A)` is positive, while `q(A)` has both signs and reads
the actual ternary guards. It cannot be removed by assigning one third
of a set's vertices to each residue class without a separate theorem.

If every vertex is at least the original positive integer `n`, then

```text
0<e(A)<sum_(z=n)^infinity 1/(4z(z+1))=1/(4n).         (5)
```

The strict termwise comparison follows from
`2(z+1)(2z+1)>4z(z+1)`. Along nested cuts, the added corrections are
nonnegative and telescope to a total less than `1/(4n)`. Counting a
vertex again at a later cut would count the same contribution twice.
On a source tending to infinity, `1/(x_t+1)` tends to zero, so (4)
still leaves the signed balance between `b(A_t,H_t)` and `q(A_t)`.
An unbounded number of new vertices does not make (5) diverge.

This settles the proposed repair that would accumulate the positive
correction alone until it exceeds every fixed original-seed budget.
The correction is summable even on an infinite set of distinct positive
integers above `n`. It does not settle a different, signed estimate using
full H1 and the actual quotient structure of `A_t`.

## Arbitrarily deep actual pd cuts can increase boundary mass

For every even integer `d>=22`, take

```text
n=2^d-1,                x=T(n)=3*2^(d-1)-1.
```

Both `n` and `x` are pd against their entire actual futures. Here is a
finite-bound proof, without guessing their eventual orbits. For any positive
`u`, the [attained-score estimate](_index.md) gives

```text
2^(3d(T^k(u))-2k) <= (u+1)^3 (27/32)^k.
```

For `n+1=2^d`, this is strictly below `2^(3d)` for every `k>0`.
For `x+1=3*2^(d-1)`, it is strictly below `2^(3(d-1))` for `k>=20`,
since `32^20>27^21`. For `0<k<20`, the actual initial odd run at `x`
has depth `d-1>=21`, and its score drops by five at each step. These
ranges prove the two whole-future pd statements.

Since `3 | n` and `n<x<2n`, the first two complete source-height
closures are exactly

```text
A_0={n}, H_0=n,             A_1={n,x}, H_1=x.
```

All their vertices are boundary vertices. No source or closure minimum
drops, the two depths can exceed any prescribed threshold, and

```text
|B_1|-|B_0|=1,
b(A_1,H_1)-b(A_0,H_0)=1/(2x+1)>0,
q(A_0)=-1/(2(n+1)),          q(A_1)=1/(6(n+1)).        (6)
```

More generally, any boundary sum with a fixed positive weight at `x`
increases at this advance, because the old boundary is retained and
`x` is added. This refutes that local decrease law even at arbitrarily
high actual pd depth. It is a family of natural local controls, with `n`
changing with `d`; it asserts neither H1 nor an obstruction to a law that
uses additional whole-tail information.

The first-step control must not be extended to a claim that a source
which is a multiple of three has no smaller ancestor within its entire
first odd-run height. The exact control

```text
T^8(4863)=124658=T^30(4263),             4263<4863,
source word:    11111111,
candidate word: 111011011111011001101001111111
```

has both joining paths at or below `124658`. The source has initial depth eight
and is a multiple of three. The full closure at that endpoint and ceiling
has 209 vertices, with minimum 4263. The candidate has 22 ones and carry
`73051183025`. Thus allowing a whole actual run can change the minimum;
the local family above does not supply a universal run obstruction.
No H1 premise is asserted for this finite control.

## Depth decoration and the changed attempt

There is also an exact depth inventory. Put `d(z)=v_2(z+1)`.
Even inverse vertices have depth zero, and an odd inverse has depth
`d(z)+1`. Counting internal children once gives

```text
sum_(z in A\O) d(z)=|O|+d(x).                         (7)
```

For a function `F` with `F(0)=0`, the corresponding identity is

```text
sum_(z in A\O) F(d(z))
 - sum_(z in O) [F(d(z)+1)-F(d(z))] = F(d(x)).         (8)
```

Thus these exactly corrected depth inventories likewise collapse to the
root depth. H1 cannot be applied to every vertex of the inverse closure:
it restricts late positions on one actual source. The
[pd-ancestor construction](pd_ancestors.md) tests that nonlocal repair
directly, constructing low-depth pd ancestors with the same H1 future and
giving the precise height cost of a depth-reset policy.

The post-mortem is to keep the signed ternary term and the distinction
between source positions and other ancestors. Boundary count cannot serve
as a decreasing resource; the positive reciprocal correction cannot be
spent as an unbounded cumulative resource; adding the exact statewise
correction only telescopes. A reopening needs an additional estimate on
the signed term or a resource using more than these balances. The
original smaller-join theorem is still open. The
[evidence](evidence/_index.md) checks actual finite closures and the
parameter controls; the infinite conclusions rest on the proofs above.
