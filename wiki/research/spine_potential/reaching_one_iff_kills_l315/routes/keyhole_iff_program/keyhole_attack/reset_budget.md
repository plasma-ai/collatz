---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/reset_budget
desc: |
  Exact ternary-reset costs and their H1 future-peak interface.
  An infinite rational model defeats the proposed real-height and
  ternary-valuation budget. Binary normalization remains essential;
  stripping smooth factors also fails on actual terminal completions.
tags: []
sources: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:12:00Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/reset_budget

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]],
the missing certificate on a natural H1 tail. The attempted implication
was that ternary replenishment consumes real height and forces a future
pd peak so expensive that only finitely many replenishments can occur.
The exact cost and peak implications hold. The proposed budget from
their stated premises fails.

## The arithmetic operation and its hypotheses

For a positive natural shortcut orbit, use its actual maximal odd
runs and following even gaps. At run `i`, write
`x_i+1=2^d_i m_i`, with `d_i>=1` and `m_i` an odd positive integer.
Let `g_i>=1` be the number of following even steps. The next run
start satisfies

```text
2^(d_(i+1)+g_i)m_(i+1) = 3^d_i m_i + 2^g_i-1.           (R)
```

The odd run ends at `3^d_i m_i-1`, and division by `2^g_i`
gives the next start. Adding one proves (R). Its final summand is
the literal positive carrier.

Put `e_i=v_3(m_i)`, `a_i=d_i+e_i` and `b_i=v_3(2^g_i-1)`.
Then

```text
b_i=0                  if g_i is odd,
b_i=1+v_3(g_i)          if g_i is even;
e_(i+1)=min(a_i,b_i)    if a_i!=b_i,
e_(i+1)>=a_i           if a_i=b_i.                       (V)
```

The elementary proof by binomial expansion is included in
[[theory/g1_tower/L826_rational_reset_budget_obstruction/_proof|L826's valuation calculation]].
It applies to these integers and, separately, to its dyadic rational
model. No external lifting theorem is needed.

In particular,

```text
e_(i+1)>=d_i  =>  2*3^(d_i-1) divides g_i
              =>  g_i>=2*3^(d_i-1).                     (C)
```

If `b_i<d_i<=a_i`, the unequal-valuation case would give
`e_(i+1)=b_i<d_i`. Hence `b_i>=d_i`, and (V) proves (C).
The equality case allows arbitrarily higher outgoing valuation;
one cannot replace its lower bound by equality.

## What H1 actually supplies

On an eventual H1 tail no depth-zero position is pd. Let `u` be
the first even state after an odd run, and choose the first global
maximum of its future score. The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|positive-natural score bound in L825]]
makes that maximum attained without assuming convergence. Its
maximizing state is pd.

If that maximum has depth `D` and distance `s` from `u`, strict
domination of the zero score gives `3D>2s`. All positions before
the next odd run have depth zero, so `s>=g_i`. Therefore

```text
e_(i+1)>=d_i  =>  D>(2/3)g_i >= (4/3)3^(d_i-1).        (P)
```

The future maximum need not be the immediately next run. Nor does
H1 say that every odd run start is pd or that all run depths tend
to infinity. These stronger properties may be used only for a
constructed model that has them.

The exact real-height account is

```text
x_(i+1)+1
 = (3/2)^d_i (x_i+1)/2^g_i + 1-2^(-g_i).              (H)
```

The attempted budget would combine (C), (P) and (H), covering also
the alternative `e_(i+1)<d_i`. Equation (V) shows why that
alternative matters: every gap `g_i=1` makes `e_(i+1)=0`.
No accumulation of a ternary-valuation reserve is necessary there.

## Decisive test: even infinitely many costly resets survive

[[theory/g1_tower/L826_rational_reset_budget_obstruction/_index|L826 constructs an infinite positive rational model of (R), (V), (C), (P), (H) and positional H1]].
Its real and ternary data come from the same rational states.
It does not merely arrange a finite profile or assign unrelated
valuations and sizes.

