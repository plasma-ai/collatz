---
name: theory/models_computation/pair_trace/L7797_common_conductor_exchange/_proof
desc: "Affine proof of the common-conductor rotation and its exact Fourier representation."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/models_computation/pair_trace/L7797_common_conductor_exchange/_proof

***

This proves the
[[theory/models_computation/pair_trace/L7797_common_conductor_exchange/_index|exchange statement]].
For $0<r<q$, $q$ a positive power of three, use

$$
 E(r,q)=((r+q\mathbf1_{r\ {\rm odd}})/2,q),\qquad
 O(r,q)=((3r+1+3q\mathbf1_{r\ {\rm even}})/2,3q).
$$

These give positive representatives strictly below their moduli.
The notation $EO$ applies $E$ first.

Let $Q=3q$. Reducing the two compositions modulo $Q$ gives

$$
 p\equiv(3r+2)/4,\qquad u\equiv(3r+1)/4\pmod Q.
$$

They are both nonzero, since the last odd branch produces a unit modulo
three and subsequent division by two preserves that property.

For a fixed suffix of length $t$ and odd count $v$, its affine numerator
has the form $3^v x+B_w$, divided by $2^t$ modulo $3^vQ$.
Thus its application to both exchanged states gives

$$
 p_w-u_w\equiv3^v2^{-(t+2)}\pmod{3^vQ}.
$$

Choose $d\equiv2^{-(t+2)}\pmod Q$, $1\le d<Q$.
The number $u_w+3^vd$ lies strictly between zero and twice the final
modulus. It cannot equal the final modulus, because that would give a
zero representative for $p_w$. Taking representatives therefore gives
exactly the wrap in the statement. In particular, the normalized rotation
$d/Q$ is independent of the suffix's odd count and order. Its endpoint
and wrap are not independent of them.

The difference is divisible by $3^v$, so the fine residues agree.
Moreover,

$$
 a\equiv 2^{-t}B_w\pmod{3^v}.                         \tag{1}
$$

Thus $a$ depends on the suffix alone. If $v>0$, the last odd branch
makes the terminal value a unit modulo three, and the remaining even
branches preserve that fact; hence $a\ne0$.

Write $u_w=3^vj+a$, $\epsilon=a/3^v$. The common final modulus has the
same logarithm on both sides. For
$f(r,q)=L(r/q)-\log q$, its difference is exactly

$$
 L_\epsilon(j+d)-L_\epsilon(j),\qquad
 L_\epsilon(j)=L((j+\epsilon)/Q),
$$

where the index of $L_\epsilon$ is reduced modulo $Q$. If $v>0$,
$0<\epsilon<1$, so all $Q$ entries are finite. If $v=0$ the suffix is
all even and $\epsilon=0$. Only the two actual nonzero endpoints are
evaluated; $L(0)$ is not defined.

For $v>0$ let $N(j)$ count the actual ordered pairs in a specified fiber.
Finite Fourier inversion with

$$
 \widehat N(\ell)=\sum_{j=0}^{Q-1}N(j)e^{-2\pi i\ell j/Q},
 \quad
 \widehat L_\epsilon(\ell)
   =\sum_{j=0}^{Q-1}L_\epsilon(j)e^{-2\pi i\ell j/Q}
$$

now gives

$$
 \sum_jN(j)[L_\epsilon(j+d)-L_\epsilon(j)]
 =\frac1Q\sum_{\ell=1}^{Q-1}
   \widehat N(-\ell)(e^{2\pi i\ell d/Q}-1)
   \widehat L_\epsilon(\ell).                        \tag{2}
$$

The zero mode vanishes algebraically. A constant multiplicity contributes
zero, so subtracting $\min_jN(j)$ complete coarse cycles is exact.
Equation (2) asserts no smallness for the residual multiplicity and uses
no absolute value before summation. The singular all-even term is
outside this complete-cycle operation and remains separately present.
