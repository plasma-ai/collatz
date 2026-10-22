---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/source_return_cost
desc: |
  An exact score charge gives positive pd density on every natural source.
  At nonperiodic source endpoints a bounded seed costs the source's own
  accumulated pd returns, up to a constant offset. Sublinear return budgets
  have only finitely many chances; full H1 does not pay the remaining height gap.
tags: []
sources: []
created: 2026-10-21T12:21:11Z
updated: 2026-10-21T12:21:11Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/source_return_cost

This author-recorded argument by Plasma AI gives an original-source cost
for the [finite pd-return operation](pd_return_controller.md). It decides
whether a bounded or sublinear number of fresh returns can remain a
cofinal supplier. It does not exclude earlier success or unrestricted
switching, and does not prove the [smaller-join theorem](_index.md).

## An exact charge supported on pd positions

Keep `d(z)=v_2(z+1)` and the computable whole-future score
`h(z)=max_(j>=0)[3d(T^j(z))-2j]`. Define

```text
delta(z)=h(z)+2-h(T(z)).                                (1)
```

The score recurrence gives `delta>=0`. At a non-pd state its future
term strictly dominates, so `delta=0`. At an odd pd state of depth
`D>=1`, the successor has depth `D-1` and therefore
`h(T(z))>=3D-3`; hence `delta<=5`. At an even pd state,
`h(z)=0` and `h(T(z))>=0`, so `delta<=2`. Thus, for every positive
integer,

```text
0<=delta(z)<=5*1_(z pd).                                (2)
```

For an actual source `x_t=T^t(n)`, let
`N(t)=#{0<=i<t : x_i pd}`. Telescoping (1) gives

```text
sum_(i=0)^(t-1) delta(x_i)=h(n)+2t-h(x_t) <= 5N(t).       (3)
```

This charge counts pd events. It is not a decreasing charge on an inverse
tree's minimum seed.

The attained-score bound gives `h(z)<=3log_2(z+1)`, and
`x_t+1<=(3/2)^t(n+1)`. Substitution into (3) proves the explicit bound

```text
5N(t) >= h(n)+t log_2(32/27)-3log_2(n+1).                (4)
```

In particular every positive natural source has lower pd density at least
`log_2(32/27)/5`, a positive number. This uses no convergence or H1
assumption. Equivalently, an exact integer form of the lower estimate is

```text
2^(h(n)) 32^t <= (n+1)^3 27^t 32^(N(t)).                (5)
```

For a first pd-return path of length `l` from an earlier pd vertex of
depth `D'` to a later pd vertex of depth `D`, every interior state is
non-pd. Equation (3) on this interval therefore gives

```text
3D'+2l-3D = delta(earlier vertex),     0<=delta<=5.        (6)
```

An immediate odd inverse has charge five. A longer return ending at
an odd ancestor has charge at most four; one ending at an even ancestor
has charge at most two. This retains the time and depth displacement of
each actual transition, rather than counting formal word types.

## The exact number of returns needed by a fixed joining seed

Assume the actual source has no repeated state, equivalently that it is
not eventually periodic. This is what nonperiodic means here. Let `m` be
a fixed positive integer with a join `T^L(m)=x_s`. Put

```text
a=#{0<=i<L : T^i(m) pd},
c=N(s),
epsilon(m)=0 if m is pd, and 1 otherwise.
```

At any pd source endpoint `x_t` with `t>=s`, the candidate's actual
path has length `L+t-s`. The minimum number of complete first-return
trees that must be expanded to include `m` is exactly

```text
q_t(m)=N(t)+a-c+epsilon(m).                              (7)
```

Indeed its pd vertices before the endpoint are precisely the initial
`a` vertices followed by the common-tail vertices counted by `N(t)-c`.
Each one completes an inverse first return. If `m` is non-pd, it lies
in the interior of one further return. If `m` is itself the endpoint,
the empty path has cost zero, as (7) states.

