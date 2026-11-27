---
name: theory/g2_divergence/L9398_signed_carry_repayment/_proof
title: "Signed carry repayment — proof"
desc: "Shifted output deposits isolate the exact ternary divisibility debt; a paid twelve-clock word clears it without changing the original output."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Signed carry repayment — proof

***

All words here are literal words of the same positive integer pair.
Induction on their lengths gives

$$
x_l=\frac{3^a x_0+C_U}{2^l},\qquad
y_l+1=\frac{3^b(y_0+1)+E_V}{2^l}.
$$

An output odd branch sends $y+1$ to $3(y+1)/2$; an even one
sends it to $(y+1+1)/2$. This proves exactly the two recurrences
in the statement. Since $k_l=-K+a-b$ and
$3^{-K}(y_0+1)=x_0+r$, subtraction proves

$$
R_l=\frac{3^a r-C_U+3^{k_l}E_V}{2^l}.                 \tag{1}
$$

## Divisibility and word cost

At a negative final level $k_l=-K_l$, integrality of $R_l$ is
equivalent to divisibility of $y_l+1$ by $3^{K_l}$. Initially
$y_0+1=3^K(x_0+r)$, so the first term of its numerator is divisible
by $3^{K+b}$ and hence by $3^{K_l}$, because $K_l=K-a+b$.
The denominator $2^l$ is a ternary unit. Thus the condition is
exactly $3^{K_l}\mid E_V$.

For a word with $b$ ones and $z=l-b$ zeros, moving a zero before
an adjacent one increases its even deposit: the words $01$ and
$10$ act on the shifted output as $(3Y+3)/4$ and $(3Y+2)/4$.
Consequently the maximum is attained by $0^z1^b$ and equals
$3^b(2^z-1)$. When $z\ge1$, induction gives
$2^z-1\le3^{z-1}$. Therefore

$$
0<E_V\le3^b(2^z-1)\le3^{l-1}.
$$

An integral negative-level return with $E_V>0$ has
$3^{K_l}\le E_V$, so $l\ge K_l+1$.
For fixed $U,V,r,R_l$ with $E_V>0$, (1) gives

$$
3^{k_l}E_V=2^lR_l-3^a r+C_U.
$$

The left side is strictly increasing in the integer level. Thus at
most one initial level is possible. Unbounded levels require changing
words or target carries; this does not exclude an infinite word family.
The all-odd case has $E_V=0$ and is deliberately excluded from this
uniqueness assertion.

## Clearing within a literal output odd run

During such a run
$R'=(3^eR-e)/2$. Write $R=A/3^h$ in lowest terms, $h>0$.
Its parity is the parity of $A$, and equals the source bit $e$.
If $A$ is even, the denominator exponent stays $h$.
If $A$ is odd,

$$
R'=\frac{A-3^{h-1}}{2\cdot3^{h-1}}.
$$

For $h>1$ the new numerator is a ternary unit, so the exponent
falls exactly by one. For $h=1$ it becomes integral. The first
integer is congruent to zero or two modulo three, never one.
While nonintegral, the nonzero numerator cannot remain even forever:
successive even steps divide it by two. Thus a sufficiently long
literal output odd run clears the denominator after $h$ source
odd clocks. This supplies no lower bound on the length of the actual
output run and no desired bound on the cleared carry.

In particular, $n=24571,m=24570$ has at clocks 13, 14, 15

$$
(x,y,k,R)=(59042,177146,-1,7),\
(29521,88573,-1,11/3),\
(44282,132860,-1,5).
$$

All source values through this prefix are at least the original $n$.
Denominator clearing therefore does not automatically give $R\le1$.

## A paid repayment beyond the initial bit length

Take $n=536870907=2^{29}-5$ and pay $m=536870906$ once.
At clock 29,

$$
(x,y,k,R)=(3486784391,2541865828328,-6,10).
$$

The next twelve literal words are

$$
U=111010000110,\qquad V=000100111111.
$$

They have $a=6$, $b=7$, $C_U=3217$, and
$E_V=50301=23\cdot3^7$. Their exact return equation is

$$
3^6\cdot10-3217+23=4096=2^{12}.
$$

At clock 41 the pair is

$$
(x,y,k,R)=(620572711,1357192521143,-7,1).
$$

The retained literal replay verifies the original floor through 41;
the first original descent is at clock 50.
Writing $P_x=3^{q_x}/2^t$ and $F_x=(x+1)/P_x$, and similarly for
$y$, gives

$$
\frac{F_y}{F_x}=\frac{x+R}{x+1}.
$$

Thus this clock restores unit amplitude, with affine state
$A=3^7$, $B=3^7-1$, beyond the 29-bit original seed.
Both ordinary orbits eventually converge; the witness proves finite
replenishment, not a divergent transport. Their full envelopes at
clock 41 are both nine, as computed from their complete eventual cycles.

## Controls and remaining supplier

The ternary denominator, literal shifted deposits and original source
relation are essential. A formal rational carry path alone is not
an ordinary pair. The signed native cycle $7,10,5$ survives inside the
carry dynamics and need not reach one. There is no unchanged descent
argument for $3x-1$ or $5x+1$. Cofinal bounded amplitude and eventual
control of all output runs still need proof on one fixed original.
