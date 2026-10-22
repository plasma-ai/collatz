---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers
desc: |
  An exact carry replacement preserves the whole future word.
  A companion construction gives smaller seeds on explicit ternary
  classes. Bounded inverse odd depth and the entire single-block
  inverse family fail uniform availability; the H1 link stays open.
tags: []
sources: []
created: 2026-10-20T15:26:00Z
updated: 2026-10-20T15:26:00Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers

## Target and use of the infinite hypothesis

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]].
Under H1 and EZ, its consolidation direction gives a natural
seed. The proposed contradiction chooses the least positive seed
whose entire word has H1, and constructs a smaller positive seed
which eventually merges with it.

H1 is unchanged by a finite prefix replacement, including a
replacement of different length. Beyond the join, depths and all
comparisons with later times agree after the time shift. Thus the
pd positions there correspond exactly, and so does the assertion
that their depths eventually exceed each fixed bound. The pd-free
convention is also preserved. This is an implication about the
full infinite tail, not a finite test of H1.

Availability of a smaller merger on every hypothetical least H1
seed remains open. The construction below proves particular
mergers and rejects two proposed uniform availability mechanisms.
It does not prove the G1-K conjunct, the other conjuncts, or L714.

## Literal carry replacement

For a Boolean word `v` of length `L` and one-count `O`, define

```text
C(v)=sum_(j=0)^(O-1) 2^(i_j) 3^(O-1-j),
```

where `i_j` are the positions of its ones. This is the positive
`+1` carrier. If `v` is the actual prefix of `n`, its endpoint
`y=T^L(n)` satisfies `3^O n+C(v)=2^L y`.

Let `u` have length `L+h` and one-count `O+a`, with integers
`h,a>=0`, and suppose

```text
C(u)-2^h C(v)=3^O t.
```

Then

```text
n'=(2^h n-t)/3^a                                    (1)
```

has endpoint `y` along `u`, provided it is integral. The necessary
and sufficient inequalities for `0<n'<n` are

```text
(2^h-3^a)n < t < 2^h n.                              (2)
```

The integrality condition is `2^h n=t mod 3^a`.
Here `a=0` is permitted. Reduction of the endpoint identity modulo
two forces the first prescribed parity; stripping that branch
gives the same identity for the suffix. Induction proves every
guard. A nonpositive integer cannot reach the positive endpoint
under the shortcut `+1` map, so an integral inverse is positive.
The detailed argument is retained in
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|L827's branch lemma]].

Consequently (1) is an actual tail-preserving arithmetic operation,
not a formal endpoint with unchecked parity.

## The first same-length construction fails

There is a useful elementary rewrite

```text
v=1^d 00,   u=0 1^(d-1) 01,
C(u)-C(v)=3^d.
```

It replaces `n` by `n-1` at the same endpoint. A least positive
H1 seed must be odd, since an even seed immediately halves to
a smaller one. Its first maximal odd run must be followed by
exactly one even step, since two even steps allow this rewrite.
Its first depth is at least two: depth one at a seed greater
than one already gives `T^2(n)=(3n+1)/4<n`.
It is also not `2 mod 3`: the integer `(2n-1)/3` would then
be a smaller positive odd predecessor of `n`.

These restrictions do not make same-length extra-one replacement
available. For all `d,b>=1`, take
`v=1^d 0 1^b 0`, with `O=d+b` and `L=O+2`.
There is no word `u` of length `L` with more than `O` ones and
`C(u)=C(v) mod 3^O`.

To see this, use the zero-deposit identity

```text
B(w)=C(w)-3^(|w|_1)+2^(|w|)
    =sum_(j: w_j=0) 2^j 3^(number of ones after j).
```

For `v` this is `2^d 3^b+2^(O+1)`, a ternary unit. Such a
word `u` has at most one zero. With no zero its deposit is zero.
With one zero at position `j`, its deposit is
`2^j 3^(L-j-1)`; to be a unit the zero must be last.
The difference from `B(v)` is then `-2^d 3^b`, whose ternary
valuation is `b<O`. Neither case can be congruent. Since the
powers `3^(|w|_1)` vanish modulo `3^O`, the carry congruence
fails as claimed.

The retained finite diagnostic also checks
`d=4,...,8`, `b=floor((5d+2)/3)`, `g=1,...,4` for
`v=1^d 0 1^b 0^g`. None of these twenty prefixes has either a
larger carry with the same one-count in its congruence fibre, or
any congruent carry with an increased one-count. This is a
bounded diagnostic, not a statement about every later prefix.

A stronger guess that every word without `00` has the latter
rigidity is false. Let `v=(10)^35`, and let `u` be the actual
70-step word taking `27` to `1`; `u` has 41 ones. Then

```text
C(u)-C(v)=3^35(1-3^6*27).
```

The resulting replacement grows from `1` to `27`, but lowers
`n=1+3^6*2^70` to `n'=27+2^70`. Both full prefixes are actual.
The retained word and arithmetic identities refute the proposed
generalization; a short-word census would have missed it.

## A merger with different prefix lengths

Let `n` be positive and odd, `d=v_2(n+1)`, and suppose its first
even gap is exactly one. Thus `y=T^(d+1)(n)` is odd.
Put `E=2n+1`. The initial odd run of `E` has length `d+1`,
and its next state is `6y+2`. Two even steps reach
`(3y+1)/2=T(y)`. Therefore

```text
T^(d+3)(2n+1)=T^(d+2)(n).                            (3)
```

The guard that `y` is odd is necessary for these specified join
times. For example `n=141` has first even gap two and does not
satisfy (3) at these times.

Now invert one odd block followed by `k` even steps from `E`:

