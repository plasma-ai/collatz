---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/integer_edits
desc: |
  Actual integer pairs give finite searches through any fixed parity-edit
  budget. A quantitative matching bound turns sufficiently sparse edits
  into a real join. Bounded edits cannot postpone a first meeting
  indefinitely; the exact all-time minimum for a smaller join of 27 is 23.
tags: []
sources: []
created: 2026-10-21T13:54:24Z
updated: 2026-10-21T13:54:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/integer_edits

This author-recorded construction by Plasma AI is the integer retry of
[rational contraction and rounding](ternary_retraction.md). It keeps a
candidate `0<m<n` fixed from the start and compares its actual path with
the source of `n`. An edit can advance one path or both, so neither
times nor odd counts are required to agree. All intermediate states may
grow. A meeting at any pair of times gives the
[required actual source endpoint](_index.md).

The result is a finite arithmetic controller and a quantitative sufficient
coupling criterion. Full H1 has not been shown to supply the coupling.
The criterion is equivalent to availability after taking its unbounded
quantifiers; it is not claimed to be an easier proof of that missing link.

## Exact matches and actual edits

At state `(u,v)=(T^i(n),T^j(m))`, the four alignment moves are

| Move | Condition | New state | Edit cost |
| --- | --- | --- | --- |
| `M` | Equal parities | `(T(u),T(v))` | 0 |
| `S` | Different parities | `(T(u),T(v))` | 1 |
| `D` | Always | `(T(u),v)` | 1 |
| `I` | Always | `(u,T(v))` | 1 |

Here `D` deletes a source letter and `I` inserts a candidate letter
in an alignment. A path in this graph is exactly an edit alignment of
two actual parity prefixes. In particular, a source-only or
candidate-only step is permitted even when the current parities agree.
The initial seeds are not replaced after an edit.

Let `e=v-u`, and write `a=u mod 2`, `b=v mod 2`. The paired update is

```text
2e'=3^b e+(3^b-3^a)u+b-a.                                (1)
```

The two unpaired updates are

```text
2e'=2e+(2-3^a)u-a          for D,
2e'=3^b e+(3^b-2)u+b       for I.                        (2)
```

These are identities between actual integers. The terms `a`, `b`
retain the literal positive-one carrier. No transition is licensed by
just a real comparison or a valuation of the error. A terminal is the
exact equality `u=v`, not a change in the sign of `e`.

For two distinct integers, the exact number of consecutive matches is

```text
r=v_2(u-v).                                               (3)
```

When the parities agree, their common branch is affine with odd slope
numerator, so
`T(u)-T(v)=3^a(u-v)/2`. Its binary valuation decreases by exactly
one. For the first `r` paired steps the parities agree; at the next
position they differ. None of those matches merges the two states.
Equation (3) is an exact arithmetic limit on copying a source block,
not a guessed lookahead.

## A uniform finite horizon before the first meeting

Fix positive distinct seeds `n,m<=N`. Both paths satisfy

```text
T^i(n)+1 <= (3/2)^i(N+1),
T^j(m)+1 <= (3/2)^j(N+1).
```

For a nonnegative integer `s`, define `b_N(s)` as the least
nonnegative integer `b` such that

```text
2^(s+b) >= 3^s(N+1).
```

This is an exact integer definition. Define the increasing sequence

```text
F_N(0)=0,
F_N(r+1)=F_N(r)+b_N(F_N(r)).                              (4)
```

Suppose an alignment has not yet visited an equal-state pair and its
current maximum time is `s=max(i,j)`. Then

```text
0<|u-v|<max(u+1,v+1)<=(3/2)^s(N+1)<=2^b_N(s).
```

By (3), a following block of matches has length at most `b_N(s)-1`.
One further edit advances each path at most once. Since `b_N` is
nondecreasing, induction proves:

- Immediately after `r` edits, before or at the first meeting,
  `max(i,j)<=F_N(r)`.
- After `r` edits and one further block of matches, if no meeting has
  occurred, `max(i,j)<=F_N(r+1)-1`.
