---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/carry_controls
desc: |
  A nonterminal relative-carry loop has natural realizations at arbitrarily
  deep pd roots and a symbolic full-H1 continuation with no natural
  decoder supplied. Exact natural families separate omission and valuation costs;
  an actual odd shift does not license removing a binary plus-one factor.
tags: []
sources: []
created: 2026-10-21T15:45:28Z
updated: 2026-10-21T15:45:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/carry_controls

These author-recorded arguments by Plasma AI test suppliers for the
[relative-carry terminal criterion](relative_carry.md). Write
`q=x+1`, `r=y+1`, `A=3^max(a,0)`, `D=3^max(-a,0)` and
`K=Ar-Dq` for an actual paired comparison. A meeting is `q=r`,
not merely `K=0`. The fixed original candidate is always retained.
No natural H1 example is asserted here.

## An exact nonterminal loop

Starting at `(a,K)=(1,0)`, the following source and candidate words
return to that state:

```text
R = 010000000111,          S = 000111010000.
```

Here is the full transition table; each row lists the state before
the next displayed bits, and the last row is the returned state.

| Position | Source bit | Candidate bit | a | K |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 2 | 0 | 0 | 2 | 6 |
| 3 | 0 | 1 | 2 | 7 |
| 4 | 0 | 1 | 1 | 3 |
| 5 | 0 | 1 | 0 | 1 |
| 6 | 0 | 0 | -1 | 0 |
| 7 | 0 | 1 | -1 | -1 |
| 8 | 0 | 0 | -2 | -6 |
| 9 | 1 | 0 | -2 | -7 |
| 10 | 1 | 0 | -1 | -3 |
| 11 | 1 | 0 | 0 | -1 |
| 12 | | | 1 | 0 |

Thus `|a|<=2`, `|K|<=7`, and every nonzero carry has binary
valuation at most one. At `a=0` the carry is nonzero. At every
other displayed state a putative meeting would require
`q=r=K/(A-D)<2`. Hence no positive natural pair realizing this
table meets at equal paired times during it. This includes the two
zero-carry states.

Both words have length twelve and four ones. Their plus-one maps are

```text
R(q)=(81q+13797)/4096,
S(r)=(81r+4599)/4096,                 R(3r)=3S(r).       (1)
```

The original-coordinate carries are respectively `9782` and `584`.
An integer `r` realizes `S` precisely when

```text
r=3129 mod 4096.                                       (2)
```

For a positive such input with `q=3r`, both endpoint formulas are
integral and positive, so the branch induction makes both words
actual. The actual quotient changes according to (1); it has not
been replaced by its residue. Any number of common odd steps may be
inserted at `(1,0)` when the actual input depth permits them.

This loop excludes a strictly decreasing rank depending only on
`(a,K)` at every such nonterminal return. It does not exclude a
resource that also measures the changing actual quotient, or a rank
invoked only at specially selected natural H1 pd positions.

## Arbitrarily deep natural pd realizations

For each integer `d>=210`, choose the unique odd integer
`1<=u<=12287` satisfying

```text
3^(d-1)u=3129 mod 4096,             2^d u=1 mod 3.       (3)
```

The first condition gives an odd representative from `1,...,4095`;
exactly one of its three lifts by `4096` satisfies the second.
Set

```text
n=2^d u-1,                 m=n-1.
```

Then `n` is a positive multiple of three and its initial depth is
exactly `d`. The two actual words are

```text
source:     1^d R,
candidate:  0 1^(d-1) S.                               (4)
```

After the initial `d` steps their plus-one coordinates are
`3^d u` and `3^(d-1)u`, so (2)-(3) give the complete loop.
At equal paired times they do not meet in (4): after the first step
the plus-one ratio is three, and the table excludes every later
meeting. At its end the source value is still `3y+2` relative to
the candidate value `y`.

These roots are pd against their **whole future**, not just against
the displayed prefix. Put `rho=27/32`. During the initial odd run,
the source score is `3d-5k`. At every `k>=d`, the attained-score
estimate gives

```text
2^[3d(T^k(n))-2k-3d] <= u^3 rho^k < 1,
```

because the exact integer inequality

```text
12287^3 * 27^210 < 32^210                              (5)
```

holds. Thus no later score reaches `3d`. The source never falls
below its original `n` in (4). The first run increases; throughout
the following twelve steps its plus-one coordinate is at least
`3^d u/2^12>2^d u`.

In fact the two displayed prefixes have **no meeting at different
times either**. During their initial odd parts, equality of the
plus-one coordinates would give
`3^(i-j+1)=2^(i-j)`, which is impossible. The candidate's original
even value is smaller than every state in the initial source run.
For a nonempty loop prefix its plus-one carry `E` satisfies
`0<E<3^4 2^12<3^12`. Since `u` is a ternary unit, the corresponding
plus-one value has ternary valuation `v_3(E)<=11`. Equality with
an initial odd-part state would therefore restrict that initial
state to its first twelve positions, whose plus-one coordinates are
at most `3^12 2^d u`. Every loop plus-one coordinate is at least
`3^(d-1)u/2^12`, strictly above that bound for `d>=210`. This
height comparison also excludes the candidate's original value.

