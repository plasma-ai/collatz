---
name: theory/g1_tower/L8896_adaptive_prime_quadratic_image/_proof
title: "Proof: A paid variable-prime quadratic image certificate"
desc: "Three independent quadratic images produce one image with no integer root using an explicitly bounded prime and paid integer coefficients."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: A paid variable-prime quadratic image certificate

***

First prove the prime bound. Put $\ell_n=\operatorname{lcm}(1,\ldots,n)$.
For every $0\le k\le n$, the factorial valuation formula for
$\binom nk$ is a sum of terms zero or one, with at most
$\lfloor\log_p n\rfloor$ terms at the prime $p$. Thus every
$\binom nk$ divides $\ell_n$, and

$$
 \ell_n\ge\max_k\binom nk\ge\frac{2^n}{n+1}.
$$

If every prime at most $n$ divided $2\Delta$, then
$\ell_n$ would divide $(2|\Delta|)^{\lfloor\log_2 n\rfloor}$.
The binary length $B$ would give

$$
 n-\log_2(n+1)\le\log_2\ell_n\le B\log_2 n.
$$

This is impossible for $n=4(B+2)^2$. Explicitly, set $t=B+2$;
then $t\ge4$, $\log_2 t\le t-1$, and

$$
 B\log_2 n+\log_2(n+1)
 \le (2t-1)+(2t-2)\log_2 t
 \le 2t^2-2t+1<4t^2=n.
$$

Some prime $p\le n$ therefore avoids $2\Delta$; it is odd and
does not divide $\Delta$.

Over $\mathbb F_p$ the three image vectors form a basis. Choose a
quadratic nonresidue $a$ and solve for a linear combination with
coefficient vector $(-a,0,1)$. Represent its three scalars by balanced
integers $|c_i|\le(p-1)/2<p/2$. The resulting integer polynomial
$V$ reduces to $Z^2-a$, which has no root in $\mathbb F_p$.
An integer root of $V$ would reduce to such a root, so none exists.

Taking the same integer combination of the $P_i$ preserves every
formal contact equation. The weighted absolute-coefficient norm
satisfies the triangle inequality, yielding the claimed cost bound.
No rational section or unpaid denominator is introduced.

Every coordinate of $v_i$ has absolute value at most $W_i$. The
six determinant terms give $|\Delta|\le6W_1W_2W_3$.
If each $W_i\le2^{CL}$ for a fixed $C$, then $B=O(L)$,
$p=O(L^2)$ and the additional logarithmic cost is $O(\log L)$.

If the original bank is $f(2/3)=-x_0$ for an integer $x_0$,
the constructed $V(-x_0)$ is a nonzero integer divisible by
$2^{N+1}$, with

$$
 |V(-x_0)|\le\max(1,|x_0|)^2W(P).
$$

A strict opposite inequality would exclude that bank. This is a
conditional consumer: it does not produce the three cheap independent
inputs. Indeed three sufficiently cheap independent images already
have no common integer root. The extra conclusion here is a single
explicitly root-free polynomial and the exact price of prescribing it.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
