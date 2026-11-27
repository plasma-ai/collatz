---
name: theory/g0_cycles/L2102_changing_height_floor_return/_proof
desc: "A weighted ordinary-value potential strictly decreases on a height reversal whose difference outputs lie below the minimum height forcing. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2102_changing_height_floor_return/_proof

***

## Segment equations

Use the notation of the statement. At the last step,
$\alpha_{n-1}=f_{n-1}+H_{n-1}>H_{n-1}$; all $\alpha,\beta$ are positive.
Let $L_i=2^{H_i}-1$, $A_j=\sum_{k<j}\alpha_k$, and

$$R_L=\sum_{j<n}3^{n-1-j}2^{A_j}L_j.$$

Direct subtraction of the two source equations yields
$2^{\alpha_i}U_{i+1}=3U_i-L_i$, including the final normalized step.
Unrolling, and also expanding the prefix sums for $\beta$, gives

$$R_L=3^nr+2^As,\qquad 2^{H_0}\rho(\beta)=R+R_L. \tag{1}$$

Put $P_0=2^{H_0}y_0$ and $P_n=2^{H_n}x_n$. Unrolling the $x$ path gives

$$P_n=\mu(P_0+r)+R/2^A. \tag{2}$$

The hypothesis forces $H_i\ge3$ for $i<n$.

## Generic gain bound

If $R>3^n$, then $R_L\ge L_*R>L_*3^n$. Using (1) gives
$\mu(L_*-r)<s$, hence $\mu<s/(L_*-r)<1/2$.
Equality $R=3^n$ is impossible: $R$ is nonzero modulo 3 because its last
summand is a power of two and every earlier summand is divisible by 3.

## The two exceptional prefixes

It remains to handle $R<3^n$. For a prefix of length $j$ define

$$q_j=\frac{3^j-\rho(\alpha_0,\ldots,\alpha_{j-1})}{2^{A_j}}.
\qquad q_0=1,\quad q_{j+1}=\frac{3q_j-1}{2^{\alpha_j}}.$$

Letters 1 keep $q=1$. The first larger letter makes $q\le1/2$;
after two further letters $q<0$. If the penultimate letter is at least 3,
then the final $q$ is negative. Therefore the only possible prefixes of
length $n-1$ are all ones, or all ones followed by a 2.
The final letter does not affect $R$.

There is no $n=1$ case: the negative numerator leading to $-s$ has magnitude
$L_0-3r<2^{H_0}$ whereas $\alpha_0>H_0$.
Write $\ell=\alpha_{n-1}$.

For an all-one prefix, positivity of $\beta$ gives
$H_{n-1}\ge H_0$, so $\ell\ge H_0+1$.
Here $R=3^n-2^n$ and $A=n-1+\ell$. Equation (1) becomes

$$2^{H_0}\rho(\beta)=3^n(r+1)+2^As-2^n.$$

If $n\ge H_0$, reduction modulo $2^{H_0}$ would give
$2^{H_0}\mid r+1$, contrary to $0<r+1<2^{H_0}$.
Thus $n<H_0$ and
$\mu\le(3/2)^n/2^{H_0}<(3/4)^{H_0}\le27/64<1/2$.

For a prefix ending in 2, $H_{n-1}\ge H_0-1$ and $\ell\ge H_0$.
Now $R=3^n-2^{n-1}$ and $A=n+\ell$. Reduction of (1) modulo $2^{H_0}$
forces $n-1<H_0$. Thus $n\le H_0$ and
$\mu\le(3/2)^n/2^{H_0}\le(3/4)^{H_0}\le27/64<1/2$.
This exhausts the exceptional cases without a constant-height assumption.

## Potential decrease and scope

Equation (1) implies $R/2^A\le(\mu r+s)/L_*$. By (2), the gain bound,
and $r+2s<L_*$,

$$
P_n\le\mu P_0+\mu r+(\mu r+s)/L_*
     <P_0/2+r/2+1/2<P_0.
$$

The last inequality uses the ordinary positive source value $y_0\ge1$:
$r+1<L_*+1\le2^{H_0}\le P_0$.
For a closed source, $S$ and $W=\operatorname{sign}(h)U$ are half-periodic,
so $P=(S-W)/2$ is half-periodic. If all intervening segments qualify,
the strict decreases contradict its return.

This proof uses the literal $+1$ forcing in (1), ordinary integer difference
outputs in the binary argument, and the ordinary source lower bound at the
last comparison. It does not show that all reversal outputs are positive or
small, or control zero-height passages. The constant-height return result
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084]]
is a comparison; this proof rederives its needed estimates with variable height.
