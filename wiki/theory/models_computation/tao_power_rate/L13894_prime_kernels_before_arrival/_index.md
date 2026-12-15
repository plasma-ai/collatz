---
name: theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival
desc: |
  Two prime products stay large before arrival at one for
  almost all odd starts of a given size. After the transition
  the lower bound gains a logarithmic factor. One exceptional
  set covers all odd returns. The bounds do not force arrival.
tags: []
sources: []
id: L13894
statement: |
  For a positive odd x set x_0=x, G_0=0, g_i=v_2(3x_i+1),
  x_(i+1)=(3x_i+1)/2^g_i, G_(i+1)=G_i+g_i and
  D_t=2^G_t (x_t-1)-3^t x. For nonzero d let K(d) multiply
  the primes other than three with odd valuation in |d|.
  Put A_t=K(x D_t), B_t=K((x_t-1)D_t) for x_t>1, with
  A_t=1 and B_t=0 at x_t=1. For positive integers b tending
  to infinity let X=2^b, N=b/(2-log_2 3)+b^(2/3). For every
  positive w(b) tending to infinity, all but o(X) odd x in
  (X,2X] satisfy simultaneously at all integers t>=0 with
  x_t>1 that min(A_t,B_t)>X/w(b), and >Xb/w(b) if t>N.
  No fixed positive multiple of X works for either product
  even at t=0. For each choice F=A, B or their pointwise
  minimum, every positive integer reaches one iff for some
  such w and some subsequence b tending to infinity all but
  o(X) odd x in (X,2X] have a t>=0 with F_t<=X/w(b).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13778, L13890]
created: 2026-12-15T14:33:20Z
updated: 2026-12-15T14:33:20Z
---

# theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_proof|_proof]]: A determinant counts coefficients in one interval of
precisions. An auxiliary polynomial excludes large arrays
of products at separated precisions. Counting the possible
ratios over all dates then gives both bounds.

***

**For almost all starts two products of primes stay large at
every odd return before arrival at one.**

## Statement

Take a positive odd integer $x$. Set $x_0=x$, $G_0=0$ and
$$
 g_i=v_2(3x_i+1),\qquad x_{i+1}=(3x_i+1)/2^{g_i},\qquad
 G_{i+1}=G_i+g_i .
$$
For $d\ne0$ let $K(d)$ be the product of the primes other
than three of odd valuation in $|d|$, with empty product one.
For integers $t\ge0$ form the odd correction and the two kernels
$$
 \begin{aligned}
 D_t&=2^{G_t}(x_t-1)-3^t x,\qquad A_t=K(xD_t),\\
 B_t&=\begin{cases}
 K((x_t-1)D_t)&x_t>1,\\
 0&x_t=1 .
 \end{cases}
 \end{aligned}
$$
At $x_t=1$ we have $(A_t,B_t)=(1,0)$.

For positive integers $b$ tending to infinity put
$$
       X=2^b,\qquad N=b/(2-\log_2 3)+b^{2/3}.
$$
For every positive function $w(b)\to\infty$, all but $o(X)$
odd $x\in(X,2X]$ satisfy simultaneously for all $t$ with $x_t>1$
$$
       \min(A_t,B_t)>
       \begin{cases}
          X/w(b)&t\le N,\\
          Xb/w(b)&t>N .
       \end{cases}                                             \tag{1}
$$
No fixed positive multiple of $X$ works for either kernel
even at $t=0$ alone.

Take $F_t=A_t$, $B_t$ or $\min(A_t,B_t)$. For each choice,
every positive integer reaches one if and only if there exist
such a $w$ and a subsequence $b\to\infty$ along which all but
$o(X)$ odd $x\in(X,2X]$ have some $t\ge0$ with $F_t\le X/w(b)$.

## What it says

The date may depend on the entire orbit. With $w=\sqrt b$
both kernels exceed $X\sqrt b$ at all nonarrivals after $N$
outside the exceptional set. Both start at most $2X$.

## What it does not give

The lower bounds do not force either kernel to become small.
They give no optimal scale after $N$ and no conclusion about
a particular fixed start.

## Comparison

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
gives the $X/w$ bound for $A_t$ assuming a quantitative
Subspace Theorem. Here a determinant treats observations of
comparable precision. A polynomial in many variables excludes
certain arrays of observations at widely separated precisions.
Together they give the two estimates in (1).

## Standing

Proved, tier 0. The same author derived the joint bounds,
proved the auxiliary polynomial result and wrote the two
pages. Three separate readers (GPT-6) checked the working
proof of the determinant, separated degrees and count of
starts. Three further readers (GPT-6) checked the corresponding
arguments on these pages. All six were distinct from the author.
These were focused readings. No independent verification
record is filed.

**Dependency roles.** The
[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
proof supplies the return time estimates, the visit to a
bounded site and a deletion at large sites on escaping paths.
Those arguments are independent of its arithmetic hypothesis.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives positive density for any nonempty invariant set of
misses, used for the converse on a subsequence.

## How to verify

Check the two lists of columns after taking Taylor coefficients.
In the polynomial argument distinguish reduced rational heights
from the denominators used for divisibility. Check the count
with one factor fixed before summing over all dates.

## Roadmap

The [[theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_proof|proof]]
establishes (1), sharpness at date zero and the equivalences.
For convergence it would suffice to force a small value on the
stated subsequence.
