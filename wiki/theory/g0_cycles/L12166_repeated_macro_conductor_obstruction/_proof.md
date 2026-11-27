---
name: theory/g0_cycles/L12166_repeated_macro_conductor_obstruction/_proof
desc: "Clear the repeated affine composition and reduce its numerator modulo the full conductor to obtain a fixed commutator."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12166_repeated_macro_conductor_obstruction/_proof

***

Suppose x is an integer fixed point of $P^h$ followed by Q. Clearing
the repeated affine composition and multiplying by $b-a$ gives

$$
D_h(b-a)x=A c(b^h-a^h)+C(b-a)b^h,\qquad
D_h=Bb^h-Aa^h.                                         \tag{1}
$$

This identity also holds when $b=a$, since it follows by multiplying
the geometric sum identity, not by assuming that $b-a$ is invertible.
Multiply the right side of (1) by B and reduce modulo $D_h$.
Using $Bb^h\equiv Aa^h$ gives

$$
B\bigl(Ac(b^h-a^h)+C(b-a)b^h\bigr)
\equiv Aa^h\bigl((A-B)c+(b-a)C\bigr)\pmod {D_h}.       \tag{2}
$$

The left side is divisible by $D_h$ because x is ordinary. The factor
$Aa^h$ is a power of three coprime to $D_h$: if it is one this is
immediate, and otherwise $D_h$ is a power of two minus a multiple of
three. Cancel that factor in (2) to obtain $D_h\mid K$.
No cancellation of $b-a$ was used. When $K=0$, divisibility gives no
size obstruction and the common-fixed-point case must be treated separately.

For the literal maps $F_l$, take $P=F_9\circ F_0$ and $Q=F_5$.
Their exact coefficients are

$$
\begin{aligned}
a&=3^{51},&b&=2^{81},&c&=g(3^{30}+2^{45}),\\
A&=3^{26},&B&=2^{41},&C&=32g,\qquad g=1004872583.
\end{aligned}
$$

They give

$$
K=91547903486005363196888184727324551>0.
$$

At h=0 and h=1, $D_h<0$ while the unmultiplied affine forcing is
positive, so the closed N is negative. At h=2,

$$
D_2=1065319776333339032814823877316782154499412357986501573314047>K.
$$

Since $b>a$,

$$
D_{h+1}=bD_h+Aa^h(b-a)>bD_h
$$

for every h. Hence $D_h>K>0$ for all $h\ge2$, contradicting
$D_h\mid K$. No h admits a positive ordinary boundary cycle.
Rotation does not matter: any ordinary cycle with that cyclic order
has an ordinary boundary at the displayed cut.

The positive-resonance subsequence is $h=1398020k-1$: here
$J=2h+1$ and $L_f-4J=h+1$. It is excluded together with the
entire family. This proves an unbounded dense-language exclusion, not
a bounded census and not a decomposition of arbitrary sources.

For a general order the complementary affine numerator can depend on
the whole word. There is then no fixed K supplied by this argument.
An additional structural theorem or a word-dependent strict bound is
needed. Rational or changed-forcing cycles do not supply the ordinary
unit-conductor divisibility used in (1).
