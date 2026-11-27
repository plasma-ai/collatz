---
name: theory/models_computation/L9683_exceptional_native_order_criteria/_proof
title: "Proof of L9683"
desc: "Divisor equivalences, a quadratic descent for equal even parities, and the lower-conductor order bound."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Proof of L9683

***

Put $p=3^n$, $D=2^E-p>1$ and $b=\operatorname{ord}_D(2)$.
The modulus is odd. Since

$$
(2^E-1)-(p-1)=D,
$$

the assertions $b\mid E$, $D\mid 2^E-1$, $D\mid p-1$ and
$\gcd(2^E-1,p-1)=D$ are equivalent. Writing $p-1=kD$ gives
$(k+1)p-k2^E=1$. Here $k\geq1$, $v_2(k)=v_2(p-1)$, and
$p<2^E\leq2p-1$. Consequently $E$ is the least integer with $2^E>p$.

Suppose first that both $n,E$ are odd. Then $D\equiv5\pmod8$, so the
Jacobi symbol $(2/D)$ is $-1$. But $2^E\equiv1\pmod D$ with $E$ odd
makes $2$ a square modulo $D$: the square of $2^{(E+1)/2}$ is $2$.
A square coprime to an odd modulus has Jacobi symbol $1$, a contradiction.

If both are even, put $X=3^{n/2}$ and $Y=2^{E/2}$. Then

$$
(k+1)X^2-kY^2=1.
$$

There is no positive integral solution of this equation with $X$ odd and
$Y$ even. To see this, suppose $X>1$. The equation gives $Y>X$, and the map

$$
X'=(2k+1)X-2kY,\qquad
Y'=(2k+1)Y-2(k+1)X
$$

preserves the quadratic form and each coordinate's parity. It has
$0<X'<X$: the upper bound follows from $Y>X$, and positivity follows from

$$
(2k+1)^2X^2-4k^2Y^2=X^2+4k>0.
$$

The new $Y'$ cannot vanish, because that would give $(k+1)X'^2=1$.
Replace it by $|Y'|$ and descend. At $X=1$ the equation forces $Y=1$,
contradicting preservation of even $Y$. This excludes equal even parities
and proves that $n+E$ is odd in the first exceptional case.

For the second case put $E'=E-r$ and assume $D'=2^{E'}-p>0$.
Then

$$
D=2^rD'+(2^r-1)p>(2^r-1)p\geq p.
$$

In fact $D>2^{E-1}$. If $b\leq E$, then $D$ divides
$2^{E-b}-p$, a nonzero integer whose two positive terms are both less than
$D$. This is impossible. Thus $b>E$. Since $E<2E-r<2E$, divisibility
$b\mid 2E-r$ is equivalent to equality $b=2E-r$.

Multiplication by the unit $2^r$ modulo $D$, followed by $2^E\equiv p$,
gives

$$
D\mid 2^{2E-r}-1
\quad\Longleftrightarrow\quad D\mid p^2-2^r.
$$

Also $0<2^r<D$, so the latter is exactly the stated least-residue test.
Since $r<E<2n$, we have $2^r<4^n<9^n=p^2$. Therefore
$(p^2-2^r)/D$ is positive, and it is odd because its numerator and
denominator are odd. If $r$ is odd, $b=2E-r$ is odd. Odd $n$ would again
give $D\equiv5\pmod8$ and contradict the Jacobi symbol. Thus $n$ is even.

These arguments classify the two divisibility conditions exactly, but do not
prove that their allowed parameter sets are empty. They also contain no word
decoding or ordinary-source closure argument.