```text
m_(q,k)=2^q [2^k(2n+1)+1]/3^q-1.                    (4)
```

Whenever

```text
3^q divides 2^k(2n+1)+1,
3^q > 2^(q+k+1),                                    (5)
```

this is a positive integer smaller than `n`, has actual prefix
`1^q 0^k`, and reaches `E`. Equations (3)–(5) then give the
required smaller merger for this seed.
[[theory/g1_tower/L828_single_run_companion_cover_bound/_proof|L828 proves both directions of this contraction criterion]].
In particular:

```text
n=-1 mod 9:   (q,k)=(2,0),  m=(8n-1)/9;
n=60 mod 81:  (q,k)=(4,1),  m=(64n-33)/81.
```

The first-gap hypothesis is still required for composition with
(3). These residue classes alone do not assert a merger with `n`.

For a two-peak prefix `v=1^d 0 1^b 0^g`, the second construction
has the full replacement

```text
u=1^4 0 1^(d+1) 00 1^(b-1) 0^g,
|u|=|v|+6,   |u|_1=|v|_1+4,
C(u)-2^6 C(v)=3^(d+b)*33.
```

The version with any `q>=4` and `3^q|4n+3` replaces `4` by
`q`, changes the length by `q+2`, and replaces `33` by
`3^q-3*2^q`.

For the actual seed `492783`, the parameters are `d=4,b=7,g=1`.
Its smaller companion is `389359`, and the displayed prefixes
reach the same value `10656157` after 13 and 19 steps respectively.
Their subsequent tail reaches `1`; neither full word has H1.
The evidence retains the entire terminating word of the first seed,
so its pd property and selected return at time five are checked
against the whole future, including the eventual `10` cycle.

## Why availability is still missing

Two exact exclusions decide how this construction can be extended.

First,
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827's positive-anchor bound]]
applies to every inverse word of `2n+1` using at most `v_3(n)`
odd steps. Its integral value is at least `2n+1`, regardless of
the number of even steps. More generally it applies to positive
affine partners `alpha*n+beta`, `alpha>=beta>=1`. Thus a fixed
bound on inverse odd depth cannot cover all natural seeds. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/backtrace_height|back-tracing source comparison]]
shows why a theorem giving residue access with bounded odd depth
does not give the needed height reduction.

Second,
[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|L828 tests the entire single-block family (4)]],
with no bound on `q` or `k`. In every fixed binary residue class,
the seeds admitting a smaller member have relative upper density
at most `1/6`. Thus arbitrarily long single-block inverses still
cannot give a smaller merger uniformly from any one finite parity
prefix. This is an arithmetic failure of the proposed construction,
not an H1 obstruction inferred from density.

The control `n=25839` has the same first two depths `4,7`,
the same prefix `1^4 0 1^7 0`, is pd with its selected return
at time five, and admits no smaller inverse in (4), for any
`q,k`. It also has `v_3(n)=4`. Its full retained word terminates;
it is not a counterexample to H1-dependent availability.

There is a separate endpoint obstruction. If `n=1 mod 3`,
then `2n+1` is divisible by three. An odd step never has an
image divisible by three, and inverse even steps preserve that
divisibility. Hence its only positive predecessors are
`2^j(2n+1)`. No inverse word of this companion, of any length
or number of odd blocks, lowers `n` in this class. The
remaining least-seed restrictions do not exclude this class.

A different companion has a usable domain:

```text
T^3(4n+1)=T(n)   for every positive odd n.              (6)
```

Its three actual steps are `100`, since
`T(4n+1)=2(3n+1)`. A least positive H1 seed is not `2 mod 3`,
as noted above, so `4n+1` is a ternary unit on every remaining
candidate. This elementary, known type of merger repairs the
endpoint domain. It supplies no smaller predecessor of that
endpoint. L827 still rules out bounded inverse odd depth on
the sufficiently three-divisible candidates.

## Failure analysis and next discrimination

Equal-length local replacements fail even on the short two-peak
family. Allowing different lengths supplies genuine smaller
mergers, but their applicability is a ternary congruence, not a
consequence of seeing two large depths. The single-block
construction leaves most seeds in every finite binary cylinder
uncovered, and bounded odd depth has a separate positive-anchor
obstruction. More enumeration within either proposed uniform
class cannot fix these failures.

The next viable obligation is an H1-dependent availability proof.
Using `2n+1` throughout cannot cover the remaining `1 mod 3`
class, even after interleaving arbitrarily many odd blocks.
One must first exclude that class by an H1 argument or use
a different endpoint, such as the guarded companion (6).
The endpoint then needs a smaller inverse with actual integral
branches; in either positive-affine companion method its odd
depth must exceed `v_3(n)`. No implication from the full ordered
H1 tail to that construction is currently proved or supported by
a credible complete construction. Merely allowing a new endpoint
or unbounded depth is not that implication.

The minimum-seed argument and the explicit merger operation are
held at author-recorded standing. The positive G1 exclusion link
has not moved. The finite-cylinder covering proposal is rejected;
the H1-dependent merger route remains open alongside the
ordered-normalization rank route. Neither result by itself warrants
a separate standing keyhole program.

## Evidence and standing

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/evidence/_index|merger evidence]]
retains the named words, replays the twenty-prefix diagnostic,
checks a parameter grid of actual unequal-length replacements,
and tests the supplied guards. L827 and L828 have their own
evidence entry points and universal written proofs.

These are author-recorded arguments and checks by Plasma AI.
No independent verification or source theorem about H1 is claimed.
The permanent `{0,1}` distinction, both signs of the keyhole
`Delta`, the NatKR/EZ predicate, and the directions of the
consolidation and per-rung bridges remain exactly those of the
linked sketch.
