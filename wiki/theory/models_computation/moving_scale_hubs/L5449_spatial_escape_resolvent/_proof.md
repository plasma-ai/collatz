---
name: theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_proof
title: "An exact spatial resolvent for complete ternary escape masks \u2014 proof"
desc: "The literal odd-image progression yields a quadratic normalization, finite auxiliary stopping time and a complete positive-cost upper interface."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# An exact spatial resolvent for complete ternary escape masks — proof

***

Let \(r=(3+c)/2\) and \(F_r(y)=\sum_{1\le n\le y,n\equiv r\pmod3}f_H(n)\).
For \(1\le x<H\), even starts contribute exactly
\(F(\lfloor x/2\rfloor)\). Odd images form the complete progression
\(2,5,8,\ldots\) for \(c=1\), and \(1,4,7,\ldots\) for \(c=-1\),
up to \(b=\lfloor(3x+1)/2\rfloor\). Invariance of the eventual-hit mask
at a start below \(H\) therefore gives

\[
F(x)=F(a)+F_r(b)=F(a)+\tfrac13F(b)+\tfrac13\Delta(b). \tag{1}
\]

This uses the exact odd-image congruence and distinct sources, not a density
or equidistribution premise. A calculation for \(x=2u\) and \(x=2u+1\)
gives \(3g(a)+g(b)=3g(x)\), where \(g(x)=x(x+1)\).

For \(2\le x<H\) define \(p(x)=g(a)/g(x)\) and
\(q(x)=g(b)/(3g(x))\). They are positive and sum to one. Normalize (1)
by \(g(x)\), and follow the finite auxiliary state chain which moves to
\(a\) or \(b\) with these probabilities. Stop at
\(\tau=\inf\{s:X_s=1\text{ or }X_s\ge H\}\).
For both signs, \(f_H(1)=0\), since the orbit of 1 stays at or below 2.

Here is a complete stopping bound. If \(x\) is even then
\(p(x)\le1/3\), \(a/x=1/2\), \(b/x=3/2\); the conditional logarithmic
increment is at least \(\frac13\log(9/8)\). If \(x\ge3\) is odd,
\(p(x)<1/4\), \(a/x\ge1/3\), and \(b/x\ge3/2\); the increment is at
least \(\frac14\log(9/8)>1/36\). The last strict inequality follows
from \(\log(1+t)>t/(1+t)\) at \(t=1/8\).

All stopped states lie between 1 and
\(D=\lfloor(3(H-1)+1)/2\rfloor\). Summing the drift through
\(\tau\wedge t\) yields
\(\mathbb E_x(\tau\wedge t)\le36(\log D-\log x)\le36\log D\).
Monotone convergence proves \(\mathbb E_x\tau\le36\log D<\infty\).

Iterating (1) to this stop is now justified: its rewards are bounded on a
finite state space and the stop has finite mean. Consequently

\[
\frac{F(x)}{g(x)}=B_H(x)+U_+(x,H)-U_-(x,H),
\]

\[
B_H(x)=\mathbb E_x\frac{F(X_\tau)}{g(X_\tau)},\qquad
U_\pm(x,H)=\mathbb E_x\sum_{s<\tau}
 \frac{(\pm\Delta(b(X_s)))_+}{3g(X_s)}.
\]

The boundary term vanishes at 1. At an upper terminal \(v\ge H\),
\(F(v)/g(v)\le1/(v+1)\le1/H\). Thus \(0\le B_H\le1/H\).
Since \(F(R-1)=N(R,H)\), dropping the nonnegative \(U_-\) gives

\[
N(R,H)\le\frac{R(R-1)}H+R(R-1)U_+(R-1,H). \tag{2}
\]

At \(H=R^3\), the first term is \(O(R^{-1})\), and the stated upper
hypothesis makes the second \(o(R^{21/32})\). Apply
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the fixed-root consumer]].
This is a conditional implication, not an estimate for \(U_+\).

There is also a precise warning about the signed variant. With
\(V=(U_+-U_-)_+\), the identity and boundary bound give
\(V\le N(R,H)/g(R-1)\le V+1/H\). Therefore the cofinal critical
little-o condition on \(V\) is equivalent to the complete-count condition;
renaming that signed cost does not prove it.

For finite evidence the mask is computed by complete exit-or-cycle resolution.
Monotone Bellman iteration with scale \(2^{55}\) gives lower rational arrays.
If the largest positive residual of an array is \(\epsilon\), its entire
remaining error is at most \(36\operatorname{bitlength}(D)\epsilon\), plus
one scale unit for a rounded terminal boundary. This follows by summing the
residual along the same stopped chain. The certificate therefore includes the
infinite auxiliary tail even if the iteration is stopped at a finite index.

The literal multiplier matters. At \(x=100\), the analogous quinary
operator has \(a=50,b=250\), and
\([g(a)+g(b)/5]/g(x)=151/101>1\). It does not define these probabilities.
The ternary-minus identity remains valid and is consistent with bounded
cycles. No quinary divergent orbit or ternary asymptotic bound follows from
the finite controls.
