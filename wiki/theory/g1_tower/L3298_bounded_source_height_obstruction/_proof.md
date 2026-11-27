---
name: theory/g1_tower/L3298_bounded_source_height_obstruction/_proof
desc: |
  An exact integer carry gives the bank, nonperiodicity, and the necessary coefficient price.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/g1_tower/L3298_bounded_source_height_obstruction/_proof

***

The recurrence produces positive integers $y_n$ and bits $c_n$. Induction
gives

$$
3^n\left(3+\sum_{i=0}^n c_i(2/3)^i\right)=2^{n+1}y_n.
$$

The right side tends to zero in $\mathbb Q_2$, so $\Phi(2/3)=-3$.

If the bits were eventually periodic with period $\ell$, one residue
subsequence would satisfy $y_{n+\ell}=(3/2)^\ell y_n+b$, with fixed
rational $b$. Subtract the rational fixed point. The difference is a
constant rational multiple of $(3/2)^{\ell k}$. A nonzero such multiple
has 2-adic valuation tending to minus infinity, impossible for integers
minus a fixed rational. The multiple cannot be zero, since
$y_n\ge(3/2)y_{n-1}$. Thus the bits are not eventually periodic.
Coefficients of a rational power series over a finite field are eventually
periodic: its eventual fixed linear recurrence is a map of a finite state
space. The reduction of this series modulo three is therefore nonrational.

Put $a=3^D A(2/3)$ and $b=3^D B(2/3)$. Contact of order $L$ implies
$a+3b\in2^L\mathbb Z_2$, since the remaining coefficients of $B\Phi-A$
are integral. This is an ordinary integer. It is nonzero because
$a\equiv2^D A_D\not\equiv0\pmod3$. Hence $|a+3b|\ge2^L$.

For $N_D(P)=\sum_{i=0}^D |P_i|2^i3^{D-i}$, nonnegative coefficients
and $\Phi_\infty(2/3)\le3$ give
$N_D(A)\le3N_D(B)$. Thus

$$
2^L\le |a+3b|\le N_D(A)+3N_D(B)
\le6N_D(B)\le6\,3^D\|B\|_1.
$$

This proves the bound. It uses the one positive integer bank $M=1$;
independent finite realizers are not substituted for a fixed seed.
Finite tests in the shared evidence check every constructed row at that
same bank, including exact-root rows. They do not prove nonperiodicity
or the quantified inequality, which are established above.
