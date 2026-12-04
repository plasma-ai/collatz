---
name: research/spine_potential/ge_bin_source_forms/dictionary
title: "Literal blocks, ordinary sources and controls"
desc: "A self-contained normalization to the restricted ceiling map, its real and binary identities, and the controls that retain integrality."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Literal blocks, ordinary sources and controls

Put $p=243$, $q=128$, $R=p-q=115$, $\rho=p/q$, and $\sigma=q/p$.
The shortcut map is $T(x)=x/2$ on even integers and $(3x+1)/2$ on odd
integers. Literal composition gives
$$
1101110:\quad qx'=px+287,\qquad
1110110:\quad qx'=px+251.
$$
Both images are 4 modulo 9. If another allowed block follows, its initial
11 forces the image to be 3 modulo 4. Thus after one complete block in
an infinite word, $x=36u+31$ for an integer $u\ge0$. Direct substitution
and the parity guards give
$$
\begin{array}{c|c|c}
u\bmod128&\epsilon&\text{block}\\\hline
18&0&1110110\\
87&1&1101110
\end{array}
\qquad u'=\left\lceil\frac{243u}{128}\right\rceil.
$$
For example the additive numerators in $128u'=243u+b$ are 106 and
107, respectively; they are precisely the ceiling remainders on the
two displayed residues. Conversely these residues give the literal
blocks, not just their affine endpoints.

Set $y=115u+106$. Then
$$qy'=py+R\epsilon,\qquad y\equiv106\pmod R,$$
and the legal residues of $y$ modulo $q$ are 0 and $-1$ for digits 0
and 1. Since $0<R<q$, this is $y'=\lceil py/q\rceil$ on those residues.
The coset is preserved because $p\equiv q\pmod R$ and $q$ is a unit
modulo $R$. A positive integer in that coset has $u\ge0$. Thus an
infinite survivor produces a positive shortcut orbit with the required
block word, and every required infinite shortcut orbit has such a tail.

## Finite and infinite identities

For a literal word of length $N$, let
$$A_N=\sum_{j=0}^{N-1}\epsilon_jp^{N-1-j}q^j.$$
Iteration gives
$$q^Ny_N=p^Ny_0+RA_N.$$
Every finite binary word has a unique initial residue modulo $q^N$;
the Chinese remainder theorem then gives a unique least positive
representative in coset 106 modulo $R$. This finite realization fact
is not an infinite positive survivor theorem.

For one infinite ordinary integer survivor,
$$
C=\lim_{N\to\infty}\rho^{-N}y_N
 =y_0+\frac Rp\sum_{j\ge0}\epsilon_j\sigma^j,
\qquad
\phi_n=C\rho^n-y_n=\frac Rp\sum_{j\ge0}\epsilon_{n+j}\sigma^j.
$$
The errors lie in $[0,1]$. The same integer states give the binary-adic
identity
$$y_n=-\frac Rp\sum_{j\ge0}\epsilon_{n+j}\sigma^j\quad\text{in }\mathbb Z_2.$$
Indeed $q^N y_{n+N}/p^N\to0$ in $\mathbb Z_2$, because each state is an
ordinary integer. A real seed or arbitrary rational with unbounded
binary denominators would not justify this limit.

If the word is eventually periodic, its binary-adic series is a rational
number, equal to the real sum of the same geometric expressions. Its
negative belongs to $[-1,0]$; all inverse branches
$z\mapsto(qz-R\epsilon)/p$ preserve that interval. Hence an ordinary
integer source outside $\{0,-1\}$ has an aperiodic word. In particular,
for a positive survivor, $y_0<C<y_0+1$ and $0<\phi_n<1$ at every index.
The two constant controls are exactly $y=0$ and $y=-1$, with $C=0$.
Reflection $y\mapsto-1-y$, $\epsilon\mapsto1-\epsilon$ preserves the
recurrence.

## Controls that distinguish the source assumption

A periodic rational control even lies in the source coset. The period-13
word 1000001000000 has fixed point
$$
-\frac{43296677050392327348251915697}
       {89552831137382319073249991473}.
$$
It lies in $(-1,0)$, its denominator is coprime to 115, and its residue
modulo 115 is 106. In general, for a period-$k$ word with weight $w$
and $\gcd(k,R)=1$, the rational fixed point has residue $-w/k$ modulo
$R$: divide $p^k-q^k$ by $R$, reduce to $kq^{k-1}$, and reduce $A_k$
to $wq^{k-1}$. Here $-2/13=106$ modulo 115. Summing any fitted residual
over all 13 phases gives $2P(1)=0$. Thus a form fitting a full period
cannot escape by its coefficient sum. Neither the coset nor an arbitrary
formal digit word can replace positivity and ordinary integrality.

For the $3x-1$ blocks, the normalized recurrence has $-R\epsilon$ and
coset 9 modulo 115. Negation transports it to the plus recurrence on
coset 106. The constant positive control $y=1$ lies outside coset 9.
The finite valuation certificate survives the sign change, but the
plus-sign positivity identity $ay+RQ(S)\epsilon>0$ does not.

For $5x+1$, literal block composition gives additive numerators 1187
and 1087, $p=3125$, $q=128$ and $R=2997$. Images are 4 modulo 25;
the next initial 11 forces 1 modulo 4. Thus write $x=100u+29$,
obtaining $128u'=3125u+880+\epsilon$. With $y=2997u+880$ this is
$128y'=3125y+2997\epsilon$ on coset 880 modulo 2997. Its legal map on
residues 0 and $-1$ is $\lceil3125y/128\rceil+23\epsilon$, not the
uncorrected ceiling map. The linear algebra and congruence certificate
still apply, while the real price per degree is $\log_2(3125/128)$
instead of $\log_2(243/128)$. None of the retained identities claims
to exclude all $5x+1$ orbits.

All finite tests keep their full initial integer and its coset. A new
least positive realizer at each length is only a test input; it is never
identified with the single source required by GE_bin.
