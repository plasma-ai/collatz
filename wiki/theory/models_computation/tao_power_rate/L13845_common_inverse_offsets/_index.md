---
name: theory/models_computation/tao_power_rate/L13845_common_inverse_offsets
desc: |
  At each prescribed real number the chance of
  membership in a closed inverse section is given
  by the shortest finite representation. Intersecting
  sections at all large lifts of k trits keeps exactly
  the offsets through depth k, even for lifts making
  a strict arrival at one fixed unit.
tags: []
sources: []
id: L13845
statement: |
  For finite words of positive gaps with cumulative totals H_i
  use Y_j=sum_(i=1)^j 3^(i-1)2^(-H_i), Y_0=0. For ternary v
  put K_v=closure in R of all Y_j with Y_j=v mod 3^j. For
  each r>=0 let l(r) be the minimum j with Y_j=r, infinity
  when absent. Then Pr(r in K_v)=3^(-l(r)) for ternary Haar v.
  At every k>=0 and fixed trit class a mod 3^k, the intersection
  over v in the class consists exactly of the admitted offsets
  through depth k. The same holds using just odd ordinary lifts
  v above any given bound, optionally required to reach any one
  prescribed positive odd t prime to three strictly, meaning
  T^d v=t and T^i v>2^((d-i)/128)t for all 0<=i<d. For uniform
  odd v in [Z,2Z) with either restriction on arrivals and those
  k trits, the probability of r in K_v tends to the conditional
  Haar probability in the trit class.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13814, L13826, L13834]
created: 2026-12-13T16:12:40Z
updated: 2026-12-13T16:16:14Z
---

# theory/models_computation/tao_power_rate/L13845_common_inverse_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13845_common_inverse_offsets/_proof|_proof]]: At a fixed real argument remove all infinite
representations by a positive transfer operator.
Control deep predecessors of most ordinary targets
by counting collisions on finite unions of paths.

***

**An offset that survives every lift of a ternary
prefix already occurs within that prefix length.**
The statement concerns closed sets, so the reason
must also exclude a common limit of long words.

## Statement

For finite words of positive integers $g_i$ put
$$
 H_i=\sum_{l=1}^i g_l,\qquad
 w_i=3^i 2^{-H_i},\qquad Y_j=\tfrac13\sum_{i=1}^j w_i .
$$
Include the empty word with $H_0=Y_0=0,w_0=1$.
For $v\in\mathbb Z_3$ admit the word of length $j$
when $Y_j\equiv v\bmod 3^j$. The set $K_v$ is the
closure on the real line of all admitted $Y_j$.
At a positive odd integer $v$ this is the inverse
tree under odd returns of $T(2x)=x,T(2x+1)=3x+2$,
with repeated visits allowed.

For $r\ge0$ let $\ell(r)$ be the least length of
any word with $Y_j=r$ as real numbers. Set $\ell(r)=\infty$
if there is none. With $m$ ternary Haar probability,
$$
               m\{v:r\in K_v\}=3^{-\ell(r)}.                   \tag{1}
$$
For each fixed $r$, membership outside the admission
cylinder of a shortest word has probability zero.
When no word exists the cylinder is empty.

Fix $k\ge0$ and $a$ modulo $3^k$. Then
$$
 \bigcap_{v\equiv a\bmod 3^k} K_v
      =\{Y_j:0\le j\le k,\ Y_j\equiv a\bmod 3^j\}.              \tag{2}
$$
The same holds restricting the intersection to positive
odd integers $v$ above any fixed bound. One can also
require strict arrival at any fixed positive odd $t$
prime to three, meaning that for some $d\ge0$,
$$
 T^d v=t,\qquad T^i v>2^{(d-i)/128}t\quad(0\le i<d).
$$
Under either convention, sample the eligible odd $v$
uniformly in $[Z,2Z)$ with $v\equiv a\bmod 3^k$.
For each $r\ge0$,
$$
 \lim_{Z\to\infty}\Pr(r\in K_v)
                   =m\{v:r\in K_v\mid v\equiv a\bmod3^k\}.    \tag{3}
$$

## What it does not give

An individual section may contain many limit points.
The exceptional addresses in (1) depend on $r$. The
result does not decide membership at a designated
address or whether that address reaches one.

## Comparison

[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|L13826]] gives zero product volume and
nullity of restricted real sections at ordinary targets.
Here the other section is evaluated at **every** fixed
real argument. The comparison covers inverse sections,
common prefixes, real offsets and ternary lifts in
the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]] supplies the positive real density
and convergence on a fixed interval.
[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]] bounds large sections.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|L13826]] supplies the product nullity
and control of tails at almost every address.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] counts the strict arrivals.

## How to verify

Check the strict positivity of the real residual in the
iteration for infinite words. For ordinary lifts check the
collision count for a union of walks and the multiplicity
of a predecessor across the selected paths.

## Roadmap

- [x] Determine the common set in every fixed trit class.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control the rate for neighborhoods of a fixed real point.
