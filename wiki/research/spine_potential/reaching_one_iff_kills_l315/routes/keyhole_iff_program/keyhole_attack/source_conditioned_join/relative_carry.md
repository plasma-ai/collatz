---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/relative_carry
desc: |
  A primitive integer carry compares an actual source with an original
  lower seed. Local omission and valuation costs, compared with the
  preceding actual pd depth, transfer full H1 and force a finite
  terminal under leastness. The required source-dependent bound is open.
tags: []
sources: []
created: 2026-10-21T15:45:28Z
updated: 2026-10-21T15:45:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/relative_carry

This author-recorded construction by Plasma AI attacks the
[original smaller-join obligation](_index.md). It changes the comparison
used by the [parity-edit controller](integer_edits.md): the total edit
count, the odd-count difference, and the size of the carry may all be
unbounded. Two local quantities on the source's actual pd odd runs
first give a uniform sufficient condition. The source-clock refinement
then permits those quantities to grow with the preceding pd depth.
A proof that full H1 supplies the resulting bound for an actual lower
seed is still missing.

The conditional result does give an actual finite meeting under the
least-seed hypothesis. It is not an unconditional availability theorem,
and no easier whole-H1 proof sketch is claimed merely by naming its
remaining arithmetic bounds.

## Actual pairs and the primitive carry

Fix positive natural seeds `n,m`, with `0<m<n`. One may first choose
finite reference times `i_0,j_0`, retaining the actual prefixes from the
two original seeds. Write

```text
x_t=T^(i_0+t)(n),       y_t=T^(j_0+t)(m),
q_t=x_t+1,              r_t=y_t+1.
```

The subsequent paired steps use the same clock, but the original times
and counts need not agree. No seed is changed during the comparison.
For an actual parity bit `s`, the plus-one coordinate obeys

```text
q'=(3^s q+1-s)/2.                                      (1)
```

Thus the literal positive one is retained on the even branch. It cannot
be dropped when a power of two is removed from a relative slope.

Let `a_t` be the source one-count minus the candidate one-count after
the two chosen reference times, with `a_0=0`. Put

```text
A_t=3^max(a_t,0),       D_t=3^max(-a_t,0),
K_t=A_t r_t-D_t q_t.                                   (2)
```

Both coefficients are odd, coprime powers of three. The state retains
the actual `q_t`, the integer quotient
`r_t=(D_t q_t+K_t)/A_t`, and the signed integer `K_t`.
It is not just a congruence class. Initially `K_0=y_0-x_0`.
For the early choice `m=n-1` at zero reference times, an odd `n`
starts at `(a,K)=(0,-1)` and its first step reaches `(1,0)`.

Here is the exact transition, given the actual source bit `s=x_t mod 2`.
The candidate bit and new odd-count difference are

```text
b=s xor (K mod 2),          a'=a+s-b.
```

Writing `A',D'` for the powers belonging to `a'`, the new carry is

```text
K'=[f K+A'(1-b)-D'(1-s)]/2,
f=3^s D'/D in {1,3}.                                   (3)
```

Reduction of (2) modulo two gives the bit formula. Substituting (1)
for both actual paths gives (3). The displayed numerator is even.
In the case `D'/D=1/3`, necessarily `s=1`, so `f=1` is still an
integer. Conversely the recovered candidate and both original paths
verify the update; a formal pair `(a,K)` without its integer quotient
does not license an actual source.

The terminal is the actual equality

```text
q_t=r_t,      equivalently K_t=(A_t-D_t)r_t.              (4)
```

It is not `K=0`. A zero carry with `a!=0` gives
`q=3^a r`, which is nonterminal on positive integers. Conversely an
actual meeting can have nonzero carry: `T(4)=T(1)=2` has
`(a,K)=(-1,-6)`. The [controls](carry_controls.md) retain a nonterminal
zero-carry loop, including its actual quotient and natural realizations.