It remains to compare two loop positions. Put `r=3^(d-1)u`.
Their plus-one affine forms are
`(3^(p+1)r+E_R)/2^i` and `(3^q r+E_S)/2^j`, where
`0<=i,j<=12` and `0<=p,q<=4`. If their slopes differ, equality
would force `r<2^25 3^4`, by clearing denominators and bounding
the absolute value of the nonzero integer denominator below by one.
But `r>=3^209`
exceeds that bound. Equal slopes force `i=j` and `q=p+1`;
these are the two `a=0` rows of the table, with nonzero carry.
Their offsets differ. This covers all original times in the two
prefixes, without claiming anything about a later join.

For example `d=210` has `u=1363` and

```text
n=2242822711628803835457222995825668738291468984858569353744154099711.
```

The exact formula, not the size of this example, proves the
all-depth conclusion. The construction has an early smaller integer
candidate and preserves the original lower bound on the displayed
source. No full natural H1 premise is established for this family,
so it is not a counterexample to availability.
In particular, arbitrary initial pd depth does not turn zero carry
into a terminal or make this finite-state loop impossible.

## A full-H1 symbolic continuation, with its precise limit

There is also a complete symbolic test of the word-only inference.
Choose `d_j=j+30` for `j>=0` and form the infinite paired words

```text
source:     1 product_(j>=0) [1^(d_j) R],
candidate:  0 product_(j>=0) [1^(d_j) S].                (6)
```

After the first pair of bits the carry state is `(1,0)`. The table
and the inserted common odd blocks keep the entire comparison in
its finite set of states. Nevertheless these words have no common
tail, even after different finite shifts: the source has infinitely
many seven-zero blocks, whereas the candidate never has more than
four consecutive zeros.

Both words satisfy the full **positional** H1 predicate. Here depth
means the number of consecutive ones from a position; this does not
assert a natural decoder. Except for the initial finite piece, the
source has long runs of lengths `D,D+1,...`, separated by the fixed
bridge `0 1 0^7`, of length nine. At offset `k` in a long run of
length `D`, the next long-run start contributes score
`D-15+2k`. More distant long-run starts contribute less: at the
start of the current run the contribution of the `q`th later start is

```text
3D-q^2-(2D+14)q,              q>=1.
```

Short runs on the bridges do not exceed either the current score or
the next long-run score. The exact pd condition within the long run
is therefore `5k<=2D+15`. A bridge position is not pd once `D` is
large, because the next long run is at distance at most nine.
Consequently every late source pd depth is at least
`D-floor((2D+15)/5)`, which tends to infinity.

The candidate has long-run lengths `D,D+1,...` separated by the
length-twelve bridge `0^3 1^3 0 1 0^4`. Its corresponding next
score is `D-21+2k`, and its pd condition is `5k<=2D+21`.
Bridge depths are at most three and their distance to the next
long run is at most twelve, so they are eventually non-pd. The
same lower-bound argument proves full positional H1 for the
candidate. Start times grow quadratically while depths grow linearly,
so all scores used here are attained finite maxima.

Every finite pair of prefixes in (6) has actual positive natural
realizations with original candidate `m=n-1`. Choose a sufficiently
large natural source in its binary parity cylinder; the exact
transition forces the candidate prefix, since the starting difference
is one. Compatible cylinders also define a pair of 2-adic decoders
differing by one. No assertion makes either limiting decoder a
positive natural integer. This test refutes a terminal inference
from positional H1 and a finite carry-state path alone. It is
compatible with the H1-transfer theorem: both symbolic words have
H1. It does not refute that theorem, its least-natural corollary,
or unrestricted natural availability.

## A source odd run can incur arbitrarily many omissions

For the early candidate `m=n-1`, suppose the source has two odd
runs, of lengths `D` and `E>=2`, separated by exactly one zero.
Write

```text
n=2^D u-1,            3^D u+1=2^(E+1)v,
u,v positive odd.
```

The two actual words and endpoints are

```text
source:     1^D 0 1^E                 -> 3^E v-1,
candidate:  0 1^(D-1) 00 1 0^(E-2)   -> v.            (7)
```

The extra candidate word after the first run follows directly from
the displayed identity. After its two zeros the candidate is
`(2^(E-1)v-1)/3`, which is odd; its next odd image is
`2^(E-2)v`, followed by exactly the stated `E-2` halvings.
Integrality uses the same identity, not a new residue choice.
This is the half-neighbor/core mechanism of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|distributed-correction argument]].

During the second source run the candidate makes `E-1` omissions.
At its end `(a,K)=(E,3^E)`. Before it, the relevant carry states
are `(1,0)`, `(1,1)`, `(2,6)`, `(2,9)`, then `(a,3^a)`.
None gives a positive natural meeting: at the last states equality
would require `q=r=3^a/(3^a-1)<2`, and the other states were
already excluded by the table. Thus the omission cost is incurred
before any equal-time meeting in this comparison, even though the
nonzero carry valuations here are at most one.

