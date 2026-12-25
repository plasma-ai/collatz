---
name: theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count
desc: |
  A maximum over cuts gives the remaining information after
  revealing both ternary digits and intervals of parities.
tags: []
sources: []
id: L15051
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  On length s binary words with j ones, p=j/s in a compact
  subinterval of (0,1), give the bits on a union I of at
  most k intervals, k fixed, and the affine numerator mod
  3^h, h>=j. Put a=H_2(p) in bits and theta=log_2 3. Under
  the uniform law the log class size is
  max_t (a(t-#(I intersect [0,t)))-theta(pt+h-j))_+ +o(s)
  simultaneously, with exponentially small tail for every
  fixed positive tolerance times s. The formula also gives
  the conditional entropy for any input law of entropy
  a s-o(s). At h=j and p below p_* bounded away from it,
  the size formula holds for retained paths at all but
  exponentially few unit root classes in proportion.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148]
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_proof|_proof]]: Use addition with a high entropy word in each hidden
block. In the resulting sum one can recover all the
random blocks by separation at two and three.

***

**It matters which end of the record is known.**

## Statement

Take $T(2n)=n$ and $T(2n+1)=3n+2$. Read the bits in forward
order with ones at $0\le i_1<\cdots<i_j<s$. Use

$$
 P=\sum_{r=1}^j2^{i_r}3^{j-r},\qquad
 D(I,h)=\max_{0\le t\le s}
    \{a(t-\#(I\cap[0,t)))-\theta(pt+h-j)\}_+ .
$$

Here $p=j/s$, $a=H_2(p)$, $\theta=\log_2 3$. For $p$ on a
compact subinterval of $(0,1)$ and fixed $k,\epsilon>0$
take $I$ a union of at most $k$ intervals of sites and
integer $h\ge j$. Record the bits on $I$ and $P\bmod 3^h$.
Any input law of entropy $as-o(s)$ has conditional entropy
$D(I,h)+o(s)$ given the record, uniformly over $I,h$.
Under the uniform input law the number $M$ of words with
the sampled record satisfies $|\log_2 M-D(I,h)|\le\epsilon s$
simultaneously in all $I,h$ except with probability
$2^{-\Omega(s)}$.

Write $f(p)=a-\theta p$ and $p_*$ for its positive zero.
For $p$ in a compact subinterval of $(0,p_*)$, discard at
most a fraction $2^{-cs}$ of units modulo $3^s$. Take any
positive representative $y$ in the remaining classes. In the
set of starts with $T^s x=y$ and $j$ odd moves, retain any
subset containing all first visits from starts prime to three.
For a uniform retained start the same bound holds at $h=j$,
with $M$ counting only retained starts sharing the bits.
The positive constants can depend on the compact interval,
$k$ and $\epsilon$. For the first or last $\ell$ positions
the answers are $(sf(p)-a\ell)_+$ and $(s-\ell)f(p)$,
respectively.

## Standing

**Dependency roles.** L14148 supplies the lower count for
first visits, with the bounded final path in `ph_off_center`
for even targets. The separation argument uses the rational
Subspace Theorem at the three specified places. This proves
the extended entropy assertion of L14506 by using no
observed letters and fixing the first bit to one. L14556
treats a different law, sampled by size of the starting
integer.

## How to verify

In `paper/parts/p04_backward_tree/prescribed_histories.tex`
read `ph_binary_smoothing`, `ph_window_law` and
`ph_window_root`. The smoothing lemma allows the other
summand to depend on the hidden block.

## Roadmap

Below the threshold for the first $\ell$ bits the leading
entropy alone gives no total variation approximation.
