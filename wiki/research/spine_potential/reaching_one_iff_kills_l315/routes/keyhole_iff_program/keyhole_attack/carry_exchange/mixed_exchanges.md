---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges
desc: |
  Mixed exchanges give equal-time, equal-count smaller joins without
  consecutive source zeros, with arbitrarily long initial odd runs and
  no drop below the seed in the displayed prefix. A whole H1 word still
  blocks the fixed shift by three.
  Binary-cylinder access gives no height bound, and bounded extra odd
  depth cannot produce smaller joins at late H1 run endpoints.
tags: []
sources: []
created: 2026-10-21T05:03:30Z
updated: 2026-10-21T05:03:30Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges

These author-recorded arguments by Plasma AI address
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|availability of a smaller actual joining seed at a fixed least positive H1 seed]].
The target remains an integer `m<n` reaching an actual source endpoint.
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|integer-endpoint lemma then supplies positivity, all branch guards and the entire common future]].
The construction below refutes carry maximality for words without `00`.
It gives no whole-H1 availability theorem.

## Inverse offsets with an exact sign change

For an inverse odd block put

```text
B_a(x)=(2^a x-1)/3,       a>=1.
```

Its forward word is `1 0^(a-1)`. Pair two inverse paths at the same
number of odd blocks, with source state `x` and candidate state

```text
y=2^D x+c.
```

Taking source exponent `a` and candidate exponent `b` gives exactly

```text
D'=D+b-a,
c'=(2^(D')+2^b c-1)/3.                              (1)
```

A negative `D` is allowed; `c` can be dyadic. On actual integer paths,
a dyadic offset is necessary, but by itself does not prove the guards.
The complete endpoint equations below provide that proof. Restricting
every source exponent to `1` or `2` gives a source word without `00`.
There is no sign restriction on the one-position displacements.

The following inverse exponent pairs, in backward order, start at
`(D,c)=(0,0)` and end at `(-2,-3/4)`:

```text
(1,3),(2,3),(2,2),(2,1),(2,1),(2,4),(2,2),(2,2),
(2,1),(1,1),(1,1),(2,1),(1,1),(2,1),(1,1),(2,1),
(1,1),(2,1),(1,1),(2,1),(1,1),(1,2).
```

After the first sixteen pairs the state is `(-1,5/2)`. The last six
states are

```text
(-1,3/2), (-2,3/4), (-2,1/4),
(-3,-1/8), (-3,-3/8), (-2,-3/4).
```

Thus a positive offset can cross zero while the source has no consecutive
zeros. The identity at the final state is

```text
y=(x+1)/4-1.
```

Two additional inverse even steps turn this candidate into `x-3` and
equalize total lengths. This is an exact ordered exchange, not an
inference from real endpoint order.

## An infinite same-count family without consecutive zeros

Define the words

```text
A=11101101101101101110101010101010101,
B=101111111111111101010001110100100.
```

The source `A` has length `35` and `22` ones. The word `B` has length
`33` and the same count. Their carries are

```text
C_A=127025778097,
C_B=55292239231,
4C_B-C_A=94143178827=3^23.                            (2)
```

Consequently the affine maps satisfy

```text
F_B((x+1)/4-1)=F_A(x).                               (3)
```

Let `H(x)=(x+1)/4-1`. The odd branch `F_1` commutes with `H`, since
both multiply `x+1` by a constant. For every integer `L>=0`, put

```text
w_L=1^L A,
v_L=00 1^L B,
N_L=35+L,           O_L=22+L.
```

Equations (2)-(3) and the commutation give

```text
F_(v_L)(x-3)=F_(w_L)(x),
C_(v_L)-C_(w_L)=3^(O_L+1).                           (4)
```

Every positive natural seed `n` realizing `w_L` therefore has the
positive smaller seed `m=n-3` realizing `v_L`, and

```text
T^(N_L)(m)=T^(N_L)(n).
```

Indeed the source endpoint is positive, (4) gives an integer candidate
seed, and the branch lemma makes the candidate actual and positive.
Both words have the same length and count. Since `w_L` has no `00`,
the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|rightward-exchange obstruction implies that these exchanges use both displacement signs]].

Existence and all source classes are explicit. Set `R=21615957`. The
least nonnegative seed residue for `A` modulo `2^35` is
`172927655=8R-1`. For `w_L`, take any positive odd integer `z` with

```text
3^L z=R modulo 2^32,
n=2^(L+3)z-1.                                       (5)
```

This follows either from the source carry congruence or by applying
`L` odd steps to the source. The congruence makes its initial depth
exactly `L+3`. To require `3 | n`, add

```text
2^(L+3)z=1 modulo 3.                                (6)
```

