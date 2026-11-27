---
name: theory/g0_cycles/L2105_local_integer_return_residue/_proof
desc: "The complete ordinary-integer lift class of a fixed height return gives an exact least-representative descent criterion. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2105_local_integer_return_residue/_proof

***

## Necessity of the residue

The two physical words have positive letters by the assumptions. Their totals
are $E=A+H_n$ and $F=A-H_0$. Unrolling the $y$ path gives

$$3^nY_0+\rho(f)=2^Fy_n.$$

At the final reversal $y_n=2^{H_n}x_n+s$ with $x_n$ odd. Hence

$$3^nY_0+\rho(f)\equiv2^F(s+2^{H_n})\pmod{2^{F+H_n+1}}.$$

Since 3 is invertible modulo this power of two, this selects one residue
$b$. It is odd: $F\ge1$, $\rho(f)$ is odd, and $3^n$ is odd.
Thus its least nonnegative representative lies in $[1,2^m)$, and its
positive ordinary integer representatives are exactly $b+q2^m$, $q\ge0$.

## Sufficiency, including the final inverse lift

Start from any such representative and define the rational $y$ trajectory
using the word $f$. The congruence makes $y_n$ an odd integer. Since every
prefix denominator is a power of two, a nonintegral prefix value could not
become integral under later multiplications by 3 and divisions by powers of
two. Thus every $y_i$ is integral. If an earlier $y_i$ were even, its next
numerator $3y_i+1$ would be odd, again contradicting final integrality.
So every $y_i$ is odd, and the exponents $f_i$ are exact valuations.

For $i<n$ reconstruct $x_i=2^{H_i}y_i+U_i$.
At positive height the second term is odd; at zero height it is even and
$y_i$ is odd. Thus every $x_i$ is an odd integer. At the endpoint set
$x_n=(y_n-s)/2^{H_n}$; the additional $H_n+1$ bits in the congruence make
this an odd integer too.

Substitution of the difference recurrence into these formulas gives
$2^{e_i}x_{i+1}=3x_i+1$ at every step, including the final one.
The starting pair is positive since $Y_0>0$ and $r>0$; positivity therefore
propagates through both literal source recurrences. Their odd endpoints
make every $e_i$ exact as well.
This proves sufficiency, without asserting that either path closes.

## Exact descent threshold

The numerator $\rho(e)$ does not depend on the last letter, so equals
$\rho(\alpha)$. Unrolling the $x$ path yields

$$x_n=\nu Y_0+\eta.$$

For $\nu<1$, strict descent is equivalent to
$Y_0>\theta=\eta/(1-\nu)$. The smallest permitted ordinary integer
$Y_0\ge3$ is $b_3$, and every other one is larger. Hence the universal
descent assertion for this fixed residue class is equivalent to $b_3>\theta$.

## What integrality adds, and what it does not

The inverse congruence also has positive rational solutions with odd
denominator below $b_3$. Only ordinary integers have a least positive residue
representative in the usual order. This is the discrete input discarded by
testing solely the real lower bound $Y_0\ge1$.

The evidence constructs the least and next representatives for a five-step
positive-height return, a seven-step zero-containing return, and the
325-step zero pump. The respective least representatives have 8, 13 and 518
binary digits; all satisfy the criterion. These examples alone do not prove
a uniform statement.
[[theory/g0_cycles/L2106_integer_zero_height_return/_index|L2106 proves the threshold for all paths in this domain with small initial and terminal differences]],
including zero intermediate heights, by rounding an actual integer residual.
It gives $\nu<1$ and even $b>\eta/(1-\nu)$ under those additional smallness
hypotheses. It does not cover unrestricted reversal outputs, earlier negative
signed heights, or global selection of a shorter target.
