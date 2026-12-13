---
name: theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals
desc: |
  A large offset first appears in a window of
  width comparable to the square root of the
  log threshold. The same Gaussian transition
  on an ordinary row has coefficient zero exactly
  when there is no escape.
tags: []
sources: []
id: L13835
statement: |
  Let C, mu, M_n, M and m be as in L13834.
  For Y,a tending to infinity with
  (ln Y-mu a)/((2 ln 2/3)sqrt(a)) tending to
  s in the extended real line, Y^2 m{M_a>Y}
  tends to C Phi(-s) for the standard normal
  distribution function Phi. With k tending to
  infinity independently and X_(k,a) of L13833,
  Y^2 3^k m{X_(k,a)>Y} tends to C Phi(-s)
  times the sum of 1/(y F(y))^2 over escaping
  positive odd y. Here F(y) is the product of
  1+1/(3 S^i y) over i>=0. At an inverse stop
  of large real height, the histories witnessing
  M>Y have a common prefix with conditional
  probability tending to one. Its law tends in
  total variation to that of independent gaps
  of masses 3*4^(-g) stopped by the same rule.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13832, L13833, L13834]
created: 2026-12-13T11:37:38Z
updated: 2026-12-13T11:38:45Z
---

# theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_proof|_proof]]: Compare the stopped inverse words by their
total mass. Use the log drift to locate the
stop and a finite grid to bound the remaining
depth. Compare pairs at a fixed meeting date
before removing the ordinary cutoff.

***

**The depth needed for a large offset has a Gaussian
transition. On the row of ordinary representatives
its coefficient measures escape alone.**

## Statement

Use the shortcut $T(2x)=x,T(2x+1)=3x+2$.
For a positive odd $y$ put $g(y)=v_2(3y+1)$ and
$Sy=(3y+1)/2^{g(y)}$. Say that $y$ escapes if its
odd orbit has no repetitions. Put
$$
 F_k(y)=\prod_{i=0}^{k-1}(1+1/(3S^iy)),\qquad
 F(y)=\lim_{k\to\infty}F_k(y).
$$
Use $m,M_n,M,C,\mu$ from
[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]].
For the least positive odd representative $v$ of
$z\bmod3^k$ write $X_{k,a}(z)=(M_{k+a}(z)-v)_+/v$,
as in [[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|L13833]].

Let $\Phi$ be the standard normal distribution
function, extended to both infinities. For
$Y\to\infty$, $a\to\infty$ with
$$
       \frac{\ln Y-\mu a}{\sigma\sqrt a}\to s,\qquad
       \sigma=\tfrac23\ln2,\quad s\in[-\infty,\infty],
$$
one has
$$
 \begin{split}
 Y^2m\{M_a>Y\}&\longrightarrow C\Phi(-s),\\
 Y^2 3^k m\{X_{k,a}>Y\}
 &\longrightarrow C\Phi(-s)
       \sum_{y\ {\rm escaping\ odd}}\frac1{y^2F(y)^2}.
 \end{split}                                                   \tag{1}
$$
In the second line $k\to\infty$ independently.

There is also a comparison of histories. Condition
$m$ on $M>Y$. A witness is an admitted finite word
of offset strictly above $Y$. Read its gaps backwards
starting from real input $Y$, replacing $u$ by
$(2^g u-1)/3$ at each gap $g$. Stop at the first
state at most $B$ for $Y>B\ge45$. As $B\to\infty$,
uniformly in $Y>B$, with conditional probability
tending to one **all witnesses agree up to the stop**.
For any measurable choice of witness, the distribution
of its stopped sequence of gaps has distance $o(1)$
in total variation from that of independent gaps of
masses $3\cdot4^{-g}$ with the same stop.

## What it says

At $Y=e^{\mu a}$ the normal factor is one half.
Vanishing of the second line of (1) along any such
sequence is equivalent to absence of escape.

## What it does not give

The comparison of histories ends at the stop. The
coefficient in (1) does not detect an extra cycle.

## Comparison

L13833 uses fixed powers below two. L13834 gives
the tail with unlimited depth. Here both the depth
and the threshold vary and one keeps the same
higher digits for every ordinary inverse.

The search covered large offsets, offset tails,
critical squares and ternary residuals in the
ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof uses
the terminal digit convention of L13832, the ordinary
row of L13833 and the critical overlap of L13834.

## How to verify

Compare the sum of stopped cylinder masses with their
union. Check the depth of the remaining witness before
using the normal limit. For the ordinary row, check
pairs at a fixed meeting date before growing the list
of possible sources.

## Roadmap

- [x] Prove the joint limit at the critical scale.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the second line of (1) by a quantity tending
  to zero at $s=0$.
