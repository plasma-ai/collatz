---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_ancestors
desc: |
  Exact pd labels propagate through actual inverse branches. A natural H1
  source would have infinitely many odd depth-one pd ancestors away from
  its own orbit. Their height cost defeats depth flattening; among the
  stated complete depth-one resets, only the word 101 lowers the anchor.
tags: []
sources: []
created: 2026-10-21T10:39:12Z
updated: 2026-10-21T10:39:12Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/pd_ancestors

This author-recorded investigation by Plasma AI is the nonlocal retry of
the [inverse-boundary argument](boundary_balance.md). It uses later
whole-future pd information at an actual source endpoint and retains the
actual integer quotient. It constructs admissible inverse transitions and
tests whether normalizing their depth can supply an integral seed below
the [original least positive H1 seed](_index.md).

The construction does lower depth, but its first normalization raises
height. H1 does not clear low-depth pd vertices from the complete inverse
closure. A further reset policy with decreasing depth-one anchors reduces
to one precisely bounded word power. These are scoped supplier failures;
neither is a theorem against all source-dependent, variable-count joins.

## A whole-future label from one pd endpoint

For a positive integer `z` write

```text
d(z)=v_2(z+1),
h(z)=max_(j>=0) [3d(T^j(z))-2j].
```

The [attained-score bound](_index.md) makes this maximum finite and
attained. The empty iterate gives `h(z)>=3d(z)`, and

```text
z is pd iff h(z)=3d(z),
h(z)=max(3d(z),h(T(z))-2).                           (1)
```

Suppose an actual endpoint `x` is pd, so `h(x)=3d(x)` is known.
Equation (1) labels every vertex of its finite inverse closure exactly:
start at `x`, keep the actual integer inverse, and apply (1) when a
parent is adjoined. No finite lookahead is substituted for the future.
The whole tail beyond `x` is accounted for by the single pd premise.

An odd inverse of a pd state is pd, with its depth increased by one.
For an even inverse the label is `h(2z)=max(0,h(z)-2)`.
Thus inverse even steps can lower the future-score label, but they double
the state. A label decrease is not an original-seed decrease.

## Odd ternary-unit ancestors of depth one

Let `x>1` be odd, pd, and not divisible by three, with depth `D>=1`.
For an integer `g>=1` satisfying `2^(g+1)x=1 mod 3`, put

```text
y=(2^(g+1)x-1)/3,               B=1 0^g.             (2)
```

This is the actual positive odd predecessor with `T^(g+1)(y)=x`.
Its first step reaches `2^g x`, then there are exactly `g` even steps.
It has `d(y)=1`. Applying (1), or comparing all prefix scores, gives

```text
h(y)=max(3,3D-2(g+1)),
y is pd iff 2g>=3D-5.                               (3)
```

The condition is necessary because the displayed endpoint is in the
future, and sufficient because `x` is pd. It retains the entire future
comparison, not just the displayed branch depths.

To make the ancestor a ternary unit as well, choose the least `g` such that

```text
g>=b(D):=max(1,ceil((3D-5)/2)),       2^g x=2 mod 9.  (4)
```

The powers of two modulo nine are `1,2,4,8,7,5`, so exactly one
class modulo six works and

```text
b(D)<=g<=b(D)+5,              y=1 mod 3.              (5)
```

The literal subtraction of one in (2) proves the last congruence and
keeps the quotient exact. The whole joining path peaks at `2^g x`.
Every such ancestor satisfies

```text
y >= (4x-1)/3 > x.                                  (6)
```

Consequently, when `x` is on the source of a least positive H1 seed
`n`, this normalization always gives `y>x>=n`. Choosing a larger
representative of the exponent class increases `y`. It supplies a
low-depth pd seed with the same H1 future, not a smaller natural seed.
Any succession of these depth-one flattenings increases its current
positive anchor; allowing arbitrarily many of them does not repair (6).

## Why whole H1 does not clear the ancestral boundary

Assume a positive natural H1 source exists, and write `x_t=T^t(n)`.
It is injective and tends to infinity. After its first odd step all
states are ternary units. Select unbounded actual pd times `t`, with
`D_t=d(x_t)` tending to infinity, and apply (4) at those with `D_t>=2`.
Let `y_t` be (2) and `L_t=g_t+1` its joining length.

For `D>=2`, (5) gives `2L<=3D+8`. Meanwhile the attained-score bound
on this one fixed source gives

```text
3D_t-2t -> -infinity.
```

The source-aligned initial time of the other path therefore satisfies

```text
a_t=t-L_t,        2a_t>=2t-3D_t-8 -> infinity.        (7)
```

Nevertheless every `y_t` is pd at depth one and shares the entire H1
future. These are distinct seeds: removing all factors of two after
their first odd step gives `x_t`, so one `y` cannot produce two
different odd endpoints by this particular word.

For all sufficiently late selected times, `y_t` is not any state of
the original source. If `y_t=x_r`, injectivity and the actual join
would give `r+L_t=t`, hence `r=a_t`. Equations (3) and (7) would then
give arbitrarily late depth-one pd positions on the source, contrary
to H1. Thus these are actual off-source branches even though their
aligned initial times tend to infinity.

Each has a finite joining peak. The growing-height absorption theorem
in [source_height.md](source_height.md) puts every fixed `y_t` into all
sufficiently late source closures. It follows that the number of odd
ternary-unit pd vertices of depth one in those closures tends to
infinity. In particular, the minimum pd depth among odd ternary-unit
vertices is eventually one, while the source's own late pd depths tend
to infinity.

