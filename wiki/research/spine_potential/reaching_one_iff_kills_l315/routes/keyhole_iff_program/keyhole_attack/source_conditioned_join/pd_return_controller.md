---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_return_controller
desc: |
  First pd returns cut every actual inverse path into finite transitions.
  Exact length and depth bounds control each transition; interior terminal
  tests and growing returns are essential. A source-time
  controller eventually detects every existing join, but H1 forcing remains open.
tags: []
sources: []
created: 2026-10-21T12:21:11Z
updated: 2026-10-21T12:21:11Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_return_controller

This author-recorded construction by Plasma AI attacks the
[original smaller-join obligation](_index.md) using the entire future-score
label. It gives finite, actual inverse transitions, with different counts,
times and word orders allowed. Its completeness statement concerns detection
of existing joins. It does not establish their existence under H1.

## Exact labels and the full H1 premise

For a positive integer `z`, use

```text
d(z)=v_2(z+1),
h(z)=max_(j>=0) [3d(T^j(z))-2j],
h(z)=max(3d(z),h(T(z))-2).
```

The maximum is finite and attained by the
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|attained-score estimate]].
The [backward-label argument](pd_ancestors.md) proves the recurrence and
`z pd iff h(z)=3d(z)`. A known pd endpoint labels every actual inverse
ancestor exactly, including its future beyond that endpoint.

The label is also computable from a proved finite lookahead. Choose `J`
such that `(z+1)^3(27/32)^J<1`. The attained-score estimate makes
every score at `j>=J` negative, whereas `h(z)>=0`. Thus the maximum
over `0<=j<J` is the whole-future maximum. In particular selection of
pd source times below needs no oracle for an infinite comparison.

On one actual natural source, there is the equivalent form

```text
H1(n) iff h(T^t(n)) -> infinity.                            (1)
```

Here H1 retains its full eventual quantifier over every pd position.
For the reverse implication, a pd position has `h=3d`. For the forward
implication, fix `V` and pass the H1 cutoff for `V`. At a non-pd state,
the recurrence gives `h(T(z))=h(z)+2`. At a pd odd state of depth `d`,
the next state has depth `d-1`, so `h(T(z))>=3d-3`. Late pd states have
`d>V`, and their successors therefore have `h>=3V`. Choose one such
pd state using the unbounded pd times supplied by the attained-score
argument. Thereafter a non-pd step increases the label, and every pd step
ends with label at least `3V`. Thus the whole tail has `h>=3V`.
This proves (1), not a uniform assertion over other seeds' initial states.

Equation (1) makes the available H1 information explicit. It does not
compare any inverse ancestor's height with the original seed.

## Finite first-return transitions

Start at an actual pd vertex `x`, with `D=d(x)`. An inverse path uses

```text
E(z)=2z,
O(z)=(2z-1)/3     only when z=2 mod 3.
```

Both are positive integer predecessors. At each new vertex `y`, propagate
`h(y)=max(3d(y),h(z)-2)`. Stop the path at its first positive-length pd
vertex. Test every visited vertex, including the non-pd interior, against
the fixed terminal condition `0<y<n`. Call the resulting finite tree
`R(x)`. No branch is discarded because its height increased.

If `D=0`, every inverse child is already pd, so every return has length
one. If `D>=1`, an immediate odd inverse is pd of depth `D+1`. Every
other path starts with `E`, at a non-pd vertex of label `3D-2`.
At every non-pd interior vertex at inverse distance `i`, the label is
exactly `3D-2i`. Consequently every first return has length at most

```text
b(D)=max(1,ceil(3D/2)).                                    (2)
```

Indeed after that many decrements the inherited label is nonpositive,
and the new vertex must have label equal to its own `3d`. All-even
inversion attains the bound for `D>=1`, ending at a depth-zero pd vertex.
The tree has at most two children per vertex and is finite by (2).
This is a proved bound, not a search cutoff.

There is also a depth bound. For a return of length `l>=2`, let its
final depth be `D'`. If the last inverse is even, `D'=0`. Otherwise
the preceding non-pd vertex has depth `D'-1`, whence

```text
3D-2(l-1) > 3(D'-1),
3D' <= 3D-2l+4.
```

The initial even inverse means that the last odd chain has length at
most `l-1`, so `D'<=l-1`. Combining the inequalities gives

```text
D' <= floor((3D+2)/5).                                    (3)
```

For `D>=1`, the two types are an immediate odd inverse, raising depth by one,
and a longer first return, whose depth obeys (3). This is a strict depth
reduction when `D>=2`; at `D=1` the final depth can still be one. The first type
decreases height; the second has no universal height sign. For example,
from the pd root `319` of depth six, the word `110110` gives the pd
ancestor `251` of depth two, while the all-even return grows to `163328`.
Words here and below are written in forward order from the ancestor.

The number of odd steps in one return, or in one of its interior
prefixes in inverse order, is at most

```text
r(D)=max(1,b(D)-1).                                        (4)
```

