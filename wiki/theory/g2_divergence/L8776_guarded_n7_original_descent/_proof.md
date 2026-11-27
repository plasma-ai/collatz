---
name: theory/g2_divergence/L8776_guarded_n7_original_descent/_proof
title: "A ternary guard supplies a cheaper original N7 ancestor: argument"
desc: "Author-recorded argument, with exact hypotheses and controls."
tags: []
sources: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:20:09Z
---

# A ternary guard supplies a cheaper original N7 ancestor: argument

***

At $n_0=2097147$ set $W_0=53093$ and $m_0=27183615$.
Direct integer iteration along the stated word gives 57 steps, 34 odd bits,
and endpoint $3145721=T(n_0)$. The word and all its steps are retained as
exact inputs in the local evidence. Also

$$2^{47}n_0+1168221333423=3^{33}\cdot53093.$$

The guard gives $n\equiv n_0\pmod Q$; the depth condition gives
$n\equiv3\pmod8$. Since $Q$ is odd, the two conditions together are exactly

$$n=n_0+8Qs.$$

As $0<n_0<8Q$, positivity of $n$ is equivalent to $s\geq0$. Substitution
gives $W=W_0+2^{50}s$ and $m=m_0+2^{59}s$. Thus $W$ is positive odd,
$m$ is positive, and $d(m)=9$.

Two integer starts congruent modulo $2^{57}$ have the same first 57 shortcut
parities, by induction on the branches. The displayed family has this
congruence, so the whole word remains literal. Its endpoint increment is

$$\frac{3^{34}}{2^{57}}2^{59}s=4\cdot3^{34}s,$$

which is also the increment of $T(n)$ when $n$ increases by $8Qs$.
This proves the literal join for the entire family.

Finally $4\cdot2^{47}<3^{33}$ and $4\cdot1168221333423<3^{33}$, whence

$$W<\frac{n+1}{4}.$$

It is the original odd part, not a later endpoint or ordinary magnitude,
that decreases. $W$ can be divisible by three in this family; the assertion
is about ordinary order $(u,d)$, not that $(W,9)$ is always a smooth-core
vertex. Any hypothetical divergent H2 input in the guard has a cheaper
positive source with the same eventual orbit and hence the same H2 behavior.
There is no proof that every hypothetical minimum enters this guard.

The longer variant $m=2^{10}W-1$ has a 58-step literal join, with word
$1^{10}001101011111000011101010001110111001000100110100$. Its family increment
is $2^{60}s$. It is valid by the same argument but has larger depth.

For the shadow inputs $8^N-5$, the guard includes exactly
$N\equiv7\pmod{2\cdot3^{31}}$. To check the order, $8$ has order two
modulo three and $v_3(8^2-1)=2$. Induction from
$(1+3^a c)^3-1$ for $a\geq1$, $3\nmid c$, raises the valuation by one;
raising to an exponent coprime to three preserves it by the binomial expansion.
Thus
$v_3(64^r-1)=2+v_3(r)$. Thus its order modulo $3^{33}$ is
$2\cdot3^{31}$. This sparse class is not all odd $N$.

## Native controls

For $(n_0,m_0)$ at clocks $(57,1)$, the actual $3x-1$ endpoints are
$(52,3145720)$, and the actual $5x+1$ endpoints are
$(281072083,5242868)$. Thus this particular literal join does not transport
to either control. All named positive numerical examples converge; none is
a divergent H2 realizer.