The coprime moduli in (5)-(6) give infinitely many positive parameters.
No source ternary class is chosen freely once an actual `n` is fixed;
these equations construct a family, not a forcing theorem.

For `L>=2`, every nonempty source prefix has multiplier strictly greater
than one. To check the minimum, write

```text
A=1^3 (0 1^2)^4 0 1^3 (01)^8.
```

The initial portion has multipliers at least `3/2`. Each final `01`
block has multiplier `3/4`, so the minimum over the whole base word is
at its last zero, at time `34` with `21` ones:

```text
min_(1<=j<=35) 3^(O_j)/2^j = 3^21/2^34.
```

After two prefixed ones this is `3^23/2^36>1`; with more prefixed
ones it is still greater than one. Initial prefixes inside the new
one block also have multiplier greater than one. The positive carry
therefore makes every displayed source state strictly greater than
its starting seed, for every parameter in (5).

For the subfamily (6), all direct ancestors of `n` are its repeated
doubles: an odd step cannot land on a multiple of three, and doubling
preserves divisibility by three. Thus the smaller joining seed is not
a smaller direct ancestor of `n`.

A literal member is

```text
L=2, z=8592336365,
n=274954763679, m=274954763676,
N=37, O=24, common endpoint=565017009356,
C_w=665008410433, C_v=1512297019876.
```

It has initial depth five, no `00`, no displayed forward drop, and
`3 | n`. The seed `m` joins at a later source endpoint. These are finite
compatibility properties, not H1 for either seed.

The normalized source carry is

```text
C_(w_L)/3^(O_L)=1+(2/3)^L(C_A/3^22-1),               (7)
```

which tends to one. Thus neither a long initial odd run nor small
normalized source carry obstructs all mixed fixed-count exchanges.
The assertion that every no-`00` word maximizes carry in its equal-count
ternary class is false.

## Why this family does not give H1 forcing

The natural proposed next step is to force the shift by three at some
prefix of an H1 word. That word-only implication is false, even when
all candidate lengths are considered for a functional identity.

Use the infinite word

```text
W=1^3 0 1^4 0 1^5 0 ... .
```

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|complete pd inventory proves H1 for this word against its infinite tail]].
For a prefix `A'` containing a zero, its minus-one completion is

```text
z_(A')=-1-(2/3)^3 W_(A'),
1<=W_(A')<27/11,
```

where `W_(A')` has odd numerator and denominator. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays|deferred-reset argument proves these facts and extends the branch lemma to odd-denominator rationals]].
Starting from `H(z_(A'))`, its first actual branch is odd, giving

```text
-1-W_(A')/9 in (-2,-1).
```

The next forced branch is even and takes it above `-1`. Both branches
preserve that open half-line, so it can never reach `-1`. Hence no
finite word `B'` satisfies `F_(B') H=F_(A')` at such a prefix.
Before the first zero, the completion is `-1`; a word taking `-1` to
itself consists only of ones, and its slope cannot cancel the factor
`1/4` in `H` to give the required functional identity.

In particular, an equal-time, equal-count translation by three is
impossible at every prefix of this whole H1 word. If a formal word `V`
had `F_V(x-3)=F_(A')(x)` with the same length and count, then the
endpoint branch lemma at `z_(A')-3` would force its first two letters
to be `00`. Removing those letters gives precisely the excluded
identity `F_(B') H=F_(A')`. The first two source prefixes are all ones
and cannot have matching candidate counts after those initial zeros.
For equal lengths and counts, equality at one input is equality of
the affine maps, since their slopes coincide; point-specific equality
does not evade this fixed-count conclusion.

This is an abstract-word obstruction. No positive natural realization
of `W` is asserted, and it does not refute the natural-H1 availability
law. It does refute forcing this particular shift from H1 alone. The
family (5) selects a suffix and cannot replace the fixed source by a
freely chosen congruence representative.

Allowing different counts and times still changes the problem. For
example the actual words

```text
n=111, A'=1,
m=108=n-3, V=0011011111010110111011110100
```

join at `167`. The candidate has length `28`, count `18`, and carry
`2987308340`. Its relative affine map at the source endpoint is

```text
x |-> (129140163*x+847953355)/134217728,
```

which fixes `167` but not `-1`. The same map occurs in the half-neighbor
control in the affine-relay account. It is an operation check, not a
new H1 example. The next forcing argument must either select different
shifts using additional natural-seed information or retain this genuinely
point-specific, count-changing freedom.

## Binary-cylinder access does not control the original seed