Every terminal gives the requested endpoint equation. The actual prefix
of `m` has length `L=j_0+t`, one-count `P`, and literal carry `C_B`, so

```text
3^P m+C_B=2^L T^(i_0+t)(n),             0<m<n.           (5)
```

The [branch and positivity induction](_index.md) certifies the actual
word from an integral endpoint equation. Here actual iteration already
constructs it. Its entire future, and therefore H1, agrees with the
source after the finite shift.

## Cancellation inside one source odd run

Consider a source odd run beginning at paired time `s`, with length
`d=d(x_s)`. A **candidate omission** is a candidate zero at one of
these `d` source-one positions. It increases `a` by one. A match
on which both bits are one leaves `a` fixed and gives

```text
K'=3K/2.                                                (6)
```

If `K!=0`, each such match consumes exactly one binary valuation.
In particular, when `v_2(|K|)<=B`, at most `B` consecutive source-one
matches are possible before an omission, a zero carry, or the end of
the source run. This statement concerns the primitive carry, not the
binary valuation of the actual state difference.

Suppose this run has at most `M` candidate omissions and every nonzero
carry on it has binary valuation at most `B`. Set

```text
R=(M+1)(B+1).                                          (7)
```

If `d>=R`, a zero carry occurs at some lag `ell<R`. Otherwise the
run could contain only `M` omissions and `M+1` match blocks of length
at most `B`, for a total of at most
`M+(M+1)B=R-1` letters. A nonzero carry cannot become zero on a
match; if the first zero occurs after an omission, its lag is in fact
at most `M(B+1)`.

At this zero carry the two depths agree, because (2) then relates their
plus-one coordinates by odd factors. Both depths equal `d-ell`.
They continue matching to the end of this odd run. This is an actual
integer cancellation; it does not choose a new congruence representative
or assert that the two values themselves have met.

Use the whole-future score

```text
h(z)=max_(j>=0)[3d(T^j(z))-2j].
```

Its maximum is finite and attained by the
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|attained-score estimate]].
The cancellation gives

```text
h(y_s)>=3(d-ell)-2ell=3d-5ell.
```

If `d<R`, nonnegativity of `h` suffices instead. In both cases,

```text
h(y_s)>=3d(x_s)-5R.                                    (8)
```

This local estimate permits arbitrarily large `a` and `|K|`.
Only omissions during this source run and the valuations of its
nonzero carries are bounded. Both qualifications matter: the controls
give arbitrarily many omissions at an actual deep pd source, and
arbitrarily long nonzero match blocks when the valuation bound is dropped.

## Full-H1 transfer and finite terminal access

Assume there are fixed nonnegative integers `M,B` and a cutoff such that
on **every actual source pd run** beyond that cutoff:

1. The candidate has at most `M` zeros during that source odd run.
2. Every nonzero primitive carry in the run has `v_2(|K|)<=B`.

Then

```text
H1(n) implies H1(m).                                   (9)
```

Here the finite reference shifts `i_0,j_0` do not affect either H1
predicate. To prove the implication, take a sufficiently late paired
time `t`. Let `s=t+j` attain the source maximum, so

```text
h(x_t)=3d(x_s)-2j.
```

The attaining state is pd: every later score is bounded by its attained
value. Apply (8) at `s` and shift the candidate comparison back by `j`:

```text
h(y_t)>=h(y_s)-2j>=h(x_t)-5R.                           (10)
```

The [whole-score equivalence](pd_return_controller.md) is
`H1(z) iff h(T^t(z))->infinity` on positive natural sources.
Consequently (10) proves (9), with every tail quantifier retained.
Bounds only at a subsequence of favorable pd positions would not justify
choosing the attaining state for every `t`.

