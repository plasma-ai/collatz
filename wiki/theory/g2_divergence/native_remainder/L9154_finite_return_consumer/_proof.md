---
name: theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_proof
title: Proof of the finite native-return consumer
desc: A zero endpoint closes the observed runs, its height bounds the unobserved tail, and positive forcing converts repeated product gains to actual divergence.
tags: []
sources: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T15:40:00Z
---

# Proof of the finite native-return consumer

Write letter 1 for the even shifted branch and letter 0 for the odd
shifted branch. For an ordinary integer $z\ge2$, the following one-run
has length exactly $v_2(z)$. The orbit remains in the integers at least
two. Fix a qualifying window and translate its starting time to zero.

## Observed runs

Take $0\le h<N$ and put $q=\lfloor h/7\rfloor$. Its one-run has length
$d=v_2(Z(a+h))$ and ends by time $N$, because the endpoint is odd.
If the run contains $m$ complete aligned seven-letter blocks, then
$d\le7m+12$. When $m>0$, their first block index $l$ satisfies
$l\le q+1$. Set $K(k)=5k-O(a,a+7k)$. All the complete blocks lie
in the window, so both $l$ and $l+m$ are covered by its count bounds.
Seven ones decrease $K$ by two, giving

$$
2m=K(l)-K(l+m)\le\frac43(q+1)+c+b.
$$

Since $h\ge7q$,

$$
3d-2h
\le21m+36-14q
\le50+\frac{21}{2}(b+c)
\le C.
$$

If $m=0$, the bound $d\le12$ gives the same conclusion directly.
This proof uses no count information after time $N$.

## Unobserved tail

For every ordinary state $z\ge2$,
$2^{v_2(z)}\le z$ and $S(z)\le3z/2$. For $h=N+s$, therefore,

$$
2^{3v_2(Z(a+N+s))-2(N+s)}
\le Z(a+N)^3\,2^{-2N}\left(\frac{27}{32}\right)^s
\le2^C.
$$

The strict inequality $27<32$ proves both the desired future bound and
that the supremum defining $D$ is finite and attained. Combined with
the observed-run estimate, this yields $D(a)\le C$. This is the same
elementary cutoff appearing in L1013, re-derived here.

## Growth and pd transport

Every zero branch has nonnegative forcing. Thus the literal product
condition gives

$$
Z(a+N)\ge\frac{3^{O(a,a+N)}}{2^N}Z(a)\ge2Z(a).
$$

An infinite consecutive chain has endpoint values at least
$2^j Z(t_0)$, so the orbit is unbounded. A repeated state would make
its entire future periodic and bounded. Hence this deterministic orbit
has no repeated state; each finite set is visited only finitely often.
This is divergence to infinity, with no upper bound on the return lengths.

The finite envelope satisfies

$$
D(t)=\max\bigl(3v_2(Z(t)),D(t+1)-2\bigr).
$$

At a non-pd time $D(t+1)=D(t)+2$. At a pd time with positive depth,
the next depth is one smaller, so $D(t+1)\ge D(t)-3$; for depth zero
the latter inequality is automatic. Cofinal times with $D\le C$
therefore supply cofinal pd times with $D\le C+3$: each downward
crossing from above $C$ has such a pd predecessor. If these crossings
are not cofinal, the cofinal bounds make $D$ eventually bounded by $C$,
and the increase by two at non-pd times forces cofinal pd times.
Their depths are at most $\lfloor(C+3)/3\rfloor$.

## Necessary hypotheses and controls

Dropping the odd-endpoint condition is false. For
$R=2^{17}$, $N=6$, $b=c=0$, $C=50$, there is no complete seven-step
prefix to test, the product is $3^6/2^6>2$, and
$Z(6)=3^6 2^{11}$ satisfies $Z(6)^3\le2^{12+50}$.
But $D(0)\ge51>C$: the initial one-run crosses the even endpoint.
Dropping the gain condition permits the shifted cycle $3,2,3$ to
supply infinitely many otherwise qualifying length-two windows.

For shifted $3x-1$, the cycle $9,4,6,9$ repeatedly supplies length-21
windows with odd endpoint, $b=c=0$, and product
$3^{14}/2^{21}>2$. Its negative forcing invalidates the value-gain
step. For shifted $5x+1$, the corresponding unseen-tail base is
$125/32>1$, so the stated cutoff does not bound the complete future.
Neither control is excluded by formal growth alone.

All selected windows belong to the same original integer. A sequence of
unrelated finite parity cylinders does not satisfy the theorem's
infinite-chain hypothesis.
