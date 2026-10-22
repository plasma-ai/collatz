---
name: theory/g0_cycles/L973_separator_clock_transfer/_proof
desc: |
  Affine carry derivation, literal parity realization, unit-displacement
  classification and positive integer witnesses for separator clock transfer.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# theory/g0_cycles/L973_separator_clock_transfer/_proof

The proof is author-recorded by Plasma AI. It uses no external theorem or
unproved cycle-exclusion premise.

## Integer endpoints realize the word

For a binary word `u=(u_0,...,u_(B-1))`, put

\[
 K=\sum_i u_i,\qquad
 C(u)=\sum_{i:u_i=1}2^i3^{\sum_{j>i}u_j}.
\]

Direct affine composition gives

\[
 F_u(z)=\frac{3^Kz+C(u)}{2^B}.
\]

If `z` and `F_u(z)` are integers, reduction of this identity modulo two
gives `z=u_0 (mod 2)`. Indeed `C(u)=u_0 (mod 2)`. The first branch
therefore is the actual shortcut branch and has an integer output.
Apply the same argument to the remaining word. Induction proves every
branch guard. If `z>0`, every intermediate value is positive as well.
Conversely, if the terminal integer is positive, read this integer path
backward: its predecessors are `2y` or `(2y-1)/3`. For `y>=1`
both expressions are positive; an integral predecessor is therefore at
least one. Induction forces every earlier integer state to be positive.
This uses the integer lower bound one, not positivity of an arbitrary
rational endpoint. It proves literal realization and positivity together.

## The changed endpoint and signed carry

For the two words in the statement, both clocks equal `B=b+r-1`
and both odd counts equal `r`. Their carries are

\[
 \begin{aligned}
 C(w)&=2^b(3^{r-1}-2^{r-1})+3^{r-1},\\
 C(v)&=2^{b-t}(3^{r-1}-2^{r-1})+3^{r-1}.
 \end{aligned}
\]

For example, sum the contributions of the last `r-1` consecutive odd
branches as a finite geometric sum; the first odd branch contributes
`3^(r-1)`. The inverse equations at `n` and `n-d` give

\[
 x-y=\frac{2^B d-C(w)+C(v)}{3^r}
 =D_{r,b,t}(d).
\]

This is the displayed formula for `D`. Since the affine map has nonzero
slope, `y=x-D` is the only possible origin. An actual positive integer
origin implies `D` is an integer. Conversely, integral `D` makes `y`
an integer, and the positive integer endpoint `n-d` forces literal
realization and positivity by the preceding argument. The inequality
`y<x` is exactly `D>0`.

In backward odd-step notation the exponents change from

\[
 (\underbrace{1,\ldots,1}_{r-1},b)
 \quad\hbox{to}\quad
 (1+t,\underbrace{1,\ldots,1}_{r-2},b-t).
\]

All exponents remain positive because `0<=t<b`. The intermediate value
may exceed the reference value. No one-sided intermediate difference is
assumed, and both block clocks are `B`.

## A bound on every intermediate value

At an odd step `T(z)+1=3(z+1)/2`. At an even positive step
`T(z)+1=z/2+1<=z+1`. Therefore, after any prefix with `j` odd
steps from a positive start `y`,

\[
 T^h(y)+1\le(3/2)^j(y+1).
\]

An accepted block has `j<=r`. If `D>0`, its origin satisfies
`y<x`, so every intermediate state is at most `(3/2)^r(x+1)-1`.
The number of intervening even steps does not increase this bound.
For a fixed reference period with block origins at most `M` and block
odd counts at most `R`, every accepted decreasing transfer consequently
lies below the single bound `(3/2)^R(M+1)-1`. This is conditional
on constructing each accepted transfer. It supplies no such choices.

## Unit displacement

For `r=2` and `d=1`,

\[
 D=\frac{2^{b-t}(2^t+1)}9.
\]

The order of two modulo nine is six, and `2^t=-1 (mod 9)` holds exactly
for `t=3 (mod 6)`. These are exactly the integral cases; all are positive.
For odd `t`,

\[
 v_3(2^t+1)=1+v_3(t).
\]

Here is an elementary proof of that valuation. Write `t=3^h u` with
`u` odd and not divisible by three. Modulo nine, `u=1` or `5 (mod 6)`,
so `v_3(2^u+1)=1`. If `a=-1 (mod 3)`, then
`a^2-a+1=3 (mod 9)`. Factoring
`a^3+1=(a+1)(a^2-a+1)` therefore adds exactly one to the valuation.
Apply this `h` times. Division by nine proves `v_3(D)=v_3(t)-1`.

For `r=3`, the numerator after removing the factor `2^(b-t)` is
`5-2^t`. At `t=0,1,2` it is `4,3,1`, respectively, none divisible
by `27`; at `t>=3` it is negative. For `r>=4` the corresponding
quantity is

\[
 2^t(2^r-3^{r-1})+(3^{r-1}-2^{r-1}).
\]

At `t=0` the resulting `D=2^(b+r-1)/3^r` is nonintegral.
At `t=1` the quantity is
`3(2^(r-1)-3^(r-2))<0`. Its coefficient of `2^t` is negative,
so it stays negative for every larger `t`. This proves the classification
of positive integral unit differences. Negative differences are not
excluded; they correspond to a larger earlier origin.

## Continuing through further odd steps

Suppose `s` further original odd inverse steps, with positive exponents
`a_1,...,a_s`, are defined on the reference path. Copying each step
multiplies the difference by `2^(a_j)/3`. Thus the earlier difference is

\[
 \frac{2^{a_1+\cdots+a_s}D}{3^s}.
\]

Because the reference earlier boundary is an integer, the new earlier
boundary is integral if and only if `3^s|D`. This also makes every
intermediate copied boundary integral. All are positive because their
terminal point is a positive integer, by the backward argument above.
In the two-odd-step unit case, the valuation just proved makes the
condition equivalent to `t` being an odd multiple of `3^(s+1)`.
Its smallest possible value is `3^(s+1)`, so the available inverse
exponent must have `b>=3^(s+1)+1`. The even separator itself has
`b-1>=3^(s+1)` steps. This is a cost within this operation, not an
all-method bound on ternary divisibility.

## Positive integer family at every depth

Use `t,Q,B,D,N,M` from the statement. The valuation identity shows
`Q|2^t+1`, so `D,N,M` are positive integers and `N-M=D>0`.
For the original and changed words, direct composition gives

\[
 \begin{aligned}
 F_{1^{s+1}0^t1}(z)
  &=\frac{Q(z+1)-3\,2^{s+1}+2^{B-1}}{2^B},\\
 F_{1^{s+2}0^t}(z)
  &=\frac{Q(z+1)-2^{s+2}}{2^B}.
 \end{aligned}
\]

Substitute `N+1=2^B+3D`, `M+1=2^B+2D` and
`QD=2^(s+1)(2^t+1)`. The endpoints are `Q+2` and `Q+1`.
Integer endpoint realization proves every asserted parity and positive
intermediate value. These words are the two-odd-step transfer with
`b=t+1`, preceded by `s` copied odd inverse steps.

The family has increasing separator length and shortcut time as `s`
increases. It is not a bounded past of a fixed point, and it supplies
neither a periodic input nor a periodic output. This distinction is part
of the statement's scope.