There is no shorter alternative word to that same endpoint. Two distinct
forward lengths from `m` to it would make the endpoint periodic, contrary
to the premise. Thus the count is an exact minimum, not merely the cost
of one chosen representation. Without nonperiodicity, (7) still counts
the specified appended path, but need not be the minimum: cycles can be
removed. The cycle `1 -> 2 -> 1` provides this negative control.

Now fix a finite seed bound `M`. Only finitely many `m<=M` join the
source. For each that does, the offset `a-c+epsilon(m)` is constant.
After their finitely many first joining times, (7) holds simultaneously.
Consequently there is a constant `C_(n,M)` such that every inverse path
from a pd source endpoint to any `m<=M` requires at least

```text
q_t(m) >= N(t)-C_(n,M)
        >= [log_2(32/27)/5]t-O_(n,M)(1).                 (8)
```

If none of these seeds joins, the assertion is vacuous. The argument
constructs no missing join and requires no actual H1 example.
For `M>=n` there is always a known witness to the cost: the original
source prefix reaches `x_t` from `n` and has minimum return count
`N(t)+epsilon(n)`.

It follows that a policy expanding only `k(t)` first-return trees, with

```text
N(t)-k(t) -> infinity,
```

eventually sees no seed in `1,...,M` at its selected pd endpoints.
In particular `k(t)=o(t)`, including every fixed return cap, has only
finitely many chances to find a seed below the original `n`. This is a
cofinal cost obstruction on the actual source. It is stronger than an
arbitrary numerical non-hit, but leaves all earlier chances open.

Full H1 makes the source nonperiodic, so this necessary cost applies
conditionally to the commissioned source itself. The complete controller
uses `k_j=N(t_j)+j+1`; its finite buffer eventually exceeds each constant
in (7). Thus it pays the return-count cost. Payment proves detection of
existing joins only, not terminal availability.

## What full H1 adds to this balance

The [whole-score formulation](pd_return_controller.md) says that full H1
is exactly `h(x_t)->infinity`. It also restricts the charge defect.
Define

```text
E(t)=5N(t)-sum_(i=0)^(t-1)delta(x_i) >= 0.
```

Under H1,

```text
E(t)=o(t),
h(x_t)=h(n)+2t-5N(t)+E(t),
limsup_(t->infinity) N(t)/t <= 2/5.                      (9)
```

To prove the first assertion, choose the H1 cutoff after which every
pd depth exceeds `V>=1`. All these pd states are odd. If their
successor is also pd, its depth drops by one and (1) gives `delta=5`,
so it contributes no defect. Otherwise the next state is non-pd.
Throughout the remainder of that state's odd run, depth decreases by one
per step while the non-pd label increases by two. Every one of those
states remains non-pd, including the even endpoint. Thus a pd position
with a nonzero defect is followed by more than `V` non-pd positions.
Such positions have asymptotic frequency at most `1/V`. Each defect is
at most five, and the finite prefix is harmless. Letting `V` tend to
infinity proves `E(t)=o(t)`. The identity in (9) is (3), and `h>=0`
gives its last assertion.

The natural lower bound (4) and the H1 upper bound (9) are compatible.
The score can escape while the source spends a linear number of pd
returns. Neither bound places an inverse vertex below `n`, nor controls
the ternary phase of a replacement for the known source path.

The attempted use of the source's own phase and charge therefore stops
at an exact cost, not a terminal-forcing inequality. A fixed or sublinear
fresh-return supplier is not a cofinal repair. The supported retry keeps
the linear source count, all actual quotients, interior terminals and
growing returns. It must still force an alternative seed below the same
original `n`; replaying the source only attains `n`. That remaining
implication is open, and no claim of whole-H1 exclusion follows from (9).

The [evidence](evidence/_index.md) checks (1)-(6) on declared finite
actual trajectories, the exact return decompositions and count offsets,
and the cycle exception. The infinite-time costs and conditional H1
limits rest on these written arguments at author standing.