This is a conditional structural theorem on an actual natural H1
source, not an exhibited natural H1 example. It shows precisely why
the proposed transfer of H1 to a uniform depth cutoff over all
ancestors is unavailable. Even adding the aligned time does not turn
another seed's initial position into a position of the original
source. For a seed joining at source time `t` after `L` steps, H1
transfers only after its finite initial segment; a source threshold
`K` transfers at candidate times at least `L+max(0,K-t)`.

## A contraction-and-reset retry

The next policy permits contractions before resetting depth. Start at
an odd pd anchor `x>1` with `d(x)=1`. Take `r>=0` actual consecutive
odd inverses, so `3^r | x+1`, arriving at

```text
z=(2/3)^r(x+1)-1,                 d(z)=r+1.
```

Then take one inverse block `1 0^g`, with `g>=1` and its actual
ternary guard, arriving at a new depth-one anchor `y`:

```text
y=(2^(g+1)z-1)/3,
y+1 = [2^(g+r+1)/3^(r+1)](x+1) -(2^(g+1)-2)/3.      (8)
```

The full forward word from `y` to `x` is `1 0^g 1^r`.
Every intermediate odd inverse is pd. By (3), the new anchor is pd
exactly when

```text
2g>=3r-2.                                           (9)
```

Among all integral resets (8)-(9), **the new anchor is smaller than
the old one exactly when `r=g=1`**. This permits arbitrary counts
and exponents before the classification; no fixed catalogue is assumed.

For `r=0`, (6) proves increase. For `r>=1`, integrality of the odd
inverse chain and `d(x)=1` imply `x+1>=2*3^r`.
When `r=1,g=1`, (8) is

```text
y=(8x-7)/9 < x.                                    (10)
```

For `r=1,g>=2`, its slope exceeds one, and substitution of the lower
bound on `x+1` gives `3(y-x)>=3*2^(g+1)-16>0`.
For `r>=2`, (9) implies `g>=r`, and the slope again exceeds one.
The same substitution gives

```text
3(y-x)>=2^(g+1)(2^(r+1)-1)-2*3^(r+1)+2
       >=4^(r+1)-2^(r+1)-2*3^(r+1)+2>0.              (11)
```

The last expression is four at `r=2`; its difference from four
times the preceding expression is
`2*3^(r+1)+2^(r+2)-6>0`. Induction proves positivity for all `r>=2`.
The trivial cycle anchor `x=1` was excluded explicitly.

Thus strictly decreasing completed depth-one resets all use `101`.
At a fixed positive anchor their successive values are

```text
x_k=(8/9)^k(x+7)-7,
x_k integral iff 3^(2k) divides x+7.                 (12)
```

There are at most `floor(v_3(x+7)/2)` such rounds. A terminal-aware
policy may also test the intermediate all-odd chain below its original
bound. At each of the finitely many anchors in (12), that chain has
length at most `v_3(x_k+1)`. No continuing policy can claim an
unlimited decreasing reset resource from these operations.

This is a structural reduction to the already limited repeated-word
supplier, not a proposal to extend that supplier's repetition count.
Allowing a completed reset to grow, or allowing different ordered
inverse words, is outside the monotone policy and still lacks a
terminal law below the original `n`.

## An actual missed join and post-mortem

A terminal-aware policy which tests all initial odd inverses, then
continues only through smaller completed depth-one resets, misses

```text
T^3(75)=85,              word 110,              75<85.
```

The root 85 is pd of depth one: its first step reaches 128 and its
future then halves to the two-cycle. At 85 there is no odd inverse,
since `85=1 mod 3`, and every reset with `r=0` increases height.
Thus neither a terminal odd-chain test nor a strictly decreasing
completed reset is available. The successful inverse path instead
goes through `170`, then the larger pd depth-one anchor `113`, then
the pd depth-two seed `75`.

There is an unbounded family of the same control. For `h=8 mod 18`,
`h>=8`, put

```text
x=(2^h-1)/3,                m=(8x-5)/9.
```

The cycle of powers of two modulo 27 gives `x=4 mod 9`, while
`x=1 mod 4`. Thus `m` is positive, `m<x`, and `110` joins it to
`x`. The endpoint has depth one and its next state is `2^(h-1)`,
so its whole future certifies pd. These sources converge and are not
H1 examples. They refute the stated local preservation policy at its
actual endpoint, not all policies on an H1 source.

For the full-future label itself, a second control is
`T^31(63)=319`, which is pd of depth six. The choice `g=11` in
(4) gives the pd depth-one ancestor `435541`; the equally integral
`g=5` gives `6805`, whose label is six, so it is not pd. The latter
fails exactly the inequality (3). These examples are rechecked with
the entire terminating future, not a guessed horizon.

The post-mortem separates three facts. Exact backward pd labels are
available. Low-depth normalization is also available, including from
arbitrarily late hypothetical H1 returns, but it pays height rather
than reducing the original seed. Requiring completed reset anchors to
decrease removes the needed temporary ascent and leaves only (12).
The supported choice is to retain the actual source clock, arithmetic
quotients, and unresolved growing branches. A positive availability
proof still needs a genuinely nonlocal argument controlling one such
excursion back below the original `n`; neither the boundary balance nor
the pd normalization provides it. No positive whole-H1 exclusion link
is claimed to have moved. The [evidence](evidence/_index.md) records
the exact finite controls and its limited coverage.
