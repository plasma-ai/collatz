---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/ternary_retraction
desc: |
  Positive rational inverse branches with ternary denominators retract to
  their first natural state. A nonintegral excursion cannot change that
  state. Rounding produces a smaller integer but can lose the chosen
  endpoint at arbitrarily deep actual pd roots with known smaller joins.
tags: []
sources: []
created: 2026-10-21T13:54:24Z
updated: 2026-10-21T13:54:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/ternary_retraction

This author-recorded argument by Plasma AI tests a proposed way to pay the
ternary guards in the [original-source joining problem](_index.md): first
contract in positive rationals with denominators that are powers of three,
then use the first natural state reached by the actual forward map. The
first-natural-state map is an exact invariant of every nonintegral
excursion. The proposed delayed payment therefore returns to the integer
where the excursion began. It supplies no new smaller integer.

Rounding changes that invariant by changing the state. It gives a smaller
natural seed, but preserving its actual future is a separate obligation.
An arbitrary-depth family below rejects preservation at the specified
endpoint. Neither result excludes all integer constructions with different
counts and times.

## Actual rational branches and the denominator rank

Let `D_3` be the positive elements of `Z[1/3]`. Write each element in
reduced form as `u=a/3^q`, with `a>0`, `q>=0`, and `3` not dividing
`a` when `q>0`. Its parity is the parity of `a`; this is its usual
residue modulo two because the denominator is odd. Define

```text
T_3(u)=u/2                  if a is even,
T_3(u)=(3u+1)/2             if a is odd.
```

Both branches stay positive and in `D_3`. On integers this is the
original shortcut map. Its actual inverse branches are

```text
E(z)=2z,
O(z)=(2z-1)/3              when z>1/2.                       (1)
```

The numerator of `E(z)` is even, and that of `O(z)` is odd after
reduction. Thus each displayed positive predecessor has the indicated
actual forward branch, even when it is not an integer. The literal one
is retained in (1). This is a parity statement over odd denominators;
it does not waive an integer guard.

Put `q(u)=q`. At a nonintegral state, the exact rank law is

```text
q(T_3(u))=q(u)             on an even step,
q(T_3(u))=q(u)-1           on an odd step.                   (2)
```

Indeed an odd step is

```text
T_3(a/3^q)=(a+3^(q-1))/(2*3^(q-1)).
```

The numerator is even. For `q>1` it is a ternary unit after division
by two, so precisely one denominator factor of three disappears. For
`q=1` the result is an integer. An even step divides the even numerator
by two and changes no factor of three. After every finite even run an
odd step occurs: its length is the finite valuation `v_2(a)`.
Consequently every `u in D_3` reaches a positive integer after exactly
`q(u)` odd steps and finitely many total steps.

Let `R(u)` be this **first** integer, and set `R(z)=z` on positive
integers. This is a finite actual computation, not a limit or a choice
of congruence representative. Its stopping time is zero at an integer.

In reverse time, at a nonintegral vertex, `E` preserves the rank and
every positive `O` increases it by one: the numerator
`2a-3^q` is a ternary unit. From an integer `z`, `O(z)` is integral
exactly when `z=2 mod 3`; otherwise it has rank one. Thus no inverse
step can restore integrality after the path has left the integers.

## Retraction of every nonintegral excursion

For an edge of the actual rational graph having a nonintegral endpoint,

```text
R(u)=R(T_3(u)).                                               (3)
```

If both endpoints are nonintegral, their first integer is the same
point on their common future. If the successor is integral, it is
exactly the first integer. The reverse interpretation is identical.
An edge between two integers is an ordinary integer Collatz edge;
only those edges can change `R`.

Suppose an inverse construction reaches an integer `z`, takes a failed
integer odd inverse, and then makes any finite sequence of positive
rational inverse steps. Every resulting state has retraction `z`.
Following its actual forward map to the first natural state returns
exactly to `z`. More generally, allow both forward and inverse rational
steps, arbitrary lengths and counts, and temporary growth. As long as
the excursion has no intervening integer, (3) remains constant. The
first integer reached on returning is the departure integer.

Thus rational detours can be deleted from any such walk between
integers. They do not add an integer connection to the actual integer
graph. This does not prohibit rational parameters or estimates in a
proof of an integer construction. It rejects the specific supplier
that treats a small nonintegral inverse state as a smaller seed after
later denominator clearing.

The obstruction applies conditionally to the commissioned source itself.
If `n` were the least positive natural H1 seed, then `n>=3`, `n` is
odd, and `n` is not `2 mod 3`. An even `n` has the smaller H1
successor `n/2`; a seed `n=2 mod 3` has the smaller integral predecessor
`(2n-1)/3`; and `1,2` have the non-H1 two-cycle. Therefore