- A first meeting occurs immediately after an edit, so if its alignment
  uses at most `r` edits, both meeting times are at most `F_N(r)`.

A match cannot be the first meeting because its slope is nonzero on
the common parity branch. Initial equality is excluded by `n!=m`.
The argument permits cycles, different lengths and counts, arbitrary
source-dependent choices of edits, and edits before the longest available
match block has ended.

For a readable upper bound put

```text
beta=log_2(3)>1,             C_N=log_2(N+1)+1.
```

The ceiling defining `b_N` gives
`b_N(s)<=C_N+(beta-1)s`, hence

```text
F_N(r) <= C_N (beta^r-1)/(beta-1).                         (5)
```

The integer recurrence (4), rather than a floating-point evaluation of
(5), is used in the finite evidence.

## A finite controller and a sparse-edit implication

At a distinct pair, let `q=v_2(u-v)`. Enumerate every possible next
match-block length `ell=0,...,q`. At its end allow `D` and `I`, and
also `S` when the current parities differ. Apply the actual steps,
test equality, and recurse with one less available edit. If the edit
budget is exhausted at a distinct pair, matches alone cannot reach a
first meeting. Thus every branch terminates.

The tree is finite, and it includes every first meeting attainable through
the stated number of edits. Every alignment up to its first meeting decomposes
into these match blocks and edits, including an edit taken before the two
parities first differ.
For the original-seed problem use `N=n` and every `m=1,...,n-1`.
An accepted equality gives actual words and their literal endpoint
equation. The controller has no free ternary representative, independent
candidate-height cap, or restriction to pd terminals.

Allowing the edit budget to increase detects every existing finite
join. One can align any two joining finite words using finitely many
insertions and deletions. This completeness statement is not existence.

There is a stronger comparison interface that does not assume an
endpoint equation. Let `w_t(z)` be the first `t` actual parity bits
of `z`, and let `d_edit` be the usual edit distance with unit
insertion, deletion and substitution costs. If

```text
d_edit(w_t(n),w_t(m)) <= r,       t >= F_N(r+1),             (6)
```

then the two orbits meet. Indeed take such an alignment and follow its
actual pairs. If no equality occurred, its final maximum time `t`
would be at most `F_N(r+1)-1`. The first equality instead occurs
at times at most `F_N(r)`, and can be extracted by replaying the
alignment. When `0<m<n`, this gives the required smaller natural seed.

Consequently the following condition also forces a join:

```text
d_edit(w_t(n),w_t(m)) = o(log t)                           (7)
```

along an unbounded sequence of lengths. Equation (5) makes
`F_N(d_edit+1)=exp(o(log t))`, which is smaller than `t` eventually.
Equivalently, two disjoint positive natural orbits would have to satisfy

```text
d_edit(w_t(n),w_t(m)) >= log(t)/log(beta)-O_N(1).           (8)
```

No disjoint positive natural pair is asserted. The same sufficient
test works if `m=m_t` is chosen from `1,...,n-1` at each length:
the horizon uses the common bound `N=n`, and a single length satisfying
(6) gives a finite actual join. Conversely a fixed actual join gives
uniformly bounded edit distance between equal-length prefixes after
their finite unmatched beginnings and ends. Thus the existence version
of (7) is an equivalent coupling formulation of availability, with the
new quantitative extraction rule (6); it does not discharge its own
H1-dependent premise.

## What bounded edits do and do not exclude

A policy which copies arbitrarily long actual source blocks between at
most `r` edits cannot create its **first** meeting beyond (4). This
prices a different supplier from bounded word powers: the copied blocks
may be arbitrary, nonperiodic and source-dependent. It does not say that
a bounded-edit candidate cannot reach cofinally many source endpoints.
Once an earlier meeting exists, appending the common tail supplies just
such certificates at the same edit cost.

The distinction has a literal control. The prefixes

```text
n=63:    11111100,
m=27:    1101111101
```

meet at `182` at times eight and ten. The alignment
`IMIMMMMMMS` has three edits. The same alignment followed by
23 matches reaches `319` at times 31 and 33. Here

