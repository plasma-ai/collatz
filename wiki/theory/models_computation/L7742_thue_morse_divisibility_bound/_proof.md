---
name: theory/models_computation/L7742_thue_morse_divisibility_bound/_proof
title: "Two-adic product bounds for a Thue-Morse block itinerary: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Two-adic product bounds for a Thue-Morse block itinerary: proof

***

This proves [[theory/models_computation/L7742_thue_morse_divisibility_bound/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

## An elementary product approximant

Let $t_i$ be the parity of the binary digit sum of $i$. Unique binary
expansions give the identity

\[
F(q)=\sum_{i\ge0}(-1)^{t_i}q^i
       =\prod_{j\ge0}(1-q^{2^j})
\]

in $\mathbb Q_2$, and separately in the real numbers. For $n=2^k$,
put $C_k(q)=\prod_{j<k}(1-q^{2^j})$. The exact identity
$F(q)=C_k(q)F(q^n)$ suggests

\[
Q_k=1-q^n,\qquad P_k=C_k(q)(1-2q^n).
\]

Since $F(z)=1-z-z^2+z^3-\cdots$, the series
$(1-z)F(z)-(1-2z)$ has leading term $2z^3$; later coefficients
are zero or $\pm2$. As $C_k(q)$ is a two-adic unit,

\[
v_2(Q_kF(q)-P_k)=1+3\beta n.
\]

The error is nonzero. The $q$-degrees of $Q_k$ and $P_k$ are $n$
and $2n-1$. Hence $v^{2n-1}$ clears both denominators. Their real
absolute values are at most one, since every factor of $C_k$ lies in
$(0,1)$ and $|1-2q^n|\le1$.

If the two-adic value were rational $f/t$ in lowest terms, $t$ would
be odd. The nonzero integer $v^{2n-1}(fQ_k-tP_k)$ would have valuation
$1+3\beta n$ and absolute value at most $v^{2n-1}(|f|+|t|)$.
The strict inequality $v^2<2^{3\beta}$ contradicts this for large $k$.
No external theorem about automatic sequences is a premise.

## Literal block code

The words $P=HJ$ and $Q=JH$ have the same $a=3^{28},d=2^{44}$
and distinct offsets $c_P=96984355239265$, $c_Q=87928940721505$.
Set $q=d/a$, $k_0=c_P/d$ and
$\Delta=(c_Q-c_P)/d\ne0$. Reversing the affine recurrence along
an infinite two-adically integral orbit with the prescribed code gives

\[
A_0=-\frac{qk_0}{1-q}-q\Delta T(q),\qquad
T(q)=\sum_{i\ge0}t_iq^i,\qquad
F(q)=\frac1{1-q}-2T(q).
\]

The reversed terminal term tends to zero since $v_2(q)>0$. A rational
$A_0$ would make $F(q)$ rational, contradicting the criterion
$3^{56}<2^{132}$. For any fixed shift, prepend the finite rational
affine inverse of its omitted prefix. This inverse is two-adically
integral: its denominator divides an odd power of three. The resulting
unshifted rational realizer would give the same contradiction. Positivity
of that artificial prefix is neither assumed nor needed.

## Effective clock with its cursor retained

For a proposed rational source put, in lowest terms,

\[
f/t=\frac1{1-q}
       +\frac{2(A_0+qk_0/(1-q))}{q\Delta},\qquad t>0.
\]

Here $v_2(q\Delta)=18$. Write $T_K=\sum_{i=0}^{K-1}t_iq^i$.
Reversing a finite legal prefix gives the exact identity

\[
A_0+\frac{qk_0}{1-q}+q\Delta T_K
 =q^K\left(A_K+\frac{qk_0}{1-q}\right).
\]

The parenthesized expression is two-adically integral. Multiplying
by $2/(q\Delta)$ and comparing with the infinite series shows that
the rational target agrees with $F(q)$ to valuation at least $44K-17$.
For $n=2^k$ and $K\ge3n+1$, this exceeds the approximant error
$1+132n$. Thus the integer $v^{2n-1}(fQ_k-tP_k)$ is nonzero and
has valuation $1+132n+v_2(t)$. Choose $n$ so that

\[
2^{1+132n+v_2(t)}>v^{2n-1}(|f|+t).
\]

Such a choice terminates by $v^2<2^{132}$ and excludes that finite
prefix. For a fixed shifted cursor, apply this bound after restoring
its omitted finite prefix. Simulating to the first failed guard gives
the exact remaining matching clock. On augmented states that advance
the same cursor and retain position inside the block, this clock drops
by one. It gives no payment for choosing a new cursor or a new code.

## Scope and controls

Exclusion of each fixed shift does not exclude the entire factor-language
closure: successively longer matches might use changing unbounded shifts.
A source-finite selector or an irrationality theorem for that entire
closure remains open. This is why no general factor-basin closure is
asserted here.

The signed ternary and positive quinary literal pairs also have unequal
offsets and satisfy $a^2<d^3$ (respectively $3^{56}<2^{132}$ and
$5^{56}<2^{132}$). Their copies of this nonperiodic code are excluded
without affecting their periodic literal cycles. No all-edge conclusion
can be inferred from this shared exclusion.
