---
name: theory/g0_cycles/L2010_positive_arc_bound/_proof
desc: "Clear powers of two on an unchanged arc and use a nonzero ordinary numerator difference."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2010_positive_arc_bound/_proof

***

Rotate both words to begin just after a differing position and end the
chosen arc at the next differing position. Their first $L$ numerator
terms coincide, since the exponent at the arc's last position first
enters the following term. Divisibility by $N$ is preserved by rotation:
the recurrence multiplies by three, adds $D$, and divides by a power
of two, all of which preserve divisibility modulo $N$.

Let $E_i$ be the rotated prefix totals of $\alpha$ and $s_i$ the
prefix differences. The range of the $s_i$ is unchanged by rotation
and contains zero. Set
$\mu=\max(0,-\min_{i\ge L}s_i)$. Then

$$
X=2^\mu\frac{\rho(\beta)-\rho(\alpha)}{2^S}
=\sum_{i=L}^{t-1}(2^{\mu+s_i}-2^\mu)
  3^{t-1-i}2^{E_i-S}
$$

is an ordinary integer divisible by $N$. Each exponent $\mu+s_i$
and $\mu$ lies between zero and $\mathrm{Rng}$. Consequently

$$
|X|<2^{\mathrm{Rng}+1}\rho(v).                              \tag{1}
$$

Moreover $X\ne0$. The positive numerator determines each prefix
exponent successively: subtract its first odd summand, take the exact
two-adic valuation, divide out that power, and repeat. Its last letter
is determined by the specified total. Thus different positive words
of fixed length and total have different numerators. Since $X$ is a
nonzero multiple of $N$, (1) gives the first bound.

For any positive word of length $n$ and total $b$, its $i$th prefix
is at most $b-n+i$. Therefore

$$
\rho(v)\le2^{b-n}\sum_{i=0}^{n-1}3^{n-1-i}2^i
=2^{b-n}(3^n-2^n)<3^n2^{b-n}.
$$

Here $n=t-L>0$, since distinct same-total positive words differ at
at least two positions. This proves the second bound.

For signed words with odd reversal parity, mark the union of letter
and flag changes. Their fixed-point denominator is $M=2^a+3^t$;
the signed recurrence therefore preserves divisibility by a common
divisor of $M$ and both signed numerators under rotation. The
first $L$ signed summands again coincide after resetting the initial
sign to positive. Clearing powers of two and using absolute values
gives the same estimate. The remaining required input is $X\ne0$.
With flags fixed, successive valuations recover the letters as above.
With letters fixed, the first differing sign contributes twice an
odd monomial whose two-adic valuation is strictly smaller than every
later differing term. Thus cancellation is impossible in either
special case. Joint changes need not satisfy this input.

For example, relocate $c>0$ divisions between two positions with
the flags fixed. If both sources at height $H$ satisfy the
forcing-one difference condition, take
$N=M/\gcd(M,2^H-1)>2^{a-H}$ and multiply the two arc inequalities.
Since the lengths sum to $t$, totals to $a$, and $\mathrm{Rng}=c$,

$$
2^{2a-2H}<2^{2c+2}3^t2^{a-t}<2^{2c+2+2a-t},
$$

where the last comparison uses $D>0$. Thus $t<2(H+c+1)$.
Changing only two flags similarly gives $t<2(H+1)$.
These exclude those particular integral-to-integral operations,
not the original source or all changes of its sum loop.