For a longer return its first inverse step is even; an immediate odd
return has count one. Starting at depth `D`, after `i` completed
returns depth is at most `D+i`. Hence the full tree through `k` returns
has total length and odd count at most, respectively,

```text
B(D,k)=sum_(i=0)^(k-1) b(D+i),
R(D,k)=sum_(i=0)^(k-1) r(D+i).                             (5)
```

These bounds include all interior terminal tests in those `k` trees.
They allow unboundedly many returns; they impose no repeated-word form.

## Composition with the actual source clock

Select actual pd source times `t_j` tending to infinity, indexed by
positive integers `j`. Such a sequence exists for every positive natural
source. At the endpoint `x_(t_j)`, use its pd label to label the entire
known source prefix backwards. This computes exactly

```text
N(t_j)=#{0<=i<t_j : x_i is pd}.
```

From that endpoint expand every first-return tree through

```text
k_j=N(t_j)+j+1                                           (6)
```

returns, testing the root and retaining all interior terminal tests.
Equations (2)-(5) make
each expansion finite and effective. All states and ternary quotients are
actual, and the terminal comparison stays below the original `n`.
There is no requirement that another seed preserve the source's prefix.

This controller eventually detects **every existing finite join**, even
without an unbounded source-height premise. Suppose
`T^L(m)=x_s`. For any selected endpoint after `s`, append the common
source tail to that candidate path. Let `a` count candidate pd vertices
before the join, at indices `0,...,L-1`, and let `c` count source pd
vertices at indices `0,...,s-1`. The number of candidate pd vertices
before the selected endpoint is exactly

```text
N(t_j)+a-c.                                             (7)
```

The common-tail terms agree because pd reads the entire future. In
reverse order, each of these pd vertices completes one first-return
transition. If the candidate seed itself is non-pd, its final segment
is an interior path in one additional transition. Thus at most
`N(t_j)+a-c+1` expanded transitions include `m`. For all sufficiently
large `j`, (6) supplies them. If `m<n`, a terminal test succeeds.
Conversely every successful terminal test supplies an actual smaller join.

This proof preserves a finite time offset rather than requiring source
and candidate counts or lengths to agree. A finite cap on the number
of returns would not give it. The construction is an alternative to
[growing source-height closure](source_height.md); it uses a proved
finite return bound instead of an independent candidate peak bound.
Both are detection theorems, not availability theorems.

The [original-source return cost](source_return_cost.md) makes (7) an
exact minimum when the source is nonperiodic, including the one additional
transition for a non-pd terminal. It also proves
`N(t)>=log_2(32/27)t/5-O_n(1)`. Thus bounded or sublinear fresh return
budgets eventually miss every bounded seed on such a source. Formula (6)
pays this necessary cost; it does not force a successful branch.

## The forcing attempt and its boundary

The proposed first forcing step was that large pd depth would make one
of these complete returns contract. It is false even for actual
whole-future pd roots with an existing smaller join. The
[phase-trap construction](pd_return_controls.md) proves a stronger scoped
statement: for every depth `D>=1` and return horizon `k>=1`, there is
such a root at which every nonempty path through those `k` returns is
larger than the root. All these controls converge and fail H1.

Two further omissions have exact controls on that page. Testing only pd
vertices can miss every smaller ancestor, and retaining only smaller
completed return vertices can lose a real join at a later source endpoint.
The full construction above repairs both omissions. Its source-clock
composition repairs a fixed return horizon for detection of existing joins.

Trying to use (1) to finish the argument still leaves an unsupported
step: labels diverging along the source do not force a small vertex in
any expanded inverse tree. The earlier
[off-source pd construction](pd_ancestors.md) already prevents applying
the source's H1 cutoff uniformly to those trees. Depth reduction (3)
can be paid by large height growth, while a terminal need not be pd.
No estimate coupling that growth to the original seed has been proved.

The source's own word does pay some ternary cost, but this alone gives
no new smaller seed. For example, if a selected endpoint `x>n` satisfies
`x=1 mod 3^R`, the phase-trap lemma forces the actual source prefix to
have more than `R` odd steps, since its inverse already reaches `n<x`.
Passing that count horizon with the source word merely recovers `n`.
Replacing its first unprotected quotient by a smaller one would require
new integrality and continuation arguments. Neither the source count nor
the label escape in (1) supplies them. Thus resetting a comparison anchor
along the known source path is not a terminal-access proof.

The remaining terminal-access condition for (6) is equivalent to the
assigned availability problem. It is not presented as an easier new proof
sketch. The held contribution is the finite return operation and its
complete source-time composition, together with exact decisions against
the tested pruning rules. No positive whole-H1 exclusion link is claimed
to have moved. A changed forcing argument must use the actual quotient
and later source H1 information to pay for growing returns and reach an
interior or endpoint state below the same original `n`.

The [evidence](evidence/_index.md) checks finite transition trees, exact
whole-future labels, the source and candidate decompositions, and the
counterexample parameters. The all-parameter and infinite-time statements
rest on the written arguments at author standing.
