---
name: theory/g1_tower/L832_inverse_spine_localization/_proof
desc: |
  A positive signed shadow prices departures from an odd spine.
  Its product identity gives linear localization in the height excess;
  integer transport near ternary anchors zero and one forbids shallow joins.
tags: []
sources: []
created: 2026-10-21T17:22:00Z
updated: 2026-10-21T17:22:00Z
---

# theory/g1_tower/L832_inverse_spine_localization/_proof

The
[[theory/g1_tower/L832_inverse_spine_localization/_index|statement fixes the maps and the original target bound]].
All exponents below are integers; inverse exponents are listed in traversal
order from the endpoint toward the predecessor.

## The actual spine and the necessary height cost

Write `y=2^D u-1`. Since `D<v2(y+1)`, `u` is positive and even.
Consequently

```text
T^j(y)=2^(D-j) 3^j u-1,   0<=j<=D,
x=T^D(y)=3^D u-1
```

are positive odd integers. These are also `j` accelerated transitions,
all with exponent one. An inverse step at a positive input satisfies

```text
((2^b z-1)/3)+1 >= (2/3)(z+1),   b>=1.                  (1)
```

Thus any `k`-step positive inverse path from `x` to `m` obeys
`m+1 >= (2/3)^k(x+1)`. If `k<=D`, this is at least `y+1`, so
`m<N<=y` is impossible. If `k=D+r`, it gives

```text
2^r(y+1) <= 3^r(m+1) <= 3^r(N-1),                     (2)
```

where the last inequality uses that `m` and `N` are odd and `m<N`.
This proves the necessary lower bound `r>=r0`. The integer `r0` exists
because `N-1>0` and `(3/2)^r` is unbounded. Here `r0>=1`.

## The signed integer shadow

For an admissible inverse path and `i<=D`, direct induction gives

```text
z_i=2^(B_i) 3^(D-i) u-q_i,
q_0=1,   q_i=(2^(b_i) q_(i-1)+1)/3.                    (3)
```

The first term is an even integer, so integrality and oddness of `z_i`
imply that `q_i` is an odd integer. The recurrence makes it positive.
With `eta_i=2^(S_i)-q_i`, subtraction gives

```text
eta_0=0,
eta_i=(2^(b_i) eta_(i-1)+2^(S_i)-1)/3.                 (4)
```

Since `S_i>=0`, `eta_i>=0`. Until the first exponent greater than one,
`q_i=1` and `eta_i=0`. At and after a departure, `S_i>0` and
`eta_i>0`. In particular, writing `S=S_D`,

```text
q_i<=2^(S_i),
z_D=2^S y+eta_D,
eta_D>=1 after departure,   0<=eta_D<2^S always.        (5)
```

After departure `q_i>1`: an odd integer greater than one is at least
three, and its next positive integral image under (3) cannot be one.
The deterministic map

```text
U_-(q)=(3q-1)/2^v2(3q-1)
```

sends `q_i` to `q_(i-1)` exactly. A repeated value after departure
would lie on a cycle while also reaching the fixed point one. This is
impossible for a function. Therefore the `h=D-i0+1` values after the
first departure are distinct odd integers in `[3,2^S-1]`, giving

```text
h<=2^(S-1)-1.                                         (6)
```

This argument makes no claim about other trajectories of `U_-`.

## A product estimate and the localization inequality

All exponents before `i0` are one. Multiplying
`2^(b_i)=(3q_i-1)/q_(i-1)` from `i0` through `D` telescopes to

```text
2^(S+h)=q_D product_(i=i0)^D (3-1/q_i).
```

Each `q_i>=3`, and `q_D>=3`. Hence

```text
2^S >= 3(4/3)^h.                                      (7)
```

The arbitrary final `r` inverse steps, (1), (5), and the original
target bound give

```text
2^r(2^S y+2) <= 2^r(z_D+1)
                <= 3^r(m+1) <= 3^r(N-1).              (8)
```

Combining (6) with (8) proves

```text
2^(r+1)(y(h+1)+1) <= 3^r(N-1).                        (9)
```

For the sharper dependence on height excess, suppose `r<=r0+s`.
Minimality of `r0` and `y>=3` imply

