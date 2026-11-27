---
name: theory/g2_divergence/L11335_exact_local_value_price/_proof
title: Exact local-value expression for original storage cost — proof
desc: "The complete pullback gcd retains all local leading factors and every excess native factor of the evaluated value."
tags: []
sources: []
created: 2026-10-29T12:00:00Z
updated: 2026-10-29T12:00:00Z
---

# Exact local-value expression for original storage cost — proof

***

Write $e=v_2(a)$ and $f=v_p(a)$. A prime outside $\{2,p\}$
that divided both pullback coefficients would divide both $a$ and $b$.
For the binary content, if $a$ is odd there is none. If $a$ is even,
$b$ and $Z$ are odd. Comparing the two terms of $2^t b+Ca$, and the
binary order $e$ of the first coefficient, gives $\min(e,t)$, including
the equality case. At $p$, if $p\mid a$ then $b,Z$ are units, so the
content has order zero. Otherwise the first coefficient has order $s$;
using $E h=2^t Z$ gives content order $\min(\beta,s)$. Thus

$$h=2^{\min(e,t)}p^{\min(\beta,s)},\qquad
 E=2^t Z/h.$$

Its odd part is exactly

$$J=\frac{|E|}{2^{v_2(E)}}=Kp^{\max(\beta-s,0)}.$$

Because $A>0$, $v=E/A$ and $B/A=v-n$, we have

$$QJ=\frac{|E|}{A+|B|}=\frac{|v|}{1+|v-n|}.$$

Solving this equality for $P/Q$ proves the stated identity, with either
sign of $E$. Finally $|v|\le n+|v-n|\le n(1+|v-n|)$ since $n\ge1$.
This proves the lower bound.

The deadline variables satisfy
$d=v_2(E)-v_2(A)=t+\alpha-e$ and
$\zeta=v_p(A)=s+f-\min(\beta,s)$.
Primitivity gives $e>0\Rightarrow\alpha=0$ and
$f>0\Rightarrow\beta=0$. Hence the often useful case
$d\ge t$, $\zeta\le s$ forces $a$ to be prime to $2p$.
Outside this case, dropping native factors from $a$ underprices $P$.
Even inside it, the factor $p^{\max(\beta-s,0)}$ cannot be dropped.

For example, $n=31,t=12,X=155,s=9$ gives exact $P/Q$ values
$225491/524288$, $23219/512$, $205899/4096$ at local rows
$(5,-7),(2,1),(3,1)$ respectively. At $t=0$, row $(1,-4)$ has
$Z=27$, $P=4$, $K=1$, $Q=1/5$: the excess factor $3^3$ remains paid.

**Verification record.** Author proof, tier 0; no independent review.
The associated evidence checks 3997 primitive nonzero instances, including
the native-five 13 cycle and the signed-three cycle through $-5$.
These controls show that the identity is not a three-map supplier.