This has an all-parameter realization with a whole-future pd root.
Given `E>=2`, set `D=20(E+4)` and choose the unique odd
`1<=u<3*2^(E+2)` satisfying

```text
3^D u=2^(E+1)-1 mod 2^(E+2),
2^D u=1 mod 3.                                         (8)
```

Again the three lifts of the binary residue select the second
condition. The first makes `v` odd and fixes the next depth exactly
`E`; the second makes `n` a multiple of three. Since
`u<2^(E+4)` and `rho^5<1/2`,

```text
u^3 rho^D < 2^[3(E+4)-4(E+4)] < 1.
```

The same whole-future estimate as in (5) makes `n` pd. The displayed
source stays above `n`: the first run grows, its one following
halving leaves plus-one coordinate greater than `3^D u/2>2^D u`,
and the second run grows. Hence arbitrary initial natural pd depth
and this original-source lower bound do not give a uniform omission
bound for `m=n-1`. The second odd run need not itself be pd; this
control does **not** refute a bound imposed only on source pd runs.
Nor does varying the original seed refute a bound allowed to depend
on that seed and on its full H1 tail.

A second specialization puts the unbounded cost **on an actual pd
run**. Let `E=18r+5` for `r>=0`, take `D=2,v=1`, and set

```text
u=(2^(E+1)-1)/9,         n=(2^(E+3)-13)/9,       m=n-1.  (9)
```

The congruence `2^(E+1)=1 mod 9` makes `u` integral and odd;
`2^(E+3)=13 mod 27` makes `n` a multiple of three. The source
reaches `2^E-1` after its initial word `110`. This endpoint is pd
against its whole future: its initial odd-run score decreases by
five per step, and after that run the attained-score bound is
strictly below `3E`, since its odd part is one. During its `E`
ones the candidate makes `E-1` omissions and finishes at one, while
the source finishes at `3^E-1`. The same carry states exclude a
meeting throughout this prefix. The source remains at least its
original `n`, including its single halving, because `9/2>4`.
The first example is `n=27,m=26,E=5`. Here all candidate states
in the displayed word are at most its original `m`, whereas every
source state is at least `n`. Thus these two displayed prefixes
also have no meeting at different times. The candidate reaches one;
its later two-cycle does not add a point to the displayed source.

Thus no omission bound uniform across these natural seeds follows
even from a genuinely deep pd run, an early choice `m=n-1`, and
the displayed original-seed height condition. This is still not an
H1 countermodel or a refutation of bounds depending on a fixed
original seed. Later success remains possible.

## Valuation is a separate resource

For even `d>=2`, take

```text
n=2^d-1,              m=2^(d-1)-1.
```

Both are positive, `m<n`, and `n` is a multiple of three and is
pd against its whole future. In the first `d-1` paired steps both
parities are one, while

```text
a_t=0,        K_t=-3^t 2^(d-1-t),       0<=t<=d-1.      (10)
```

There is no cancellation or paired meeting in this arbitrarily long
omission-free block. It spends the initial nonzero carry valuation
one unit at a time. Thus an omission bound alone cannot give a
uniform local cancellation lag. This does not assert that a fixed
original candidate has unbounded valuations on all its later pd runs.

## A reference shift cannot erase the remaining binary factor

A proposed repair of the zero-carry loop is to advance a reference
until the relative ternary slope disappears. At `(a,K)=(1,0)`,
one actual candidate odd step changes `q=3r` to `q=2r'`.
Replacing `q` by `q/2` would identify the coordinates. But the
source value is odd, and its actual odd step is `q -> 3q/2`,
not `q -> q/2`. The latter is a different integer state, not
an actual source endpoint.

The small control `n=23,m=22` makes the lost endpoint literal.
After one step the pair is `35,11`, with plus-one coordinates
`36,12`. The next candidate state is `17`, with plus-one coordinate
`18`. Artificially halving the source plus-one coordinate gives
`17`, whereas `T(35)=53`. The entire source future is

```text
23,35,53,80,40,20,10,5,8,4,2,1,2,1,...,
```

and never contains 17. There is an actual later join at 20, reached
in five steps by both original seeds; its words are `11100` and
`01101`. The control rejects only the proposed immediate endpoint
transfer. Changed counts, changed times and later actual point joins
remain available.

## Consequence for the proof sketch

The finite-state cancellation attempt must distinguish carry cancellation
from a meeting and retain the changing quotient. A formal binary
normalization cannot repair that omission. Allowing unbounded carry
states and controlling only local omission and valuation costs gives
the valid conditional terminal criterion, but its full-H1 supplier
remains open. The natural families explain why initial depth and
simple register bounds do not establish it; the symbolic loop states
exactly the natural-decoding hypothesis it lacks.

The [exact evidence](evidence/_index.md) checks the loop, parameter
instances, actual words, carry equations and local score controls.
All universal conclusions here rest on the written identities and
bounds. Neither a finite realization nor a positional H1 construction
is used as a natural H1 counterexample.