At a stage of depth `d>=2`, grow the core by ordinary gaps of
length one, using the multiplier `3^d/2^(d+1)>1`. After finitely
many such blocks, the core pays a reset with

```text
g=2*3^(d-1),     D=floor((4d+2g)/3).
```

The new core is at least one and has ternary valuation at least
`d`. The new depth is at least `2d`, and the construction repeats.
The future pd peak after each reset is exactly the next run start.
The complete infinite pd inventory proves H1. Thus the attempted
finite budget fails even after the high-reset branch is required
infinitely often; it is not defeated only by making that branch
vacuous.

The model omits one required natural-orbit property. Its first
new core is `5/4`, with prescribed depth two at the even state
`4`. The condition

```text
m_i is an odd positive integer at every run start        (B)
```

is what ties the prescribed depths to actual binary valuations.
Condition (B), together with (R) and `d_i,g_i>=1`, checks all
branch guards: `3^d_i m_i-1` has exact binary valuation `g_i`,
since the next odd start is `2^d_(i+1)m_(i+1)-1`.
The rational model fails that missing normalization already at
its first new core. It is no counterexample to G1-K.

## Removing smooth factors is not a local repair

A simpler proposal is the positive odd core after removing both
prime factors,

```text
u(n)=(n+1)/(2^d(n) 3^v_3(n+1)).
```

It is invariant during an actual odd run. Nevertheless, at
arbitrarily deep pd selected returns both `u` and the depth can
increase. Here is a refinement of
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's full-tail terminal completion]],
using its parameters `d,b,L,O,C`.

Prescribe any `e>=1`. Choose arbitrarily large `H` satisfying

```text
2^H = C-3^O+3^(O+e)  (mod 3^(O+e+1)).                 (T)
```

The right side is a ternary unit. The elementary primitive-root
argument in L825 gives an unbounded progression of such `H`.
For sufficiently large `H`, put `n=(2^H-C)/3^O`. Then `n`
is positive, realizes the same full word
`1^d 0 1^b 0^(H-L) (10)^infinity`, and
`v_3(n+1)=e` by (T). Thus the original proof still gives
`F(n)=y=T^(d+1)(n)` and `d(y)=b>d`.

Since the intervening gap is one, `v_3(y+1)=0`, and direct
substitution gives

```text
u(y)/u(n) = 3^e (3^d+2^d/(n+1))/2^(b+1).              (U)
```

Take `e=d`. For `d>=4`, `b+1<=2d`, so this ratio is greater
than one. These actual natural witnesses refute strict
coordinatewise descent of `(u,d)` at all sufficiently deep
selected pd returns. They do not exclude every function of those
coordinates, and they converge, so they do not satisfy H1.

## Failure analysis and remaining obligation

The reset calculation is valid, but exponential cost is not a
budget. Arbitrarily long intervals of ordinary gaps can fund the
cost. L826 shows that even the entire H1 tail, exact positive
carrier, real floors and ternary valuations leave that funding
possible when binary normalization is removed. Retrying a
valuation-only credit with another real-height coefficient does
not repair this lost hypothesis.

The next useful operation must use (B) through the actual ordered
binary residue of the evolving odd unit in (R), or derive some
different restriction from natural H1. Merely adding the symbol
`m_i in odd N` to the desired budget leaves the hard link open;
no new well-founded quantity or exclusion theorem is supplied
here. The published mixed-representation comparison in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/matrix_envelope/_index|the matrix-envelope test]]
also fails to supply the missing rank.

The cost and future-peak interfaces are held at author standing.
The rational countermodel refutes the projected budget, and the
terminal family refutes the stated local repair. No positive
G1-K kill link is closed. This is a construction failure selecting
against two explicit replacements, not an impossibility theorem
for arithmetic methods or natural H1 exclusion.
