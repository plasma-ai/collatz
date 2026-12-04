---
name: theory/g2_divergence/L4988_ramp_periodic_excess/_proof
title: 'Proof of the exact ramp periodic excess'
desc: |
  Every repeated overlap has at most one three; the resulting quadratic expression has its maximum at run 31.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Proof of the exact ramp periodic excess

***

Put W*=product_(j>=1)(2^j3). Index W* from zero, and let the j-th run be `2^j 3`. Its start is
`s_j=(j-1)(j+2)/2` and its three is at `t_j=j(j+3)/2-1`.
The factor 22 at positions [2,4) recurs at [209,211). This makes a
207-periodic factor of length 209. It contradicts the proposed inference that every
repetition with repeated part of length at least two has period at most j+1
near run j. Repeated factors with one three can also recur at nonadjacent
threes, not only the next one.

What is true: a repeated factor contains at most one three. A factor with two
threes determines the distance between its first two threes, which determines
their indices uniquely because the successive gaps are strictly increasing.

Let `[s,e)` be any p-periodic factor of length greater than p, and put
`b=s+p`. Write `L(t),K(t)` for total cost and odd count before block t, and put G_t=3^K(t)/2^L(t).
For any marked position n inside that factor, the excess in the bilateral periodic norm bound is

```text
L_F+(k_P-k_V)log_2(3)-log_2(G_n)
  = L(e)-K(b)log_2(3)                              (RB)
  = cost(W*[b:e])-log_2(G_b).
```

It is independent of the mark n. If the window is shorter than one period,
its contribution is nonpositive; choosing an unseen part of the period cannot
increase it. Thus it suffices to treat actual repetitions.

Put `g2=2log_2(3)-3` and `g3=3log_2(3)-4`. If the repeated overlap contains
one three, let its earlier three be j and its later three be k>j. Write the
overlap as `2^a 3 2^c`. Necessarily `a<=j`, `c<=j+1`, and
`b=t_k-a`. Consequently (RB) equals

```text
(3+g2)a + 3c + 4 - g2*k(k+1)/2 - g3*(k-1)
 <= E1(k) := 6k+1 - g2*(k^2-k+2)/2 - g3*(k-1).
```

Equality is attained with j=k-1, a=k-1, c=k. If the overlap contains no three
and starts in run k, its length is at most k, and

```text
(RB) <= 3k-g2*k(k-1)/2-g3*(k-1) < E1(k).
```

This includes one-letter overlaps and arbitrarily large periods. Finally

```text
E1(k+1)-E1(k) = (3k+10)-(2k+3)log_2(3).
```

The increments strictly decrease. They are positive at k=30 and negative at
k=31, certified respectively by `2^100>3^63` and `2^103<3^65`. Hence the
exact global maximum is

```text
C* = E1(31) = 1705-1022log_2(3) = 85.1683242629...,
```

attained by [464,558), period 32. The finite check enumerates every period,
without a period cap, through run 45: 44594 maximal factors. Every upper-bound
comparison is performed with integers, not floating-point evidence. The decimal
is descriptive only; the proof establishes the infinite conclusion.

This bounds the **numerical periodic-window inequalities**, not the full
integer-realizer condition. To make the distinction explicit, for the real
trajectory `z_n=G_n*xi-theta_n` with this word, define -theta_n as the real inverse-limit seed of the tail beginning at n. Then theta_n is in [8/11,4], and the affine identity holds at every n.
Since `Delta/3^k>=1/9`, all numerical inequalities in [[theory/g2_divergence/L4984_p5_bilateral_periodic_precision/_index|L4984]] are numerically compatible with

```text
xi >= 36*2^C* + 36/11.
```

This does not make z_n ordinary integers or satisfy their full increasing
congruences. It shows only that those periodic-window magnitude tests cannot
force a contradiction for a sufficiently large putative source. [[theory/g2_divergence/L4985_p5_affine_run_irrationality/_index|L4985 excludes W* using rational auxiliary forms instead]].
