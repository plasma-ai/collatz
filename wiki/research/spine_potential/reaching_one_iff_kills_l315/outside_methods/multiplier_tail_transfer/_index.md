---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer
desc: |
  A guarded two-odd multiplier operation decreases every natural input
  of depth at least twelve. Its H1 transfer is open. Prescribed output
  shadows, degenerating affine couplings and a signed whole-tail
  counterexample reject the tested local suppliers.
tags: []
sources: []
created: 2026-10-21T10:49:15Z
updated: 2026-10-21T10:49:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence/_index|evidence/]]: Exact guarded surgery, prescribed shadows, affine-state costs and complete
signed and positive control tails. The checks do not decide natural H1.

***

## Target and proposed transfer

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|positive-natural H1 exclusion sketch]].
Use the shortcut map `T`, with its literal positive carrier, and write

```text
d_x(t) = v2(T^t(x)+1),
pd_x(t) iff for every h>=0, 3d_x(t+h)<=3d_x(t)+2h,
H1(x) iff for every V there is N such that
          t>=N and pd_x(t) imply d_x(t)>V.
```

Depth is finite on positive integers. For the signed control below,
`v2(0)=infinity`, with the same extended-depth convention as
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's all-one word]].
A finite lookahead is not a pd test, and a finite prefix cannot establish H1.

The proposed operation replaces an input by a selected integer multiple,
then follows an actual finite trajectory to a smaller integer. Its hoped-for
use is the following **open** transfer:

```text
Every positive natural H1 input x has an allowed output z<x with H1(z).  (HT)
```

If HT held for every positive input, least-seed minimality would exclude H1.
Conversely that exclusion makes HT vacuous. Thus merely naming HT is not
a reduction in the difficulty of the target. The purpose of the construction
is to provide a specific arithmetic map on which to attempt a proof of the
transfer. It is not a new whole-target proof sketch by itself.

A sufficient, weaker-than-coalescence comparison for a fixed pair is:
there is a function `B:N->N` such that every sufficiently late pd time `t`
of `z` has a source pd time `s(t)`, with

```text
s(t) -> infinity along those times,
d_x(s(t)) <= B(d_z(t)).                                      (PR)
```

Then H1(x) implies H1(z). Otherwise a cofinal sequence of output pd times
has depths at most some `V`, and its source witnesses have depths at most
`max_{0<=v<=V} B(v)`, contradicting H1(x). The time and depth bounds may
depend on the fixed pair. PR is unproved here. The failures below concern
specific stronger suppliers; they do not refute this eventual comparison
on positive natural H1 inputs.

## Source operation and exact boundary

