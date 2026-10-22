---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/source_height
desc: |
  Complete inverse closure below the growing source maximum gives a finite
  actual-source controller and a nonincreasing integer minimum. Any existing
  finite join is eventually absorbed on an unbounded source. Full H1 has
  not been shown to force a strict decrease below the original seed.
tags: []
sources: []
created: 2026-10-21T09:11:27Z
updated: 2026-10-21T09:11:27Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/source_height

This author-recorded construction replaces the two unsafe compression
rules in [inverse_policy.md](inverse_policy.md) and
[phase_transport.md](phase_transport.md). It is a complete controller for
detecting existing joins on an unbounded actual source. It is not a proof
that an H1 source supplies one.

## Finite exact transitions

Fix an original positive natural seed `n`. For each actual source time put

```text
x_t=T^t(n),                H_t=max_(0<=j<=t) x_j.
```

Let `A_t` be all positive integers that reach `x_t` by a finite actual
trajectory lying entirely in `[1,H_t]`, including `x_t` itself. This set is
constructed exactly by starting at `x_t` and repeatedly adjoining

```text
2z                           when 2z<=H_t,
(2z-1)/3                     when z=2 mod 3.
```

The second predecessor is a positive odd integer and is automatically below
`H_t`. The first predecessor is positive and even. These are all inverse
branches of the shortcut map. Keeping a visited set therefore computes `A_t`
after at most `H_t` distinct states. A retained path supplies its actual word,
count, time and carry. There is no word-period, odd-count, switching or
agreement-prefix restriction.

Set `alpha_t=min A_t`. The original source prefix lies within its own
maximum, so `n` belongs to `A_t`. Further,

```text
A_t subset A_(t+1),          1<=alpha_(t+1)<=alpha_t<=n.         (1)
```

Indeed append the actual edge `x_t -> x_(t+1)` to any path in `A_t`;
all its states lie below `H_(t+1)`. Thus this is an actual nonincreasing
integer quantity. No strictly decreasing law follows merely from (1).

Whenever `alpha_t<n`, a path from it to `x_t` proves the precise original
join required in [the target](_index.md). In particular this controller
does not confuse contraction below a late state with contraction below `n`.

## Growing source height absorbs every existing finite join

Suppose `H_t` is unbounded, and some positive `m<n` has an unrestricted
finite join `T^L(m)=x_s`. Let `M` be the maximum on that finite candidate
path. Choose `t>=s` with `H_t>=M`. Appending the source segment from `x_s`
to `x_t` gives a candidate path whose every state is at most `H_t`. Thus
`m` belongs to `A_t`, and it belongs to every later `A_u` by (1).

Consequently, on an unbounded source,

```text
some actual positive seed m<n shares a source endpoint
  iff exists t: alpha_t<n
  iff alpha_t<n for every sufficiently large t.                 (2)
```

This is a completeness theorem for the controller. It removes an independent
unknown bound on the candidate path's peak from the eventual detection
problem. It does not prove existence of that candidate. On a natural H1
source, the [attained-pd and natural-realizer arguments](_index.md) supply
the required unboundedness. The full H1 predicate has not been spent in a
strict-decrease argument.

## Why an early source-height ceiling can still fail

An actual smaller join can require a temporary excursion above the source's
maximum so far. Take

```text
n=19875,          x=T(n)=29813,
m=16543,         B=111110111110000,
T^15(m)=29813,    max candidate state=477008.                    (3)
```

This is the literal distributed-insertion control from the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|earlier exact construction]].
It is rechecked here as a height test, not a new discovery. At time one,
`H_1=29813` and the complete inverse closure is exactly

```text
A_1={19875,29813}.                                            (4)
```

The odd inverse of 29813 is 19875; doubling either value exceeds `H_1`,
and a multiple of three has no odd inverse. Thus no smaller join lies
within that early ceiling, despite (3). At the next record,

```text
x_2=44720=H_2,
A_2={19875,29813,39750,44720}.                                 (5)
```

All inverse branches are again exhausted directly. This rejects a local
claim that the current source maximum always covers an existing candidate.
It does not reject (2), whose premise is unbounded source height and whose
conclusion is eventual. The early-height claim has no H1 premise.

For the greedy counterexample `n=63`, the actual source maximum through
`x_39=911` is sufficient: the unrestricted closure contains 27. Thus the
complete controller recovers the actual join that the one-branch controller
loses. These finite tests distinguish the two failures: discarded arithmetic
phases and an early height ceiling.

## Remaining mathematical obligation

At a least positive H1 seed, all `alpha_t` would equal `n` until a successful
contradiction. The needed theorem is that full H1 prevents this stationary
minimum. Statement (2) makes that obligation equivalent to the original
availability problem on these sources; it has not made the hardest link
easier by renaming it.

There is an exact boundary available for a further attack. Every `A_t` is
closed under its positive odd inverses. The only height-forbidden inverse
edges are doubles from states above `H_t/2`. Any proposed boundary resource
must include the actual integer quotients at those states, permit new
boundary vertices when `H_t` rises, and use the full future pd quantifiers
to force a strict minimum change. Cardinality growth or a nonincreasing
minimum alone proves no such event.

The [boundary balance](boundary_balance.md) constructs the count and
reciprocal identities, including the exact change when doubles become
admissible. Its positive-one correction is summable above the original
minimum and its ternary term remains signed. The
[pd-ancestor analysis](pd_ancestors.md) gives full-future labels from a pd
root, but low-depth ancestors cannot inherit the source's late H1 cutoff.
Its normalized branches and monotone reset tests retain the original height
gap. These are tests of the proposed forcing mechanisms, not an existence
argument for a smaller vertex.

The post-mortem is therefore split. The greedy and fixed-precision
continuation suppliers have exact failures. Retaining all branches repairs
their completeness problem; allowing the source maximum to grow repairs
permanent loss through a fixed peak cap. The H1 liveness proof remains
unconstructed. No finite run of this controller, successful or not, supplies
that theorem or warrants a no-go result against all source-conditioned
variable-count policies.
