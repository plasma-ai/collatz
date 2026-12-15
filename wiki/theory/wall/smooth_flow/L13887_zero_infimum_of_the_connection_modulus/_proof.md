---
name: theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_proof
desc: |
  Sum the error of a clock over both halves of an orbit.
  Approximate the time-one map of a cubic vector field by
  polynomial deformations with dyadic coefficients.
tags: []
sources: []
created: 2026-12-15T07:14:40Z
updated: 2026-12-15T07:14:40Z
---

# theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_proof

[[theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_index|..]]

***

Use the notation of the [[theory/wall/smooth_flow/L13887_zero_infimum_of_the_connection_modulus/_index|statement]].
All logarithms are natural.

## Endpoint clocks

For an admissible $f$, write $\phi_0,\phi_1$ for the linearizing
coordinates vanishing at $0,-1$ respectively with derivative one
there. They satisfy $\phi_i(f(x))=\lambda_i\phi_i(x)$ with
$\lambda_0=1/2$ and $\lambda_1=3/2$. For completeness consider
first a local contraction $b(z)=\lambda z+O(z^2)$ in an endpoint
coordinate centered at zero, with $0<\lambda<1$. On a small complex
disk $|b(z)|\le r|z|$ for some $\lambda<r<\sqrt\lambda$.
The successive differences of $\lambda^{-j}b^j(z)$ are bounded
by a constant times $|z|^2(r^2/\lambda)^j$. The uniform limit is
analytic, has derivative one at zero and solves the linearization
equation. Use $f$ at zero and $f^{-1}$ at $-1$. Extend the two
coordinates to the interior by iteration towards the respective
endpoints. Their derivatives are positive by the chain rule.

The clocks
$$
 s_{0,f}=\frac{\log(-\phi_0)}{\log(1/2)},\qquad
 s_{1,f}=\frac{\log\phi_1}{\log(3/2)}
$$
have positive derivatives and advance by one under $f$. At its
own endpoint each differs from the logarithm of the distance
divided by the log multiplier by a term tending to zero.
These conditions determine each clock, since an invariant
difference tending to zero at one end vanishes on every orbit.
The difference $E_f$ of the two clocks is bounded by its values on
any compact fundamental interval $[a,f(a)]$ with $-1<a<0$.

## A summable error

Fix $g$. Near its own endpoint each derivative $s'_{i,g}$ is
$O_g(1/w)$ by the simple zero of its linearizing coordinate.
The quotient of the derivatives is invariant under $g$ by
differentiating the two clock equations. It and its reciprocal
are bounded on a compact fundamental interval, hence everywhere.
Thus the derivative estimate for each clock holds on all of
$(-1,0)$.

Both $(g(x)-x)/w(x)$ and $w(g(x))/w(x)$ extend to strictly
positive continuous functions on the closed interval.
Since $|w'|\le1$, for small $D$ we have $f(x)-x\ge c_g w(x)$
and $w(y)\ge c_g w(x)$ whenever $y$ is between $f(x)$ and $g(x)$,
for some $c_g>0$. Hence
$$
 d_i(x)=s_{i,g}(f(x))-s_{i,g}(x)-1,\qquad
 |d_i(x)|\le C_gD w(x).
$$
Put $x_j=f^j(x)$ for all integer $j$. The limits at the two ends
are $-1$ and zero, so
$$
 c_g\sum_{j\in\mathbb Z} w(x_j)
 \le \sum_{j\in\mathbb Z}(x_{j+1}-x_j)=1 .
$$
The differences of corresponding clocks vanish at their own
endpoints by normalization. Telescoping gives
$$
 s_{0,f}(x)-s_{0,g}(x)=\sum_{j\ge0}d_0(x_j),\qquad
 s_{1,f}(x)-s_{1,g}(x)=-\sum_{j<0}d_1(x_j).
$$
The absolute sums give the asserted uniform bound. In particular
$|\operatorname{osc} E_f-\operatorname{osc} E_g|\le 2C_gD$,
enlarging the constant if necessary.

## A reference map and polynomial approximations

Take $g$ to be the time-one map of the real vector field
$$
 X(x)=-x(x+1)\big(\log 2+x\log(4/3)\big).
$$
This field is positive inside the interval. Its derivatives at
$-1,0$ are $\log(3/2),-\log 2$ respectively. A primitive $s$ of
$1/X$ maps the interior increasingly onto the real line, with
$s(g(x))=s(x)+1$. Near each endpoint $p$, the function $s$ equals
$\log|x-p|/X'(p)$ plus a real analytic function, by subtracting
the simple pole from $1/X$. Exponentiating $X'(p)s$ gives a
one-sided analytic coordinate with a simple zero. In that
coordinate $g$ multiplies by $\exp(X'(p))$. This proves endpoint
analyticity and the required derivatives. The formula
$g'=X(g)/X$ gives positivity inside. Each normalized clock differs
from $s$ by a constant, since the difference is invariant and has
a limit at its own endpoint. Thus $\operatorname{osc} E_g=0$.

The function
$$
 H(x)=\frac{g(x)-f_C(x)}{\sin^2(\pi x)}
$$
extends analytically across both endpoints by equality of values
and slopes. It is analytic on some complex neighborhood of
$[-1,0]$. Consequently $H((\cos t-1)/2)$ is even, periodic and
analytic in a strip of positive width. Shifting the Fourier
integral by a fixed smaller distance in the appropriate direction
bounds its cosine coefficients by $O(e^{-cj})$ for some $c>0$.
Truncate at $n$ and round the retained coefficients to the nearest
multiples of $2^{-n}$. On $[-1,0]$, $|T_j(2x+1)|\le1$ and the
derivative has magnitude at most $2j^2$, by the cosine identity
and $|\sin(jt)|\le j|\sin t|$. Thus the resulting $h_n$ satisfies
$$
 \|h_n-H\|_{C^1}
 \ll \sum_{j>n}(1+j^2)e^{-cj}+(1+n^3)2^{-n}
 \ll \rho^{-n}
$$
for some $\rho>1$.

The derivative of $f_{h_n}$ converges uniformly to the positive
derivative of $g$. Also $\sin^2(\pi x)/w(x)^2$ is bounded by
endpoint extension, so $D=O(\rho^{-n})$. The maps fix both
endpoints with the required slopes. They exceed the identity
inside for large $n$ because $g(x)-x\ge c_g w(x)$. They are
therefore admissible. The continuity bound gives the result.
