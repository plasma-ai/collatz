---
name: theory/g0_cycles/L903_inverse_word_entropy_concentration/_proof
desc: |
  A first-arrival series at the negative fixed point has an explicit
  exponential tail. Exact ternary matching transfers its whole word
  law and exponential deficit moment to positive integer roots.
tags: []
sources: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L903_inverse_word_entropy_concentration/_proof

***

Use the parameters in
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]].
The case `m=0` is the empty word. All sums below are nonnegative.

## The complete negative law

Changing the sign of a negative odd integer gives the positive map

\[
 U_-(z)=\frac{3z-1}{2^{v_2(3z-1)}}\qquad(z\ge1\text{ odd}).
\]

It fixes one with exponent one. A starting integer has a unique
forward path, so it supplies at most one inverse word of a given
length ending at one. If it first reaches one after `t` steps,
write `A_t` for the sum of its exponents and put

\[
 g_0(b)=1,\qquad
 g_t(b)=\sum_{\tau_-(z)=t} b^{A_t-t}\quad(t\ge1).
\]

Here `tau_-(z)` is the first hitting time of one; an integer that
never hits one contributes nothing. Every point before that first
hit is at least three. With `z_i=U_-^i(z)`, telescoping gives

\[
 b^{A_t-t}
 =\left(\frac23\right)^{\sigma t}z^{-\sigma}
    \prod_{i<t}\left(\frac{3z_i}{3z_i-1}\right)^\sigma
 \le \rho^t z^{-\sigma}.                              \tag{1}
\]

The inequality uses `3z_i/(3z_i-1)<=9/8` and
`(2/3)(9/8)=3/4`. In particular

\[
 0\le g_t(b)\le
 \rho^t\sum_{z\ge3\ {\rm odd}}z^{-\sigma}
 \le\frac{\rho^t}{2(\sigma-1)}.                       \tag{2}
\]

The last inequality follows by integrating the decreasing function
`x^(-sigma)` over successive intervals of length two starting at one.
No assertion about other orbits or cycles of `U_-` is used.

After its first hit, a path stays at one and adds exponent one at
each step. Consequently the complete unnormalized word sum at the
negative root `-1`, after cancelling the common factor `(3p)^m`, is

\[
 B_m(b)=\sum_{t=0}^m g_t(b),\qquad
 1\le B_m(b)\le B(b),\qquad
 B_m(b)-B_t(b)\le
 \frac{\rho^{t+1}}{2(\sigma-1)(1-\rho)}.               \tag{3}
\]

The forward loops at one are the initial inverse exponents equal
to one. Thus the mass of the event with its first `m-t` inverse
exponents equal to one is exactly `B_t(b)/B_m(b)`. Equation (3)
proves the claimed lower bound.

## Transfer to positive integer addresses

Take `n>0` odd with `n=-1 mod 3^m`. An integer inverse branch
from a positive odd input remains positive and odd. For any common
prefix of `j` inverse exponents, the formal outputs starting at
`n` and at `-1` differ by

\[
 \frac{2^{a_1+\cdots+a_j}(n+1)}{3^j}.                 \tag{4}
\]

For `j<=m` this is an even integer. At every step the two inputs
therefore pass the same divisibility-by-three test, and their
outputs have the same parity. By induction a length-`m` exponent
word is admissible at one root if and only if it is admissible at
the other. Their word weights coincide. This is equality of the
entire countable word laws, not merely equality of a few moments.
It transfers (3) to the positive domain, retaining all exponents.

## Exponential moment and entropy

The normalized probability of a word is `b^D/B_m(b)`, where
`D=sum a_i-m>=0`. Hence for `b<b'<1/2`, exactly

\[
 \mathbb E_{\Pi_{m,n,b}}(b'/b)^D
   =\frac{B_m(b')}{B_m(b)}\le B(b').                  \tag{5}
\]

This finite exponential moment implies a finite first moment, and
Jensen's inequality yields
`E D<=log B(b')/log(b'/b)`. The entropy is therefore

\[
 H(\Pi_{m,n,b})
 =\log B_m(b)+\log(1/b)\,\mathbb E D
 \le \log B(b)+
       \frac{\log(1/b)\log B(b')}{\log(b'/b)}.         \tag{6}
\]

These constants depend only on `b,b'`. For example `b=1/4`
gives `sigma=2`, `rho=9/16` and `B(b)=23/14`; taking
`b'=1/3` gives `B(b')<4`, since `log_2 3>3/2`.

For a fixed `k`, put `t=m-k` in (3). Its error tends to zero.
Thus every fixed initial block concentrates on the all-one word,
while (6) bounds the entropy of the whole word independently of
its length. This rules out a positive entropy rate uniform over
the stated positive roots. The change of root with `m` is essential
to this conclusion's scope.
