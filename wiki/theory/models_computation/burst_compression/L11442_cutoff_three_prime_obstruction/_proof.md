---
name: theory/models_computation/burst_compression/L11442_cutoff_three_prime_obstruction/_proof
title: Proof of L11442
desc: "Exact argument and limitations for a long-order prime at cutoff three."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11442

***

The complete scalar gluing step uses [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433]]; the finite arithmetic and specified vectors are checked below.

The bits are indexed by $h=-7,\ldots,1$. At $c=3$ the native
exponent matrix is

$$U=\begin{pmatrix}2&5&8&13&19&25\\1&2&5&8&13&19\\
0&1&2&5&8&13\\0&0&1&2&5&8\end{pmatrix},\qquad A(Y)=(Y^{U_{ik}}).$$

The cutoff-two pair is forbidden, whereas cutoff three is strict.
Modulo 13, $8/9=11$ has multiplicative order 12 and $A(11)$ has
rank three. Enumeration of all 15 maximal minors gives their exact
polynomial gcd $Y^8(Y-1)^3$. Every pivot is divided by the gcd of
its determinant and all its adjugate replacement entries, before evaluation
and with its full degree. The resulting integer scalars have gcd 13;
the retained Bezout identity constructs a complete lift of $13r$.
Their cost is paid: $\log_2H(13r)=55.015\ldots<\log_2R_4=309.889\ldots$.
But $13\nmid\prod_{d=1}^8(9^d-8^d)$.

The lower bound for the saved $r$ is a separate jet certificate.
Expand $A(q+T)=\sum_jA_jT^j$ over $\mathbb Z_{13}$, $q=8/9$.
Any polynomial relation with evaluated image $tr$ must, after scaling
by a 13-adic unit, satisfy
$A_0v_k+\cdots+A_kt r=0$ for $k=1,2$.
Modulo $13^6$ write these equations as $Bv=t b$. The saved rational
dual row is integral on $B$ and $13^6I$, while its value on $b$
has reduced denominator 13. Thus $13\mid t$. The evidence directly
checks these dual congruences; a selected-family gcd alone would not
establish necessity. This is a restriction on the specified vector,
not a minimum over every possible odd representative.

After one anchor shift, the two possible local windows are
$001010000$ and $001010001$. Both are strict at $c=2$. The evidence
retains full integral polynomial vectors of degree at most 38,
verifies every kernel equation and their scalar-one evaluations,
and checks paid image heights $38.624\ldots$ and $40.099\ldots$ bits.
This repairs the finite support example; no universal cutoff-two
prime-support or price theorem follows.
