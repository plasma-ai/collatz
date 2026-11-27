---
name: theory/g0_cycles/L1069_half_arc_conductor_split/_proof
desc: "Exact half-word equations, the coprime split, normalized integrality, and the affine return boundary."
tags: []
sources: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T21:48:31Z
---

# theory/g0_cycles/L1069_half_arc_conductor_split/_proof

***

Put $X=2^a$, $Y=3^t$, and $h=h_0$. Concatenation and rotation
give

$$
\rho_0=Yp+2^{a+h}q,\qquad
\rho_t=Yq+2^{a-h}p.
$$

Subtracting and adding $2^h\rho_t$ yields

$$
\rho_0-2^h\rho_t=D(2^hq-p),\qquad
\rho_0+2^h\rho_t=M(p+2^hq).
$$

Division by $\Delta=DM$ proves the stated formulas for $R_0,s_0$.
Both $D$ and $M$ are odd; a common divisor divides $2X$ and
$2Y$, hence is one. Also $Y$ is a unit modulo either factor.
Modulo $M$ the first numerator is $Y(p-2^hq)$; modulo $D$ it
is $Y(p+2^hq)$. The Chinese remainder theorem now gives precisely
the two stated divisibility conditions for $\Delta\mid\rho_0$.
Full divisibility makes every rotation integral: rotation divisions
are by powers of two, coprime to the odd conductor. The integer
values are odd, so their valuations are exactly the word's letters.

The exponent identities
$h_{k+1}=h_k+e_{k+t}-e_k$ and $h_{k+t}=-h_k$ give the two
recurrences and the twisted boundary formulas by direct substitution.
The inverse coordinate formulas follow by addition and subtraction.

At a cut with $h_0\ge0$, $M\mid\rho_0$ is equivalent to
$R_0\in\mathbb Z$. The recurrence then makes every $R_k$
dyadic, namely an element of $\mathbb Z[1/2]$. On the other hand,

$$
2^{\max(0,-h_k)}R_k
=\frac{2^{\max(0,-h_k)}\rho_k-2^{\max(0,h_k)}\rho_{k+t}}{\Delta}
$$

has odd denominator. It is both dyadic and of odd denominator, so
is an integer. Conversely normalized integrality at every phase
includes integrality at the selected cut. This proves the equivalence.
It does not assert that unnormalized $R_k$ is integral at a phase
with $h_k<0$.

Finally $Q$ has total $a-h$, and its actual return is

$$
T^Q(y)=\frac{Yy+q}{2^{a-h}}=x_0=2^hy+R_0.
$$

Rearranging gives $Dy=q-2^{a-h}R_0$. These equations determine
the original values exactly, but their right endpoint is $2^hy+R_0$,
not generally $y$. Likewise the sum equation closes at
$s_t=2^{-h}s_0$. These are the boundaries of the stated identities;
no literal half-length periodic orbit is constructed.

## What a crossing adds

Suppose at some phase $R=r$ is an odd positive integer and
$0<3r<2^h-1$ with integral $h\ge1$. Writing
$x=r+2^h y$, with $y$ an odd rational of odd denominator, gives

$$
e=\nu_2(3r+1)<h,\qquad
R_{\mathrm{next}}=\frac{3r+1}{2^e}-2^{h-e}.
$$

At $r=1,h=3$, this forces $e=2$ and $R_{\mathrm{next}}=-1$.
If the opposite letter is $f$, then $h_{\mathrm{next}}=1+f$.
The equality $x_{\mathrm{next}}+1=2^{1+f}y_{\mathrm{next}}$
forces a run of exactly $f$ subsequent letters equal to one, followed
by a letter at least two: during a letter one, the valuation of $x+1$
decreases by one. All these deductions already hold for rational
2-adic units. They therefore do not discharge the remaining $D$-part.
