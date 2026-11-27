---
name: theory/g2_divergence/pole_excursions/L4632_ternary_unit_reset_obstruction/_proof
title: "Ternary units forbid the exact positive-exponent free reset: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Ternary units forbid the exact positive-exponent free reset: proof

***

For an ordinary output, an odd step has image 2 modulo three; an even step preserves being a ternary unit. The original $A$ companion is already a unit because $m=-17+9v$. At positive $J$,

$$C=206y-3^J(x+1)\equiv206y\not\equiv0\pmod3.$$

With input bit $e$ and output bit $f$, the four exact updates are

| e | f | J' | C' |
|---|---|---|---|
| 1 | 0 | J-1 | C/2 |
| 1 | 1 | J | (3C+206)/2 |
| 0 | 0 | J | (C-3^J)/2 |
| 0 | 1 | J+1 | (3C+206-3^(J+1))/2 |

Here $e=1-(C\bmod2)$ for $J\ge0$. Iterating the first row proves the valuation bound. The table evolves the same pair and does not select its future bits.

For the local construction choose a positive $v$ with $206v\equiv1\pmod{3^J}$ and set

$$x=2^J\frac{206v-1}{3^J}-1,\qquad y=2^Jv.$$

For sufficiently large $v$ these are positive integers with $C=2^J$. Their paired word is literally $1^J/0^J$, ending at $x'=206v-2,y'=v,J'=0,C'=1$ and pole $-208$. If $v$ is even, one more $0/0$ step gives zero root $-1$ at exponent zero.

The order of two modulo $3^J$ is $2\cdot3^{J-1}$: induction gives $v_3(4^{3^r}-1)=r+1$. Choose arbitrarily large $M$ in the exponent class $206\,2^M\equiv1\pmod{3^J}$ and put $v=2^M$. The initial output is $2^{J+M}$ and has full depth zero. The initial input depth is exactly $J$. For $J\ge5$ the local output exceeds the local input, so this is not a smaller original companion construction.

The mixed residual identity uses the odd fixed point $-1$ of $3x+1$. With the same residual and exponent convention, $3x-1$ gives $C'=C/2+3^{J-1}$ and $5x+1$ gives $C'=C/2-3^{J-1}x$. Both errors are nonzero on the stated positive pairs. Transporting to a different center gives a different local problem.

The evidence replays local exponents $1,2,5,12,22,40,80$, and power-of-two specializations $J=1,\ldots,6$. Its exhaustive search through length 18 from $(22,-10)$ excludes only endpoints with positive $J'$, $v_2(C)\ge J'$ and odd part of absolute value at most 103 within that length. The length-47 construction of L4636 lies outside this finite exclusion.
