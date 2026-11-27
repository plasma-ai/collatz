---
name: theory/g2_divergence/L9391_integer_return_code_complexity/_proof
desc: "Repeated windows give nonzero integer differences divisible by long binary cylinders, while centered counters have a uniform growth ceiling."
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# theory/g2_divergence/L9391_integer_return_code_complexity/_proof

***

**Standing.** Author-recorded proof, tier 0.

Use
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390's exact binary cylinders and two expanding parameter maps]].
Set $p=7153$, $C=194439$, $c=64813$ and $z=ps+C$.
The centered maps are

$$
C_0(z)=\frac{3^{12}z}{2^{19}},\qquad
C_1(z)=\frac{3^{13}(z-c)}{2^{20}}.
$$

On a positive parameter both strictly increase $z$. Also both are
at most $\lambda_1z$, where $\lambda_1=3^{13}/2^{20}>1$.
Thus $z_j\le z_0\lambda_1^j$.

A length-$L$ block code with $b$ ones determines one parameter
residue modulo $2^{19L+b}$. If the windows at $i<j$ are equal,
then $s_j-s_i$ is a multiple of this power of two. It is a
strictly positive integer. Therefore

$$
p2^{19L}\le p2^{19L+b}\le z_j-z_i
 <z_j\le z_0\lambda_1^j. \tag{1}
$$

This is where ordinary integrality enters. A 2-adic congruence without
a positive integer difference gives no lower bound.

Let $\gamma=\log_2\lambda_1$ and
$J_L=\lfloor(19L-\log_2(z_0/p))/\gamma\rfloor$.
If $J_L\ge0$, the windows starting at $0,\ldots,J_L$ are all
distinct: equality of two would contradict (1), including its
endpoint because the upper inequality is strict. Hence

$$
p_w(L)\ge J_L+1
 =\frac{19}{\gamma}L-O_{z_0}(1),\qquad
\liminf_{L\to\infty}\frac{p_w(L)}L
 \ge \frac{19}{13\log_2 3-20}.
$$

The constant is approximately $31.4302842461$; the exact logarithmic
expression, not its decimal approximation, is the bound.

## Excluded substitution completions

For the Thue--Morse substitution $\sigma(0)=01$, $\sigma(1)=10$,
the fixed point starts $011$. Applying $\sigma^k$ gives two equal
length-$L=2^k$ blocks beginning at $L$ and $2L$.

For the Fibonacci substitution $\sigma(0)=01$, $\sigma(1)=0$,
the fixed point starts $010$. Its two copies of $\sigma^k(0)$
have common length $L\to\infty$ and begin at zero and
$|\sigma^k(0)|+|\sigma^k(1)|\le2L$.

More generally, in a binary substitution fixed point, two of its
first three letters agree. If the substitution has constant length
$m\ge2$, their $k$th images give equal blocks of length $L=m^k$
with later starting position at most $2L$. In every case (1) would
imply

$$
p2^{19L}<z_0\lambda_1^{2L}
$$

for unbounded $L$. This is impossible because $2\gamma<19$.
A fixed finite prefix changes the right side only by a constant
factor. This proves the eventual versions as well.

Periodic codes are also impossible directly: every nonempty finite
composition has slope greater than one and positive intercept, so
its unique real fixed parameter is negative. A periodic itinerary
has a unique 2-adic initial parameter, since its increasingly long
binary cylinders shrink to one point; that fixed parameter is it.

## Evidence and limits

The shared
[exact replay](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index.md)
checks all 146 equal-window pairs in L9390's single paid
nineteen-block prefix against the actual integer parameters. It also
replays 128-block finite lifts of constant, alternating, Thue--Morse,
Fibonacci and binary-integer-concatenation codes, retaining their full
initial costs. These finite tests do not prove the asymptotic bound;
the argument above does.

No finite-state description of the coefficient bank bounds the
itinerary complexity. High-complexity positive completion remains
open. Negative rational fixed parameters and native ordinary cycles
do not have the strictly increasing positive differences used in (1).