There is an equivalent controller conclusion at the commissioned least
source. Start an actual `0<m<n`, optionally with the two finite reference
shifts, and stop at the first equality (4). Suppose the two uniform
run bounds above are guaranteed whenever the comparison has not stopped.
If the controller never stopped, (9) would make `m` a smaller positive
natural H1 seed, contradicting the choice of `n`. Hence it stops at a
finite actual terminal and returns (5). No bound on the stopping time
is asserted. This proof uses leastness and full H1, in addition to the
stated supplier bounds; it does not assume an endpoint or a common tail.

The bounds need hold only before a terminal. Continuing bookkeeping after
an already successful join is unnecessary and can make the relative carry
grow. The statement imposes no cofinal cost on certificates obtained by
appending an already shared tail.

One sufficient specialization is bounded `|a|<=A_*` and bounded
nonzero carry valuation `v_2(|K|)<=B` throughout the comparison.
During a source odd run, its omissions number exactly
`a_(s+d)-a_s`, so `M=2A_*` suffices. A finite set of carry states
supplies such bounds. The general criterion is weaker: it allows
unbounded count drift between runs and unbounded carry magnitude.
It does not require a fixed word, a bounded number of pumps, or a
bounded total edit count.

## Unbounded costs paid against the preceding pd depth

Uniform bounds are sufficient but unnecessary. Enumerate all actual
source pd times after the reference time as
`s_0<s_1<...`, and put `D_i=d(x_(s_i))`. Each following source
odd run has its own finite omission count `M_i` and maximum
nonzero carry valuation `B_i`, taking `B_i=0` if all carries
are zero. Set `R_i=(M_i+1)(B_i+1)`. There is no uniform bound on
any of these three sequences in this paragraph.

The sufficient source-clock condition is

```text
3D_i-5R_(i+1) -> infinity.                             (11)
```

It implies `H1(m)`, and therefore forces a finite terminal at a
least natural H1 source when it is guaranteed on a nonterminal
comparison. In particular, it suffices that, eventually,

```text
R_(i+1) <= (3/5-epsilon)D_i
```

for some fixed `epsilon>0`. Sublinear local cost relative to the
preceding pd depth is a stronger sufficient condition. This permits
unbounded omissions, unbounded binary valuations, unbounded count
drift and unbounded total edits.

Here is the exact interval argument. The
[source charge](source_return_cost.md) can also be read directly
from the maximum:

```text
h(x)=max(3d(x),h(T(x))-2),
delta(x)=h(x)+2-h(T(x)) in [0,5].
```

The upper bound follows from `d(T(x))>=d(x)-1`.
Moreover `delta(x)=0` whenever `x` is not pd. Therefore consecutive
pd times satisfy, with `g_i=s_(i+1)-s_i`,

```text
3D_i+2g_i-3D_(i+1)=delta(x_(s_i)) in [0,5].             (12)
```

For every `s_i<=t<s_(i+1)`, the local estimate (8) at the next
pd run and the candidate's own future maximum give

```text
h(y_t) >= 3D_(i+1)-5R_(i+1)-2(s_(i+1)-t)
       = 3D_i-delta(x_(s_i))+2(t-s_i)-5R_(i+1)
       >= 3D_i-5-5R_(i+1).                             (13)
```

Condition (11) proves divergence of the whole candidate score at
every sufficiently late time. If a terminal occurs, its actual word
already supplies (5); otherwise (13) transfers H1 and contradicts
leastness. No arbitrary long source prefix is preserved before the
candidate is chosen, and the gap `g_i` has been paid exactly, even
when it is much larger than `D_i`.

The preceding depth in (11) is essential to this argument. A
relative bound using only the next depth `D_(i+1)` would lose
control when that next depth and the intervening gap are large.
Full H1 makes both depth sequences tend to infinity. No bound on
their ratio has been proved from the actual-source hypotheses used here.

## What failure must cost on the actual source

