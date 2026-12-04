---
name: theory/g1_tower/L8490_order_free_smooth_sum_loss/_proof
desc: Distinct smooth summands can express a difference of powers with unbounded binary exponent per summand.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8490_order_free_smooth_sum_loss/_proof

***

Fix $q\in\{3,5\}$ and $0<\epsilon<1/2$. Irrationality of
$\alpha=\log_2q$ follows from unique factorization. There are positive
integers $p,v$ such that
$$
0<\theta=v\alpha-p,\qquad 2^\theta\le\frac1{1-\epsilon}.
$$
For completeness, pigeonholing fractional parts of multiples of $\alpha$
gives arbitrarily small nonzero signed differences $v\alpha-p$ with
$v>0$. If a difference is negative, write it as $-\delta$ and multiply
by $k=\lfloor1/\delta\rfloor$. Its fractional part is
$1-k\delta\in(0,\delta)$; irrationality excludes equality at the endpoints.
This supplies a positive difference as small as needed, with positive
$p,v$ after taking the approximation sufficiently small.

Set $J=\lceil1/\theta\rceil+1$ and $L=pJ+1$. For an integer
$n\ge2^L$, put $a=\lfloor\log_2n\rfloor$. The integers
$$
y_k=2^{a-kp}q^{kv},\qquad 0\le k\le J,
$$
are smooth and have logarithms $a+k\theta$. The binary exponents
are nonnegative. The sequence starts at or below $n$ and ends above it.
The largest $y_k\le n$ therefore satisfies
$$
y_k>2^{-\theta}n\ge(1-\epsilon)n.
$$
In particular a largest smooth number not exceeding $n$ also does.

Starting with any positive integer $n$, repeatedly subtract a largest
smooth number while the remainder is at least $2^L$. Each new remainder
is less than $\epsilon$ times its predecessor. Each selected summand
is greater than the entire remaining tail, since $\epsilon<1/2$.
Finish the residual, which is less than $2^L$, using its binary expansion.
The resulting positive summands are pairwise distinct; at most $L$ of
them come from the binary finish. For $n=2^N-q>0$ the total number obeys
$$
t\le\frac{N}{\log_2(1/\epsilon)}+L+1.                 \tag{1}
$$
Indeed, after more than $N/\log_2(1/\epsilon)$ greedy steps a positive
integer remainder would be less than one. This bounds the number of such
steps without requiring a sharp stopping-time estimate.

Choose $\epsilon$ with $\log_2(1/\epsilon)>2A$, and then $N$ large
enough that $N>2A(L+1)$ and $2^N>q$. Equation (1) gives $N/t>A$.
Since $A$ is arbitrary this proves the asserted unboundedness, with the
second power exponent fixed at one.

The signed relation has one positive term $2^N$ and all other terms
negative. No nonempty proper subsum can vanish: a subset omitting $2^N$
is negative, and a proper subset containing it leaves at least one
positive magnitude out of the full negative sum. Its terms have gcd one
because they include $2^N$ and $q$. Every outside-smooth part is one.
Here $H=2^N$ and the number of signed terms is $t+2$. For fixed
$0<\delta<1,c>0$,
$$
\log_2\bigl(H^{1-\delta}c^{t+2}\bigr)
=(1-\delta)N+(t+2)\log_2c
$$
tends to $+\infty$ along a sequence with $N/t\to\infty$.
Thus the proposed bound eventually demands $1>1$.

## Exact obstruction

This refutes the stated order-free product-versus-height inequality with
an exponential cost in the number of terms. Generalized-cycle closure
has additional ordered antichain weights. No part of this proof shows
that these smooth decompositions have those weights, or excludes a bound
using their order. The construction works for both $q=3$ and $q=5$ and
uses no actual-orbit information.
