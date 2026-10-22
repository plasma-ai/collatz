---
name: theory/g1_tower/L826_rational_reset_budget_obstruction/_proof
desc: |
  A constructive infinite rational model with positional H1 and
  infinitely many expensive ternary resets, including its exact
  pd inventory and the failed binary normalization.
tags: []
sources: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:12:00Z
---

# theory/g1_tower/L826_rational_reset_budget_obstruction/_proof

The
[[theory/g1_tower/L826_rational_reset_budget_obstruction/_index|claim fixes the rational domain and the missing natural-orbit hypothesis]].
All powers and valuations below are exact. For a nonzero rational,
`v_3` is numerator valuation minus denominator valuation.

## The block operation

For a positive core `m`, current depth `d`, gap `g` and next depth
`D`, define

```text
R_(d,g,D)(m) = (3^d m+2^g-1)/2^(D+g).                 (1)
```

Start at `x=2^d m-1`. Applying the odd formula `d` times gives
`3^d m-1`; applying the even formula `g` times gives
`x'=(3^d m-1)/2^g`. Hence `x'+1=2^D R_(d,g,D)(m)`.
This is an identity of prescribed affine branches. It does not check
their parity guards.

Dyadic rationality is preserved. If `v_3(m)>=0`, then
`v_3(R_(d,g,D)(m))>=0`. For `g=1`, the numerator `3^d m+1`
is a ternary unit, so the new valuation is exactly zero.

The elementary formula

```text
v_3(2^g-1) = 0                  if g is odd,
v_3(2^g-1) = 1+v_3(g)          if g is even              (2)
```

follows as follows. Odd `g` gives `2^g-1=1 (mod 3)`.
For even `g=2*3^r h` with `3` not dividing `h`, expand
`4^h=(1+3)^h` to obtain valuation one. Cubing a number
`1+3^a u`, where `a>=1` and `3` does not divide `u`, raises the
valuation of its difference from one from `a` to `a+1`.
Apply this `r` times. This also proves (2) without an external
valuation theorem.

Writing `e=v_3(m)`, `a=d+e`, and `b=v_3(2^g-1)`, the valuation
of the numerator of (1) is `min(a,b)` when `a!=b` and is at
least `a` when `a=b`. The denominator is a ternary unit.

## An infinite sequence of finite stages

Initialize `d=2`, `m=1`. At a stage of depth `d>=2`, set

```text
g=2*3^(d-1),       D=floor((4d+2g)/3),
B=2^(D+g)/3^d.                                         (3)
```

First apply the ordinary block `R_(d,1,d)` at least once,
continuing until the current core `m` is at least `B`.
Then apply the reset block `R_(d,g,D)`, replace `d` by `D`,
and begin the next stage.

Every stage is finite. The ordinary update is

```text
m -> q_d m + 2^(-d-1),     q_d=3^d/2^(d+1)>1
```

for `d>=2`, so its iterates eventually exceed the finite number
`B`. It preserves `m>=1`. The reset also preserves that bound:
`3^d m>=2^(D+g)` makes (1) strictly greater than one.
No upper bound on a stage's finite length is asserted.

Depths strictly increase between stages. Indeed
`3^(d-1)>=d` for `d>=2`, by induction, so `g>=2d` and
`D>=2d`. The stages therefore exist indefinitely, each contains
finitely many blocks, and the block depths tend to infinity.

Every reset is preceded by an ordinary block, so its incoming core
has valuation zero. Formula (2) gives `v_3(2^g-1)=d` at (3).
Both summands in the reset numerator have valuation `d`, and the
outgoing valuation is at least `d`. Thus there are infinitely many
resets of the stated size. Their gap costs sum to infinity.
The following ordinary block resets the valuation to zero again.

## Positive real states and their depth floors

At a block start `x+1=2^d m>=2^d`. After `k<=d` prescribed odd
steps,

```text
x_k+1=2^(d-k)3^k m>=2^(d-k).
```

The exit is positive, and every prescribed halving remains positive.
At a zero position the depth floor is only `x_k+1>=1`.
The next block starts with a core at least one by the preceding
construction. These statements cover every time in the infinite
sequence. They retain the exact real height recurrence, not just
its upper bound.

## The whole infinite word satisfies H1

Let `t_i` be the successive run starts, with
`t_(i+1)=t_i+d_i+g_i`, and let their absolute scores be
`A_i=3d_i-2t_i`.

For an ordinary block, `d_(i+1)=d_i=d`, `g_i=1`, and

```text
A_(i+1)-A_i=-2d-2<0.
```

For a reset, (3) gives

```text
A_(i+1)-A_i=3D-5d-2g<=-d<0.                            (4)
```

Thus run-start scores strictly decrease to minus infinity.
Within a one-run the score decreases by five per step. A zero in
the gap after run `i` is strictly dominated by the next run start:
the score difference at the first zero is

```text
3d_(i+1)-2g_i =
  3d_i-2                         for an ordinary block,
  a value in [4d_i-2,4d_i]       for a reset,             (5)
```

and later zeros have still smaller scores. Formula (4) and this
observation also bound all zeros and runs farther in the future.

Consider a position in run `i` with exactly `r` ones remaining.
Its only possible future score competitor is the next run start.
Consequently the exact infinite pd criterion is

```text
position is pd  iff  5r>=3d_(i+1)-2g_i.                (6)
```

No zero position is pd. Equations (5)-(6) show that every pd
position in run `i` has depth at least
`ceil((3d_i-2)/5)`. The block depths tend to infinity, so for
every `V` a tail of the word has all its pd depths greater than
`V`. This proves H1 with its unbounded quantifier.

At the first zero of a reset, (5) is positive; the next run start
is the unique future score maximum, since all later run-start
scores are strictly smaller. Its distance is `g` and its depth
is `D`, with `3D>2g`. Thus the model includes the exact
future-peak requirement used in the reset-budget attempt.

## Why this is not a natural orbit

The first ordinary block has `d=2`, `g=1`, `D=2`, so

```text
m_1=(9+1)/8=5/4,      x_0=3,      x_1=4.
```

The prescribed next run has depth two, whereas the actual next
state `4` is even and has `v_2(4+1)=0`.
The actual shortcut orbit begins `3,5,8,4`; its next branch
already disagrees with the prescribed word. In particular
`m_1` is not an odd integer.

This is the omitted condition, not a defect in the countermodel:
the claim concerns the weakened premises that do not impose it.
All real and ternary computations above use one rational sequence.
No assertion about a natural realizer of the infinite word follows.