The starting method is Applegate--Lagarias, *The 3x+1 Semigroup*,
[arXiv:math/0411140v2](https://arxiv.org/abs/math/0411140v2), Section 2.
The
[[../library/applegate_lagarias_2006_semigroup/_index|source card distinguishes its semigroup theorem from an ordered trajectory]].
Lemma 2.2, printed pages 8--9, assumes `x>0`, `x=-1 mod 2^k`,
`1<=j<=k` and `j=1 or 5 mod 6`. It gives the integer multiplier
`m=(2^j+1)/3` and the actual path

```text
T^j(mx) = x+(x+1)/2^j.
```

For exact depth `k`, the endpoint has depth `k-j`. This follows directly
by taking the first odd step and the next `j-1` even steps, retaining the
`+1`. The start is `mx`, not `x`.

Lemma 2.3 also assumes membership of the selected multiplier and a fixed
finite set of multipliers in the reciprocal semigroup. It composes the
operation with the finite descent recipes of Lemma 2.1. Neither lemma
asserts H1 preservation. The semigroup characterization does not supply it:
products of permissible ratios need not be compatible orbit segments.
The source's pole argument on printed pages 4--5 rules out a fixed finite
prefix procedure on the entire pole cylinder. The operation below retains
an unbounded multiplier and exits one step beyond the known initial run.

The selected statements and Lemma 2.2's proof were checked against the
identified primary version, including the printed pages 8--9. The finite
tables, their complete covering argument, and the semigroup theorem's full
proof are not premises. The following construction and coupling calculations
are derived directly; no new source theorem or literature-wide novelty is
claimed.

## A two-odd operation at every deep input

Let `x=2^d u-1`, where `u` is positive odd and `d>=12`. Select the unique
`a0` in `{1,...,6}` satisfying

```text
2^d+3+2^a0 = 0 mod 9.
```

The powers indexed by that set run through the units modulo nine, and
`-3-2^d` is a unit. If the displayed numerator is divisible by 27, set
`a=a0+6`; otherwise set `a=a0`. Put

```text
C=3+2^a,    M=2^d+C,    m=M/9,    z=(M u-1)/2.               (1)
```

The change from `a0` to `a0+6` adds `63*2^a0`, of exact 3-adic
valuation two. Therefore `m` is an odd positive integer not divisible
by three. The controller depends only on `d mod 18`, with `a<=12`
and `C<=4099`. At depths twelve and thirteen it selects respectively
`(a,C)=(11,2051)` and `(2,7)`; at every greater depth `a<d` follows
from `a<=12`.

The length-`d` word with ones exactly at positions `0,a` has positive
carry `C` and affine map `(9t+C)/2^d`. Since `mx=-m mod 2^d`,
`9mx+C=0 mod 2^d`. The finite parity-residue bijection forces every
branch guard, not just the endpoint's integrality. Substitution gives

```text
T^d(mx)=M u-1=x+C u,    T^(d+1)(mx)=z.                      (2)
```

The extra step is even. Since
`z/x <= 1/2+C/(2(2^d-1))`, the two exceptional depths and
`3C<2^d-1` for `d>=14` give

```text
0<z<4x/5                 (d>=12),
0<z<2x/3                 (d>=14).                          (3)
```

For instance `x=4095`, `m=683` and `z=3073`. These inequalities are
uniform in the odd core; their proof is not a finite extrapolation.
The multiplication remains an additional move. Equations (1)--(3)
alone give no trajectory from `x` to `z` and no H1 implication.

## The attempted affine coupling

Write `X_t=T^t(x)`, `Y_t=T^t(z)`. In centered coordinates an exact
arithmetic state is

```text
Y_t+1 = alpha_t (X_t+1)+beta_t,
alpha_0=M/2^(d+1),    beta_0=1/2.
```

If the current actual parity bits are `epsilon,eta`, the update is

```text
alpha_(t+1) = 3^(eta-epsilon) alpha_t,
beta_(t+1) = [3^eta beta_t+1-eta-alpha_(t+1)(1-epsilon)]/2.   (4)
```

This follows from the centered branch identity
`T(X)+1=(3^epsilon(X+1)+1-epsilon)/2`. In particular a parity
mismatch cannot be treated as multiplication of a small numerical
difference by `1/2` or `3/2`.

The tested supplier was to keep this affine state in one positive cone,
with a lower slope bound independent of the input and comparison length,
then compare depths and future scores. Matching
the odd-step counts was the proposed repair when synchronous slopes left
that cone. Both comparisons have an explicit degeneration.

Take `d=13 mod 18` and `u=1`. Then `C=7` and `z=2^(d-1)+3`.
Through time `d-1`, the output shadows the actual trajectory of `3`:

```text
Y_t = 2^(d-1-t) 3^Q_t + T^t(3),
3 -> 5 -> 8 -> 4 -> 2 -> 1 -> 2 -> 1 -> ... .
```

Here `Q_t` is that short reference trajectory's prefix one-count. The
identity and parity agreement follow inductively while the displayed
power of two is even. For `B=5+2r<=d-1`, `Q_B=r+2`; put `A=r+2`
and `alpha=M/2^(d+1)`. The source is still in its first odd run. The
two exact couplings are

```text
Y_B+1 = (alpha/3^(r+3)) (X_B+1)+b_r,
Y_B+1 = (alpha/2^(r+3)) (X_A+1)+b_r,
b_r = 2-7*3^(r+2)/2^(2r+6).                               (5)
```

The second line matches the one-counts exactly: both prefixes have
`A` ones. Along this family with `d` increasing, both slopes tend to zero
as `r` grows, even though
`65/64<=b_r<2`. The reduced denominator of `b_r` is exactly
`2^(2r+6)`: its numerator is odd. Thus matching odd counts replaces
the ternary loss by a binary loss, and bounded real offsets conceal
an unbounded arithmetic denominator. This does not exclude a bound
depending on the fixed pair or a different, unbounded arithmetic state.

This family can be placed at actual source pd states without assuming
anything about its uncomputed future. The positive-orbit bound used in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's selected-return proof]]
is

```text
2^(3d_x(h)-2h) <= (x+1)^3 (27/32)^h.                       (6)
```

The integer inequality `32^20>27^21` implies that at a source time `s`,
the choice `H=20(s+1)` bounds every score after `H` strictly below the
initial score. If `d>=21s+21`, the initial odd run covers the times
before that cutoff. Hence time `s` is pd. Choose `d=13 mod 18`
with `d>=21(B+1)` in (5). Every source time through `B`, including
`A`, is then pd. This proves the all-depth degeneration on positive
integer inputs; the family is not asserted to satisfy H1.

As a separate finite full-future control, at `d=103,u=1` the output
time `B=41` is pd of depth one, whereas the equal-one-count source
time `A=20` is pd of depth 83. The checker certifies these pd statements
from the complete terminating trajectories and the final two-cycle.
This is an exploratory witness against a small depth-error comparison,
not a counterexample to eventual PR or a natural H1 example.

## Arbitrary output shadows with certified source pd states

There is a stronger finite-information test of the bounded controller.
Fix any word `w` of length `L>=1` and any `d>=34(L+1)`. Use the
controller (1), and let `R` be the parity residue of `w` modulo `2^L`.
Choose the unique odd `u` in `[1,2^(L+1))` satisfying

```text
M u = 2R+1 mod 2^(L+1).                                   (7)
```

It exists because `M` is odd. The output `z` has exactly the prescribed
first `L` parity bits. Nevertheless **every source time `0<=s<=L`
is pd**, with depth `d-s`.

For the last assertion set `H=20(s+1)+13(L+1)`. In addition to the
inequality above, `32^13>8*27^13`. Thus

```text
(32/27)^H > 27^(s+1) 8^(L+1) > (3^s u)^3.
```

The source state has centered value `2^(d-s)3^s u`. Equation (6)
therefore controls every score at relative time at least `H`.
Also `d-s>=H+1`: the worst case is `s=L`, where the chosen bound
on `d` gives equality or better. At relative times below `H` the
source is still odd, so its score is `3(d-s)-5h`, strictly smaller
when `h>0`. These two ranges certify the entire future.

This is an actual positive-integer construction, retaining the exact
odd core and carrier. For every stated pair `(d,L)`, the surgery has
every possible length-`L` output prefix while the source has the
certified pd prefix. In particular the bounded carry phase does not determine
an output depth pattern. It does not prescribe the output's infinite
future or its pd status, and does not refute a comparison that uses
both natural realizability and the whole H1 tail.

## A whole-tail sign control for the same operation

The integer identities (1)--(2), including the branch guards, also make
sense for negative odd `u`. At

```text
d=12, u=-37, a=11, C=2051, m=683,
x=-151553, z=-113720,
```

the source reaches `-1` in 79 steps. Its eventual all-one word satisfies
H1 under the stated infinite-depth convention. The output reaches
`-61` in 98 steps and follows the cycle

```text
-61,-91,-136,-68,-34,-17,-25,-37,-55,-82,-41,-61.
```

The cycle's maximum depth is four, at `-17`. Each occurrence of that
state is pd against the entire future, so H1 fails at `V=4`.
The exact closed paths are retained in `evidence/assets/controls.json`
and checked step by step, together with the two-odd modified path.

This refutes preservation by the specific surgery on signed integer
parity words. The failing input is not positive. Neither this control
nor the finite positive shadows refutes HT on its intended domain.
A proof cannot discard the positive-natural hypothesis and then obtain
the desired transfer from H1 and literal branch integrality alone.

## What a coalescence repair must pay

There is also an exact lower bound on the horizon of a different
sufficient transfer, an actual meeting of `x` and `z`. Suppose actual
words of lengths `A,B`, one-counts `P,Q`, and positive carries `C_v,C_w`
give `T^A(x)=T^B(z)`. Elimination gives

```text
D u=R,
D=2^(d+B+1)3^P - 2^A3^Q(2^d+C),
R=2^(B+1)(3^P-C_v) - 2^A(3^Q-2C_w).                       (8)
```

Here `D!=0`: since `2^d+C=9m`, with `m>1` odd and prime to three,
its slope contains a prime other than two and three. Let `J=max(A,B)`.
The elementary carry bound `0<=C_v<=3^A-2^A` gives
`|R|<=4*6^J`, hence

```text
u<=4*6^J,    2^d<=(C+4)*6^J.                              (9)
```

For the second inequality, its strict reverse would imply `d>J`,
so `P=A`. Set `D0=2^(B+1)3^P-2^A3^Q`. If `D0=0`, prime
factorization would give `A=B+1` and `P=Q`, impossible since
`P=A` but `Q<=B`. Thus
`|D|>=2^d-C*6^J>4*6^J>=|R|`, contrary to (8) and `u>=1`.

These bounds exclude one fixed word-pair identity over a full input
cylinder and a uniformly bounded meeting horizon. They do not exclude
input-dependent finite meetings. For example the retained positive control
`d=12,u=35` has `x=143359,z=107572` and
`T^63(x)=T^23(z)=29`. It is not asserted to satisfy H1.

## Outcome and remaining obligation

The guarded strict descent (1)--(3) holds for every input of depth at
least twelve. The attempted positive affine coupling and its odd-count
repair do not supply PR: their slopes degenerate, their arithmetic
denominators grow, and the output prefix is freely prescribable even
beside a certified source pd prefix. The same literal surgery fails
H1 preservation on signed integer words. No link proving HT or
excluding a positive natural H1 seed has moved.

From first principles, increasing the shadow census or refining the
eighteen-state carry controller cannot resolve an infinite-tail transfer
which that state does not control. A retry needs a new invariant using
positive integer normalization across the entire future, or an actual
source-dependent coalescence with a proved availability law. Unbounded
time changes and more general arithmetic states are not ruled out.
The general coalescence gap remains at the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|original-source join interface]].

Even a proof of PR for every deep input would still need to treat
shallower least H1 seeds. Decreasing a late orbit state is not the same
as producing an H1 seed below the original least seed. The source's
finite shallow recipes have no H1-transfer warrant here.

This operation is therefore retained with its failed suppliers and exact
reopening conditions, rather than used as a replacement for the still-open
same-integer norm or original-source availability laws. Through the
consuming sketch the keyhole bridge still uses (S) for consolidation
and (T) for the reverse per-rung lock. Both signs of Delta, the `{0,1}`
collision, ladder `K` versus prefix one-count, and NatKR/EZ versus L568
Read remain distinct. L714 and every keyhole conjunct remain open.

All new arguments and computations here are author-recorded by Plasma AI.
No independent tier is asserted. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/multiplier_tail_transfer/evidence/_index|evidence page specifies the exact finite coverage and whole-future certificates]].
