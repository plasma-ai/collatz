---
name: theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits
desc: |
  A block of polynomial length and its counterparts at
  successive powers of three first reach a prescribed odd
  target together, within both logarithmic time limits.
tags: []
sources: []
id: L13804
statement: |
  Write T(2x)=x, T(2x+1)=3x+2, J_n for the odd count in
  n steps and nu=2-log_2(3). There are absolute c,C>0
  with the following property. Let z be a positive odd
  integer prime to three and m=log_2(X/z) sufficiently
  large. Set l=floor(m/8192). For integers 1<=u<=cm and
  0<=e<=m/4096, in each class modulo 3^e there are at least
  (X/(z 3^e)) exp(-C(1+u^2/m)) integers X/4+2^u<x<X-2^u
  for which all starts y=3^a x+b, 0<=a<=u, |b|<=2^u
  (a,b integers), have equal (T^l y,a+J_l(y)). They first
  hit z at the same shortcut time (depending on x) with at
  most log_2(y/z)/nu odd departures and 3log_2(y/z)/nu
  ordinary steps through this visit. For 1<=u<=cl and x
  uniform modulo 2^l the probability of these simultaneous
  equalities at l lies between exp(-C(1+u^2/l)) and
  exp(-u^2/(2l)), taking a sufficiently large positive lift.
  [map: shortcut T and ordinary Collatz]
status: proved
tier: 0
depends_on: [L13744, L13795]
created: 2026-12-12T17:38:12Z
updated: 2026-12-12T17:38:12Z
---

# theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|_proof]]: Use fair bits to reduce the number of different affine
  functions, then bias the next bit only when the extreme
  exponents can move. Lift the common image to the target.

***

**For every sufficiently large $H$ there are $H$ consecutive
integers below $H^{O(1)}$ that first reach one at the same
shortcut step. This takes $O(\log H)$ ordinary steps.**

## Statement

Use binary logarithms. Take the shortcut map
$T(2x)=x,\ T(2x+1)=3x+2$, let $J_n$ count odd departures
in $n$ steps, and put $\nu=2-\log 3$. An ordinary step
halves an even integer or takes an odd integer $y$ to $3y+1$.
For a positive integer $u$ take all the starts
$$
               y=3^a x+b,\qquad 0\le a\le u,\quad |b|\le 2^u
$$
with integral $a,b$. Say they have merged at time $l$ if
$$
              (T^l y,\ a+J_l(y))=(T^l x,\ J_l(x))
                               \quad\text{for every }a,b .     \tag{1}
$$
This tests a residue of $x$ modulo $2^l$. Use a lift large
enough that all the starts are positive.

There are absolute constants $c,C>0$ with the following
properties, decreasing $c$ and increasing $C$ as needed.

1. For integers $1\le u\le cl$ and $x$ uniform modulo $2^l$,
   $$
       \exp(-C(1+u^2/l))\le\Pr((1))\le\exp(-u^2/(2l)).
                                                                    \tag{2}
   $$
2. Let $z$ be any positive odd integer prime to three,
   $m=\log(X/z)$ sufficiently large, $l=\lfloor m/8192\rfloor$,
   and take integers $1\le u\le cm$, $0\le e\le m/4096$.
   In each class modulo $3^e$ at least
   $$
               \frac{X}{z3^e}\exp(-C(1+u^2/m))                 \tag{3}
   $$
   integers $X/4+2^u<x<X-2^u$ satisfy (1) and the following
   first visit bounds. All the starts first hit $z$ at the
   same shortcut time, which may depend on $x$. Each uses
   at most
   $$
              \frac{\log(y/z)}{\nu}\quad\text{odd departures},
        \qquad \frac{3\log(y/z)}{\nu}\quad\text{ordinary steps}.
   $$

The opening claim follows with $z=1$, $e=0$,
$u=\lceil\log H\rceil$ and $m$ a sufficiently large fixed
multiple of $u$. More generally, any exception to convergence
to one would imply such blocks entirely missing one. Use for
$z$ the odd part of the image of a missing odd integer.
That odd part is prime to three and still misses one.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
bounds the time needed to identify a pair of affine maps.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
counts first visits to the target from a prescribed ternary
class. Its estimate applies to the common image.

**Scope.** The result gives many locations for a block at
each sufficiently large scale. It leaves open how far a
given integer can be from all such blocks.

## How to verify

Track the number of affine maps separately from their exponent
range. Check the waiting times when the range is a multiple
of a large power of two. In the final lift keep the sign of
the correction to the deadline and the cost of the binary
and ternary congruences.

## Roadmap

- [x] Bound the probability of a simultaneous merger on a full interval.
- [x] Impose the common first visit and both time bounds.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound gaps between blocks of visitors to one.
