---
name: theory/g0_cycles/L10320_three_ascent_occupancy_region/_proof
desc: The two positive integer run starts give exact source ceilings and the stated logarithmic region.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# theory/g0_cycles/L10320_three_ascent_occupancy_region/_proof

***

**Verification record.** Author-recorded proof only; no independent review.

Let $v=v_0$. The least ordinary source of $1^a,e,1^b,f,1^c$ is
$n=2^{a+1}v-1$. This follows by composing the affine rows and requiring
the endpoint to be odd; the resulting congruence is $3^{a+b+2}v+C=0$
modulo $M$. Its odd positive representative produces all the required
exact exponents. Write $v'$ for the positive odd cofactor of the next
ascent start and $w$ for the positive integer cofactor after the final
ascent. The literal unit equations give

$$
3^{a+1}v+2^{e-1}-1=2^{b+e}v',\qquad
3^{b+1}v'+2^{f-1}-1=2^{c+f}w. \tag{1}
$$

The run starts
$y'=(3^{a+1}v-1)/2^{e-1}$ and
$y''=(3^{b+1}v'-1)/2^{f-1}$ are positive integers congruent to
$-1$ modulo $2^{b+1}$ and $2^{c+1}$, respectively. Hence
$y'\ge2^{b+1}-1\ge2^b$ and $y''\ge2^{c+1}-1\ge2^c$.
In particular, the exact source ceilings are

$$
v\ge\max(1,V_2,V_3),\quad
V_2=\left\lceil\frac{2^{e-1}(2^{b+1}-1)+1}{3^{a+1}}\right\rceil,
$$

$$
V'=\max\left(1,\left\lceil\frac{2^{f-1}(2^{c+1}-1)+1}{3^{b+1}}\right\rceil\right),
\qquad
V_3=\left\lceil\frac{2^{b+e}V'-2^{e-1}+1}{3^{a+1}}\right\rceil.
$$

Set $L=\log_2 3$, $\lambda=L-1$ and $d=b+c-2a$. The first run
start gives

$$
2\log_2v>2b+2e-2-2(a+1)L.
$$

Subtracting $\lambda d$ and using $e\ge2$ gives a lower bound
$(2-\lambda)b-\lambda c-2a-2L+2$. The first stated condition
therefore proves the result.

For the second, $3^{b+1}v'>2^{c+f-1}$. Since $b,v'\ge1$,
the first equation of (1) gives
$3^{a+1}v>(3/4)2^{b+e}v'$. Consequently

$$
\log_2v>b+c+e+f-3-(a+b+1)L.
$$

Subtracting $\lambda d$ from twice this inequality and using
$e+f\ge4$ gives the lower bound
$(2-\lambda)c-3\lambda b-2a-2L+2$. This proves the second case.

The literal positive integer hypothesis supplies the lower representatives
at both run starts. Rational elements in the same 2-adic classes need not
obey these bounds. The constants in (1) use multiplier three and offset
positive one; changing the sign or the unit changes those equations.
