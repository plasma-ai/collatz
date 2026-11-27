---
name: theory/g0_cycles/L2077_varying_primitive_itinerary/_proof
desc: "Proof of L2077: A fixed difference denominator seven admits positive rational coupled words with unbounded primitive exponent length."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2077_varying_primitive_itinerary/_proof

***

The displayed numerator sequence obeys

$$r_{i+1}=\epsilon_i(3r_i-7)/2^{f_i}.$$

The recurring segment is $-5\mapsto-11\mapsto-5$ with exponents
$1,3$. The prefix is $1\mapsto-1\mapsto-5$ with exponents $2,1$.
The final three transitions are
$-5\mapsto-11\mapsto5\mapsto1$, with exponents $1,3,3$ and only
the middle edge reversed. Every indicated output is odd, so all
exponents are literal; all numerators are coprime to 7. The reduced
difference denominator is exactly 7.

The word has length $5+2n$ and total $10+4n$, so

$$D_n=2^{10+4n}-3^{5+2n}=1024\,16^n-243\,9^n>0.$$

The unsigned prefix $(2,1)$ acts as $(9x+7)/8$, the pair $(1,3)$ as
$(9x+5)/16$, and the suffix $(1,3,3)$ as $(27x+31)/128$.
The $n$-fold middle composition sends $x$ to

$$\frac{9^n x+(5/7)(16^n-9^n)}{16^n}.$$

Composing the prefix, this expression and the suffix gives multiplier
$243\,9^n/(1024\,16^n)$ and numerator

$$\rho_n=\frac{2816\,16^n+243\,9^n}{7}.$$

The numerator is integral: modulo 7, $16$ and $9$ are both 2, and
$2816+243$ is divisible by 7. Equivalently, it starts at $\rho_0=437$
and obeys $\rho_{n+1}=16\rho_n-243\,9^n$.

Moreover

$$7\rho_n+D_n=3840\,16^n.$$

Since $D_n$ is odd and prime to 3, a common prime divisor of
$D_n,\rho_n$ could only be 5. But $D_n\equiv1\pmod5$ for even
$n$ and $D_n\equiv2\pmod5$ for odd $n$. Hence
$\gcd(D_n,\rho_n)=1$ and the unsigned denominator is $q_n=D_n$.

The letter two occurs exactly once in $f_n$, so this word is primitive.
Its length is unbounded with $d=7$ fixed. The unsigned fixed point is
positive; the signed numerator bound gives $|v|<\bar x$ at every phase,
as in the elementary slot construction. Thus the positive rational
coupling is retained in this example, not only a formal signed word.

The reversal letter is three. Its eligible positive heights are
therefore $H=1,2$. Already $q_0=781>5$, and $q_n$ increases, so
the plus conductor condition fails at both heights. At $H=3$ the
minus conductor condition holds, but reversal eligibility fails.
This family refutes a denominator-only itinerary bound, not the
two-conductor unit-source target.
