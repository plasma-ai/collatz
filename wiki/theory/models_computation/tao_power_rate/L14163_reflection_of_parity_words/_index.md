---
name: theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words
desc: |
  For the parities of X and a-X, sample the first row by independent
  bits of bias p. The joint block frequencies differ from the product
  of the sampled law and the fair bit law by more than a fixed
  tolerance with exponentially small probability, uniformly in a
  and on compact bias intervals inside (0,1).
tags: []
sources: []
id: L14163
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on all integers. Let w_n(x) be the
  parities of T^i x for 0<=i<n. Each binary word of length n
  determines a unique integer 0<=X_n<2^n with that word w_n(X_n).
  Give E=w_n(X_n) independent bits with probability p of one and
  take F=w_n(a-X_n). For binary words u,v of length ell<=n let
  f_n(u,v) be the fraction of the n-ell+1 complete overlapping
  windows showing u in E and v in F at the same position. For
  every integer ell>=1, epsilon>0 and compact interval I in (0,1)
  there are C,c>0 such that for every n>=ell, prescribed integer
  a and p in I,
  Pr(max_(u,v) |f_n(u,v)-p^(j(u)) (1-p)^(ell-j(u)) 2^(-ell)|
     >epsilon) <= C exp(-c n),
  where the maximum takes all pairs of length ell and j(u)
  counts the ones in u. [map: shortcut T on Z]
status: proved
tier: 0
depends_on: [L14162]
created: 2026-12-22T05:54:49Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words/_proof|_proof]]: Keep the affine relation between the two current sites.
At a disagreement the slope moves around a long cycle.
Its entropy forces a product law at stationarity. Uniform
conditional means on successive pieces give concentration.

***

**One exponential bound controls the joint frequencies of all
block pairs of a fixed length, uniformly in the reflection.**

## Statement

On all integers take $T(2x)=x$, $T(2x+1)=3x+2$ and put
$$
 w_n(x)=(T^i x\bmod 2)_{0\le i<n}.
$$
Choose $E$ by $n$ independent bits with probability $p$ of one.
Use the unique integer $0\le X_n<2^n$ with $w_n(X_n)=E$.
For a prescribed integer $a$ let $F=w_n(a-X_n)$.

For words $u,v$ of length $\ell\le n$ let $f_n(u,v)$ count
simultaneous occurrences of $u,v$ in $E,F$ respectively,
divided by $n-\ell+1$. Use every starting position from $0$
through $n-\ell$, including overlaps. Write $|u|_1$ for the
number of ones in $u$ and
$$
 \beta_p[u]=p^{|u|_1}(1-p)^{\ell-|u|_1}.
$$

Fix an integer $\ell\ge1$, $\epsilon>0$ and a compact interval
$I\subset(0,1)$. There are $C,c>0$ depending only on
$\ell,\epsilon,I$ such that for all $n\ge\ell$, all prescribed
$a\in\mathbb Z$ and all $p\in I$,
$$
 \Pr\left\{\max_{u,v\in\{0,1\}^{\ell}}
   \left|f_n(u,v)-\beta_p[u]\,2^{-\ell}\right|>\epsilon\right\}
       \le C e^{-cn}.
$$

## What it says

Reflection changes the start. Both records use the same map.
For $a=-1$ the low $n$ digits of the second start complement
those of $X_n$. At $p=1/2$ the comparison frequency for each
pair is $4^{-\ell}$.

## What it does not give

The maximum is over words. An offset selected after sampling
could be $a=2X_n$, making the rows identical. The constants
need not remain uniform as $p$ approaches zero or one. The
estimate gives no conclusion about a fixed positive orbit.

## What was on file and what is new

L14102 compares single parity bits at a specified date under
fair sampling. L14128 treats final words in two reflected
streams subject to a different sampling rule. Here the first
row can have a biased law, and one counts pairs at every
complete position.

## Standing

Proved, tier 0. This is `theorem_l_joint_digits`(2) in
`paper/parts/front_matter/introduction.tex`. The corresponding
proposition `Collatz.Paper.Digits.Reflection` records the
statement only. The [proof](_proof.md) derives the independent
input case of `reflection_law` at slope $-1$ and integer offset
in `paper/parts/p03_long_parity_words/reflected_words.tex`.
That theorem also covers $2$-adic offsets, slopes congruent to
$5$ or $7$ modulo eight and uniform sampling at a prescribed
count $j$ of ones when $p=j/n\in I$.

**Dependency roles.** The proof of
[[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index|L14162]]
supplies the slope entropy estimate and the projection bound
with two parity decoders. Its equality argument identifies
the stationary product law. Uniform conditional means on long
pieces then give the exponential bound. The digit and parity
frequency limit itself is not used.

## How to verify

Check that the disagreement bit is known before the next
sampled bit and that the slope stays in the classes $5,7$
modulo eight. In the stationary argument check both directions
of motion at a disagreement. In the finite estimate check the
conditional means, the omitted windows and the bounded lengths.

## Roadmap

The exponential estimate is proved for every prescribed reflection.