```text
r=(2n-1)/3,       0<r<n,       q(r)=1,       R(r)=n.            (4)
```

The rational seed `r` has the same whole H1 tail after one step. Its
small real size does not contradict natural leastness. Clearing its
denominator recovers `n`, and every nonintegral detour from it has the
same first natural state. This is an exact failure of that algorithm
under its actual hypothetical H1 premise, not an exhibited natural H1
counterexample.

For a finite control, `13/27 < 1` has the actual path

```text
13/27 -> 11/9 -> 7/3 -> 4.
```

It has three odd steps, and no earlier integer. The positivity argument
for integer endpoints must not be extended to all rational starting
values: nonpositive rationals need not stay nonpositive. Only positive
rational excursions are used here.

## Rounding repairs integrality but can discard the endpoint

Round `(2z-1)/3` to its nearest odd integer. For integer `z>=3` the
result is the explicit smaller positive seed

```text
J(z)=(2z-3)/3       if z=0 mod 3,
J(z)=(2z+1)/3       if z=1 mod 3,
J(z)=(2z-1)/3       if z=2 mod 3.
```

Every `J(z)` is odd, and its exact first image is

```text
T(J(z))=z-1, z+1, z, respectively.                           (5)
```

The two failed ternary guards have become signed unit errors at the
endpoint. Only the third case is already a join. Replacing `z` by a
neighbor in (5) does not transfer its future or H1.

Here is an all-parameter control for that attempted transfer. For
every `D>=5` with `D=5 mod 6`, put

```text
x=2^D-1,
s=J(x)=(2^(D+1)-1)/3,
m=(8x-5)/9=(2^(D+3)-13)/9.                                 (6)
```

Then `x=4 mod 9`, so both seeds are integral and
`0<s<m<x`. The rounded seed satisfies `T(s)=2^D`. Its entire
future consists of powers of two and the two-cycle, and never visits
`x`. In contrast,

```text
9m+5=8x,             T^3(m)=x,             word 110.          (7)
```

The integer endpoint lemma proves all branches in (7). In fact
`d(m)=2`; the candidate is not pd. The source `x` is pd at depth
`D` against its entire future, without assuming its convergence:
the attained-score estimate gives, for every `j>0`,

```text
2^(3d(T^j(x))-2j) <= 2^(3D)(27/32)^j < 2^(3D).
```

Backward labels from (7) give `h(m)=3D-6>6=3d(m)`.
At `D=5`, (6) is the exact control `x=31`, `s=21`, `m=27`.

There is also a precise finite-word cost. The first `D` source
letters are `1^D`; those of `s` are `1 0^(D-1)`. Their edit
distance, with unit insertion, deletion and substitution costs, is
exactly `D-1`: the difference in one-count is a lower bound, attained
by substitutions. Those of `m` are `110 1^(D-3)`, at edit distance
one from the source prefix. Thus keeping only the smaller rounded
integer discards an actual cheap correction supplied by a larger
candidate which is still below the same original bound `x`.

These are actual natural endpoints with arbitrarily high whole-future
pd depth and an actual smaller join. No H1 assertion is made for `x`.
The failure is at that specified endpoint; it is not a claim that
`s` never meets a later point of the source. For example the source
`31` also eventually reaches the two-cycle.

## Post-mortem and the integer retry

The rational relaxation tried to separate real descent from ternary
payment. Rank law (2) and retraction (3) show why it cannot: the unpaid
part is a tree attached to one already reached integer. More rational
steps, later source information and arbitrary switching within that tree
do not change the first natural state.

Rounding is a genuinely different operation. It leaves that tree but
replaces equality by the signed error in (5). Family (6) disproves
preservation of the chosen endpoint, even at high pd depth with a
successful alternative. A different integer continuation, a later
source cut, or retention of more candidates remains available.

The [integer edit construction](integer_edits.md) retains these actual
integer paths and their discrepancies, with both time and odd-count
displacement allowed. It proves a quantitative criterion under which
symbolic comparison returns a real meeting, and the exact cost of
copying source blocks with only bounded corrections. Full H1 has not
been shown to force that criterion for any seed below the original
`n`. The whole availability implication remains open.

The [evidence](evidence/_index.md) checks rational rank and retraction,
literal paths, the parameter family and its exact finite edit costs.
The universal retraction and conditional least-H1 conclusions rest on
the arguments above. No independent verification or novelty claim is
asserted.