```text
F_63(0),...,F_63(4) = 0,6,16,32,57.
```

The later candidate time 33 exceeds `F_63(3)=32`; this does not
contradict the theorem, because the first meeting already occurred at
times eight and ten. Treating (4) as a bound on all later joined words
would be false. No no-go theorem for earlier success follows from it.

## Exact all-time obstruction to a small edit budget

There is also a complete actual-source control:

> The minimum edit cost of any alignment ending at a common state of
> `27` and any integer `m` with `0<m<27` is exactly 23.

Both times and both counts are arbitrary in this statement. It is not
a fixed-time search result. The proof is a finite graph certificate
whose reduction is as follows.

The retained literal trajectories for every seed `1,...,27` end at
1; adjoining the actual two-cycle gives complete finite futures. Let
`A` be the 71 states in the future of 27 and `B` the 34 states in
the union of the smaller seeds' futures. The complete alignment graph
has the `71*34=2414` pairs `(u,v) in A x B` and the three possible
successor pairs in the first table; the paired edge costs zero or one
according to the actual parities. The two unpaired edges cost one.
Every finite alignment at arbitrary times is a walk in this finite
graph, including paths which traverse the two-cycle repeatedly.

The asset [shadowing.json](evidence/assets/shadowing.json) contains a
nonnegative integer label `p(u,v)` for every pair. The checker verifies

```text
p(u,u)=0,
p(u,v) <= cost(edge)+p(next pair)              for every edge,
p(27,m)>=23                                 for every 1<=m<27.  (9)
```

Telescoping (9) along any walk to a diagonal vertex proves its cost
is at least 23. The same asset retains an actual alignment from
`(27,1)` to `(2,2)` with exactly 23 edits, along with both literal
words. Direct replay supplies the matching upper bound. This checks
the certificate rather than repeating its shortest-path discovery.
Raising the label at `(27,1)` is a negative control for the edge
inequalities and must be rejected.

Thus every fixed budget through 22 loses all smaller joins at every
endpoint of this actual source, although smaller joins exist. This
decides a tested bounded-edit supplier; it neither refutes an
H1-specific supplier nor proves a universal lower bound for larger
budgets. The source 27 converges and fails H1. The infinite-time
coverage comes from the checked finite closed graph, not from a
numerical stopping limit.

## The H1 forcing attempt and post-mortem

The intended repair was to start with a lower integer, use later high
pd information to align it with the actual source through long copied
blocks, and pay only occasional corrections. Equations (1)-(4) expose
the cost that a formal affine shadow omits: copying consumes the exact
binary valuation of the nonzero difference. An edit may replenish it,
but only through the actual new integers. Its size and ternary phase
cannot be chosen independently.

A bounded number of fresh corrections has a finite first-meeting
horizon. The complete control (9) additionally rejects every budget
through 22 at one original natural seed. The changed retry allows the
number of corrections to grow and uses (6), which turns sufficiently
cheap comparison into an actual meeting without a guessed endpoint.

The attempt to obtain cheap comparison from high pd depth by rounding
breaks on the [arbitrary-depth family](ternary_retraction.md): the
rounded candidate needs `D-1` edits over the initial run, while a
different actual smaller candidate needs only one. High depth does not
select the good ternary phase. This is a local failure, not a natural
H1 countermodel.

No argument here bounds the minimum edit distance to the finite set of
actual lower seeds by `o(log t)` using full H1. The actual source word
and its own copy have cost zero, but their seed is `n`; that observation
does not construct a lower seed. The positive whole-H1 exclusion link
has not moved. The retained contributions are the exact extraction
criterion, finite actual controller and scoped supplier decisions.
An attack using this interface still owes a source-arithmetic coupling
bound for an actual lower seed, or a different terminal construction.

The [evidence](evidence/_index.md) checks the exact matching law on its
stated finite grid, local moves on the literal controls, complete small
edit trees, and every
edge of the all-time certificate. The general horizon and sparse-edit
implication are the written author arguments above. No independent
verification or novelty claim is asserted.