```text
(3/2)^r(N-1) < (3/2)^(s+1)(y+1) <= 2(3/2)^s y.
```

Together with (8), this yields `2^S<2(3/2)^s`. Now (7) gives

```text
3*2^(2h+s) < 2*3^(h+s),                               (10)
```

so `h<=H_s`. The defining set for `H_s` is finite: its inequality
is `(4/3)^h<(3/2)^(s-1)`. It has no positive solution for
`s=0,1`. For `s>=2`, since `(4/3)^3>(3/2)^2`, a solution cannot
have `2h>=3(s-1)`. This proves the stated linear bound on `H_s`.

## Equality of the predecessor sets

The initial `D-h` exponent-one inverses take `x` to

```text
2^(D-h) 3^h u-1 = T^h(y).
```

Deleting them leaves the same `m` reaching `T^h(y)` after `h+r`
accelerated steps. The preceding argument puts `h` in the claimed
finite range. If there is no departure through `D`, the path reaches
`y` exactly, giving the `h=0` term.

Conversely, any `m` in a term on the right reaches `T^h(y)` after
`h+r` accelerated steps. Appending the known `D-h` exponent-one
forward steps reaches `x` after `D+r` steps. This proves both set
inclusions. The path can exceed the endpoint's forward maximum; the
proof imposes no such height cap.

## The ternary anchor at zero

Let `0<=r<=v3(y)`. The case `r=0` follows from (1). Suppose `r>=1`
and split the first `D` inverse steps by (5):

```text
z_D=2^S y+eta,   0<=eta<2^S.
```

If `eta=0`, then `3|z_D`, so no further inverse odd step is integral.
If `eta>0`, let the final `r` exponents have partial sums `A_j`.
Because `3^r|y`, the homogeneous term `2^(S+A_j)y/3^j` is integral
at each stage. Subtracting it from the actual path gives integers

```text
c_0=eta,   c_j=(2^(b_(D+j))c_(j-1)-1)/3.
```

They remain positive: the numerator of an integral step from a positive
integer is positive. Thus `c_r>=1`. If `A=A_r` and `C>0` is the
literal positive carry of this nonempty word in forward order, then

```text
3^r c_r=2^A eta-C,
2^A/3^r > c_r/eta >= 1/eta.
```

Consequently `alpha=2^(S+A)/3^r>2^S/eta>1` and the actual terminal
value is `m=alpha y+c_r>y`. It cannot belong to `J_(D+r)(x;N)`.

The argument does not assume that arbitrary rational inverse stages
stay positive: positivity is proved only after their integrality has
been obtained from `3^r|y`.

## The ternary anchor at one

Now let `0<=r<=v3(y-1)`. The case `r=0` again follows from (1).
For `r>=1`, rewrite the same boundary state as

```text
z_D=2^S(y-1)+beta,   beta=2^S+eta,   1<=beta<2^(S+1).
```

The integer `beta` is odd: it is one when `S=0`, and `eta` is
odd when `S>0`. Subtracting the homogeneous term
`2^(S+A_j)(y-1)/3^j` from each tail state now gives integers

```text
e_0=beta,   e_j=(2^(b_(D+j))e_(j-1)-1)/3.
```

They are positive by induction. They are odd because the subtracted
homogeneous term is even. Thus this is an actual accelerated inverse
path: `U(e_j)=e_(j-1)` with its exact exponent. Let `e=e_r`,
`A=A_r`, and let `C>0` be the literal carry of these `r` steps.
Then

```text
3^r e=2^A beta-C,
alpha=2^(S+A)/3^r > 2^S e/beta,
m=alpha(y-1)+e.
```

If `beta>1`, then `e` cannot equal one: otherwise `U^r(e)=1`
would equal `beta`, since `U(1)=1`. Hence `e>=3`, so
`alpha>e/2>=3/2`, and `m>y`. If `beta=1`, then `S=eta=0`;
the positive carry gives `alpha>e>=1`, again implying `m>y`.
Either conclusion excludes `m<N<=y`.

Only the explicit fixed point `U(1)=1` is consumed. No termination
claim for `beta`, `e`, or the original source is used. Unlike the
anchor at zero, this obstruction permits the source `y` to be a
ternary unit, as later odd states of an actual orbit must be.