The same calculation gives an exact conditional cost, rather than a
finite-search obstruction. Suppose `H1(n)` holds but `H1(m)` does not.
There are a fixed integer `V` and arbitrarily late candidate pd times
`t` with `h(y_t)<=3V`. At one such time put `H=h(x_t)>h(y_t)` and
let the future source pd state `s=t+j` attain `H`, with depth `d`.
Set

```text
r=ceil((H-h(y_t))/5),          1<=r<=d.                 (14)
```

There can be no zero carry at lag `ell<r` in this source odd run.
Such a zero would give
`h(y_t)>=H-5ell>h(y_t)`. Let `z` be the number of candidate zeros
in its first `r` letters, and let `B_r` be the largest binary valuation
of the nonzero carries at the first `r` positions. The match-block
count therefore gives

```text
(z+1)(B_r+1)>=r+1.                                    (15)
```

Full H1 makes `H` tend to infinity along these times. Thus the product
in (15) is unbounded. Under leastness, this alternative applies to every
fixed original candidate `0<m<n`. It includes its actual quotient and
may use a different future attaining pd state for each candidate time.
It supplies neither a natural H1 counterexample nor a universal failure
of joining. It states the arithmetic cost that a nonterminal bounded-run
supplier would have to overcome.

The source-clock version is quantitative in the source's pd depths.
For each of the arbitrarily late times with `h(y_t)<=3V`, choose
`s_i<=t<s_(i+1)`. Inequality (13) forces

```text
5R_(i+1) >= 3D_i-3V-5.                                (16)
```

These involve arbitrarily late pd intervals; H1 makes `D_i` tend
to infinity there. Thus every fixed lower candidate at a hypothetical
least H1 seed pays asymptotically at least `3/5` of the preceding
pd depth in this local product along infinitely many such intervals.
The estimate assumes that H1 fails for the candidate. It does not
price the appended shared tail of an already successful join, nor
does it provide a candidate that avoids the cost.

## Attempted forcing and the remaining gap

The attempted proof was to choose `m=n-1` early, use later long pd runs
to cancel its relative carry, and obtain termination from a small
arithmetic state. Equations (7)-(10) make the missing control precise
and show what it would buy: whole H1 transfer, hence an actual terminal
at a least source. This replaces a sublogarithmic total-edit demand by
local omission and valuation bounds.

Two proposed ways to obtain those bounds fail. Zero carry is not a
decreasing state: the exact nonterminal loop in
[carry_controls.md](carry_controls.md) returns to it, and is compatible
with arbitrary large initial natural pd depth and no displayed source
drop. Removing its ternary slope by an actual odd time shift leaves a
binary factor in the plus-one coordinate. Erasing that factor is not an
admissible shortcut step. The same page gives the exact lost endpoint.

The changed retry allows unbounded registers and first uses the two
local bounds rather than a finite-state assertion. Its source-clock
refinement (11)-(13) allows the local bounds themselves to grow, with
an exact payment for the gap between pd runs. But full H1 has not
been shown to select an actual lower seed satisfying that comparison.
The explicit
two-run family has `a=E` and `K=3^E` before any paired meeting, through the
already known half-neighbor/core mechanism. The source's large pd depth
does not control those omissions. Conversely a long common odd block
can spend arbitrarily many binary factors of a nonzero carry without
canceling it. The local hypotheses cannot be discarded separately.

The conditional terminal links (9)-(13) are proved at author standing.
Its unconditional supplier remains open, as does unrestricted
original-source availability. In particular (15)-(16) are not evidence that
some lower candidate avoids that cost. A subsequent attempt must use
the actual source arithmetic to construct such a candidate and pay
the local product from preceding pd depth, or obtain a terminal along
a path that does not meet this comparison.
Another finite census or the source's own zero-cost copy would not do so.

The [evidence](evidence/_index.md) checks the integer transition against
actual paired orbits, both directions of the terminal distinction,
finite instances of the local match-block bound, and the retained
controls. The full-H1 implications are the written proofs above;
no finite run or independent verification is asserted to establish them.
