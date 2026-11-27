---
name: theory/g0_cycles/L2355_even_repetition_joint_clock/_proof
desc: "Even repetition forces a joint exponent congruence that excludes the full three-free height denominator except at heights four and eight. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:55:02Z
---

# theory/g0_cycles/L2355_even_repetition_joint_clock/_proof

***

By the odd-reversal hypothesis the complete difference return has odd
sign, so for
$\beta=\gamma^k$ its actual denominator satisfies

$$
d\mid 2^{kb}+3^{kn}.
$$

For an ordinary forcing-one source it also divides $2^H-1$ and is
prime to six. Writing $k=2j$ gives

$$
4^{jb}=-9^{jn}\pmod d.
\tag{1}
$$

This implies $Q(d)$. Conversely $Q(d)$ means that some positive
integers $a,c$ satisfy $4^a=-9^c$; multiplying exponents by periods
removes any negative or zero representative. This converse is only
arithmetic and constructs no source.

Put $x=2^b3^{-n}$ modulo a prime $p\mid d$. Since $x^k=-1$, the
2-adic valuation of its order is $\nu_2(k)+1$. Thus
$p\equiv1\pmod {2^{\nu_2(k)+1}}$. As $p\le d<2^H$, this also
gives $\nu_2(k)\le H-2$.

## The full height denominator

Write $H=2^e u$ with $u$ odd. If $u>1$, then $2^u-1$ divides
$n_H=(2^H-1)/3^{\nu_3(2^H-1)}$, is prime to three and is $3$
modulo four. It has a prime factor $3$ modulo four. Equation (1)
would make minus one a square modulo that prime, a contradiction.

For $H$ a power of two at least 16, $n_H$ contains $5\cdot17\cdot257$.
That divisor fails $Q$. One direct proof uses the same exponents
in $4^a=-9^c$. Modulo 5, $a,c$ have opposite parity. Modulo 17,
where $2=3^{14}$ and $3$ has order 16, one has
$c=6a+4\pmod8$. Therefore $a$ is odd and $\nu_2(c)=1$.
Modulo 257, $2$ has order 16 and $3$ has order 256. Hence $4^a$
has order eight, whereas $-9^c$ has order 64, a contradiction.

The remaining nontrivial full denominators are $n_4=5$ and $n_8=85$.
The exponents $(a,c)=(1,2)$ work for both. Heights one and two give
$n_H=1$, outside the statement. This proves the classification without
a height enumeration.

## Four simultaneous dyadic clocks

For the four primes $p_i=2^{2^i}+1$, $1\le i\le4$, the orders are

|$p_i$|5|17|257|65537|
|---|---:|---:|---:|---:|
|$\operatorname{ord}_{p_i}(2)$|4|8|16|32|
|$\operatorname{ord}_{p_i}(3)$|4|16|256|65536|

Primality is checked by trial division; each displayed power-of-two
order is certified by the half-order power being minus one. Put
$a_i=i+1$, $t_i=2^i$, $B_0=\nu_2(a)$ and $N_0=\nu_2(c)$.
Comparing orders in $4^a=-9^c$ gives the necessary cases

$$
\begin{array}{ll}
 B_0<a_i-2:&N_0=B_0+t_i-a_i,\\
 B_0=a_i-2:&N_0\ge t_i-1,\\
 B_0\ge a_i-1:&N_0=t_i-2.
\end{array}
\tag{2}
$$

For $i<j$, compatibility requires $B_0=a_i-2$. Below this value the
two slopes $t_i-a_i$ and $t_j-a_j$ differ. Above it, the lower clock
requires $N_0=t_i-2$, strictly below every higher-clock option.
At equality the higher-clock value is at least $t_i-1$. Three clocks
would require both $B_0=a_i-2$ and $B_0=a_j-2$, which is impossible.
All six pairs do satisfy $Q$, as exact subgroup witnesses in the
evidence verify. No three can occur in the same $Q$-admissible divisor.

At power-of-two $H\ge32$ all four primes divide $n_H$. Thus an actual
$d$ omits at least two, so $n_H/d\ge5\cdot17=85$. Including the
three-part gives $(2^H-1)/d\ge255$. At $H=32$, the divisor
$d=257\cdot65537$ satisfies $Q$ and gives equality arithmetically.
This does not realize the complete source numerators.

For odd $H\ge3$, an omitted prime $3$ modulo four is at least seven,
since $2^H-1$ is prime to three. This gives $g\ge7$. The same omitted
prime at even $H$ with odd part greater than one, together with the
three-part, gives $g\ge21$. At $H=16$ the forbidden triple omits at
least five, giving $g\ge15$.

The guarded divisor $616318177$ still passes $Q$ and has order 37;
its complementary factor in $2^{37}-1$ is 223. The full denominator
$2^{31}-1$ fails $Q$. This restricts even-repetition sources only and
makes no contradictory transfer to a difference-only orbit.

For multiplier $p$ the necessary condition is instead
$-1\in\langle4,p^2\rangle$; the ternary arithmetic above cannot be
copied to $5x+1$. With odd forcing $f$, the actual denominator divides
$f(2^H-1)$ rather than necessarily $2^H-1$. Positivity and the ordinary
return are retained throughout the forcing-one consumer.
