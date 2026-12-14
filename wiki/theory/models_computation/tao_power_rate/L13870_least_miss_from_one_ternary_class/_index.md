---
name: theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class
desc: |
  Two finite minima tend to the least positive integer
  missing one, with infinity for full convergence. Each
  objective uses just one prescribed unit class of
  growing ternary precision. With sums in both branch
  inequalities one linear program gives each minimum.
tags: []
sources: []
id: L13870
statement: |
  Let T halve even x and send odd x to (3x+1)/2.
  Put m equal to the least positive integer never
  reaching one, or infinity if none exists. For
  integer p let Q=3^p, L=log_2 Q, k=floor(2^(-46)L)
  and n=ceil(sqrt Q). Take 1<=k<=p-2 and choose
  any unit class c mod 3^k, allowed to vary with p.
  Use representatives 1,...,Q and modular arguments
  D_0 x=x/2, D_1 x=(3x+1)/2 and 2x mod Q. Put
  a(x)=(3+1/l(x))/2 for l(x) the least odd integer
  above one congruent to x mod Q. Choose F and G
  independently from sum and maximum. Over nonnegative
  real vectors w of maximum one impose
  w(x)<=F(w(D_0 x)/2,a(x)w(D_1 x)), w(2x)>=w(x)/2
  for every x and G(w(z): D_1 z=y)>=3w(y)/2
  for y congruent to 2 or 8 mod 9. The minima of
  max_(x=c mod 3^k) xw(x) and
  n max_(x=c mod 3^k, x>=n) w(x) exist and both
  tend to m as p tends to infinity. If F and G are
  sums, for either minimum drop the normalization,
  bound its objective by one and maximize sum_x w(x).
  The unique optimizer is the greatest feasible vector.
  Its largest entry is positive and finite and the
  reciprocal of that entry equals the given minimum.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782]
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_proof|_proof]]: Short inverse paths to the prescribed class put
every unit of large weight near a dyadic position.
Following the forward inequalities forces that
position to be zero. Doubling then recovers the
exact scale, even with the constant bound on the
selected labels above the square root.

***

**The objective can use one prescribed ternary class
and ignore every representative below the square root
of the modulus. The limit still gives the least miss,
including a possible multiple of three.**

## Statement

Let $T$ halve even positive integers and send odd $x$
to $(3x+1)/2$. A miss is a positive integer whose
trajectory never visits one, counting time zero.
Write $m$ for the least miss, with $m=\infty$ if
there is none.

For an integer $p$ put
$$
 Q=3^p,\qquad L=\log_2 Q,\qquad
 k=\lfloor 2^{-46}L\rfloor,\qquad n=\lceil\sqrt Q\rceil .
$$
Take $1\le k\le p-2$. At each $p$ choose any unit
class $c\bmod 3^k$. A unit means an integer prime
to three, of either parity. Use the representatives
$1,\ldots,Q$ modulo $Q$ and write
$$
 E=\{1\le x\le Q:x\equiv c\bmod 3^k\}.
$$
Reduce arguments modulo $Q$, including $2x$ and
$$
 D_0x=x/2,\qquad D_1x=(3x+1)/2 .
$$
Here division uses the modular inverse of two.
Let $\ell(x)$ be the least odd integer greater than
one congruent to $x$ modulo $Q$. Put
$a(x)=(3+1/\ell(x))/2$.

Choose $F$ and $G$ independently, each either the
sum or the maximum of its arguments. Use real weights
$w(x)\ge0$ with $\max_x w(x)=1$ satisfying
$$
 \begin{aligned}
 w(x)&\le F\big(w(D_0x)/2,a(x)w(D_1x)\big)
                                      &&(1\le x\le Q),\\
 w(2x)&\ge w(x)/2                     &&(1\le x\le Q),\\
 G\big((w(z))_{D_1z=y}\big)&\ge 3w(y)/2
                               &&(y\equiv2,8\bmod 9).
 \end{aligned}                                               \tag{1}
$$
The last row takes three arguments, all at units.
Define
$$
 A(w)=\max_{x\in E} xw(x),\qquad
 B(w)=n\max_{\substack{x\in E\\x\ge n}} w(x).
$$
For every choice of classes, with no compatibility
between precisions, the minima exist and
$$
          \lim_{p\to\infty}\min_w A(w)
        = \lim_{p\to\infty}\min_w B(w)=m .                    \tag{2}
$$

**Linear program.** With sums for both $F$ and $G$,
use nonnegative $w$ satisfying (1) without the
normalization. For $A$ impose $xw(x)\le1$ on $E$.
For $B$ impose $nw(x)\le1$ on $E\cap[n,Q]$ instead.
In either program maximize $\sum_{x=1}^Q w(x)$.
The unique optimizer $W$ is the coordinatewise
greatest feasible vector. For the chosen objective
$H=A$ or $B$, its normalized minimum is
$$
             \min_w H(w)=\frac1{\max_x W(x)},
                   \qquad 0<\max_x W(x)<\infty .             \tag{3}
$$

## What it says

There are $Q/3^k\le 3Q^{1-2^{-46}\log_2 3}$ labels
in $E$. Only these can enter either objective.
The forward inequalities still apply to every label.
Unbounded minima along even one sequence of precisions
and classes imply that every positive integer reaches one.

## What it does not give

The argument does not show that the minima diverge.
The finite problems admit feasible vectors even under
the hypothesis of full convergence.

## Comparison

[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_index|L13787 (3)]]
tests convergence by minimizing a count of binary
words over unit classes. Here the class can be
prescribed in advance. The minimization is over
weights satisfying the forward and inverse comparisons.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
on sparse classes gave both tests and the linear
program. A separate reader (Astra), distinct from the
writer and the author of this card, checked the tests
and obtained the same explicit $k$ for both. The proof
here derives both limits, including the case of a
maximum at a nonunit, and the finite optimization rule.
A separate reader (Sol) checked the draft, including
the growing precision, nonunit labels and both
linear programs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
supplies short paths from the prescribed class to odd
unit targets. For $B$ the proof uses the positive
weight at each length in the central range of
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof|Section 4 of its proof]]
to place a source close to the upper endpoint.

## How to verify

Check the trits remaining after every inverse choice
and the side of the dyadic approximation. Verify that
only one odd lift can retain large weight. In the test
with $B$, choose the length before the last doublings.
Check the normalization at a maximum divisible by three
and distinguish the largest entry in (3) from the sum.

## Roadmap

- [x] Recover the least miss from either objective.
- [x] Give one linear program per objective for the sum rules.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove unboundedness of either sequence of minima.