A different construction tries to separate residue access from size.
Let `x>0` be a ternary unit and let `U` be a fixed word of length `M`
and positive count `P`. Its carry `C_U` is a ternary unit: modulo three,
only the last one's term survives. Since two generates the unit group
modulo `3^P`, choose `e>=0` with

```text
2^(M+e)x=C_U modulo 3^P.
```

Choosing a sufficiently large representative of that exponent class
gives the positive integer

```text
m=(2^(M+e)x-C_U)/3^P.                                (8)
```

It realizes `U 0^e` and reaches `x`. Choosing `U` as the actual
length-`M` prefix of a desired seed prescribes that seed's binary
cylinder. The elementary unit-group argument is also recorded in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's terminal-completion proof]].
Thus access is exact at the actual endpoint, rather than a count over
unrelated residues.

But every choice in (8) satisfies

```text
m >= (2^M x-C_U)/3^P.                                (9)
```

For a fixed finite catalogue of `U`, the right sides tend to infinity
as `x` does. Additional even padding only increases the seed. A natural
H1 orbit has `T^t(n)->infinity`: otherwise a bounded set is visited
infinitely often, a state repeats, and the resulting periodic tail has
bounded depths and unbounded pd times, contradicting H1. Therefore a
finite catalogue cannot produce a seed below the original fixed `n`
at arbitrarily late H1 endpoints by this construction. This is not a
claim that it cannot succeed earlier.

Allowing longer target prefixes removes the finite-catalogue estimate
but does not supply the missing height bound. Once `2^M>=n`, an integer
`0<m<n` in the binary cylinder of a particular `r<n` must equal `r`.
Cylinders of unbounded precision can contain arbitrarily large inverse
seeds while never supplying that integer. Binary density is not a
finite joining or size theorem. A repair needs an actual upper bound
on one candidate in the shrinking cylinder.

## A bound on the extra odd depth at late H1 endpoints

There is a precise further test for replacing the even padding by
additional odd inverse blocks. Let a source state `y>0` have depth `d`
and let `x=T^d(y)` be the endpoint of that odd run. Then

```text
x+1=(3/2)^d(y+1).
```

For any actual word from a positive seed `m` to `x`, with `P` ones
and arbitrary length, each odd step multiplies the state plus one by
`3/2`, and each even step decreases it. Hence

```text
x+1 <= (3/2)^P(m+1).
```

If `0<m<n<=y`, it follows that `P>d` and

```text
(3/2)^(P-d) n >= y+1.                                (10)
```

In particular, for a fixed integer `K>=0`, if

```text
y+1>(3/2)^K n,
```

no word with at most `d+K` ones can be a smaller joining seed at `x`,
regardless of its length or zero placements. Along the unbounded pd
sequence supplied by L825 on a natural H1 orbit, both the depths and
the source states tend to infinity. Thus a successful join at every
member of a cofinal subsequence of those run endpoints would need
an unbounded excess `P-d`.
This is a necessary bound for that endpoint family, not a proof that
any such collection exists or that a first join cannot occur earlier.
It uses actual source height and the whole-H1 hypothesis, not a budget
inferred from a finite pd profile.

Undoing all `d` exposed odd steps first does not solve the remaining
phase problem. Those steps return exactly to `y`; any subsequent
inverse word must still give an ancestor below the original `n`.
The known source prefix already reaches `y` from `n`, and replaying
it only recovers `n`. Choosing a larger excess to satisfy (10) supplies
a necessary count budget, not ternary guards or strict descent. A
changed construction must use distributed alternatives before or after
that return with a proved original-seed comparison and terminal law.

## Outcome and remaining link

The mixed same-count family and its least-seed compatibility tests are
held at author standing. They refute the no-`00` maximality assertion
and support keeping mixed exchanges available. The proposed whole-H1
forcing of their fixed shift fails on the complete H1 word above.
Increasing the initial run, adding more source prefixes, or replacing
exact equality by a sign crossing does not repair that failure.

Binary lifting supplies the exact residue access it promises, but its
finite-catalogue version loses the required height comparison. Unbounded
binary precision has no proved height saving. A bounded extra odd-count
repair fails at sufficiently late H1 run endpoints by (10); allowing an
unbounded excess leaves the actual phase and termination problem open.
These are distinct failed steps, not an impossibility theorem for
all ordered replacements.

No positive whole-H1 exclusion link is established. The remaining
construction must keep one fixed natural `n`, permit both counts and
times to vary when needed, and force a finite integer endpoint with
`m<n` using the whole H1 tail. The new identities do not discharge
that obligation. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/evidence/_index|exact evidence replays the offset path, family members, growth certificate and point-specific control]];
the all-parameter and infinite-tail conclusions rest on the arguments
above, not finite sampling. No independent review is asserted.
