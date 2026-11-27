---
name: theory/g2_divergence/L11092_complete_residue_lift_price/_proof
title: "Complete residue lifts retain the source-index cost \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete residue lifts retain the source-index cost — argument

***

The finite identity from
[[theory/g2_divergence/L11084_finite_source_flatness/_index|L11084]] is
$b^\ell u=ay_0q+Mp$, with $u,p,q$ integral. Since $b$ is invertible
modulo $M$, writing $q=gn$ gives
$u=0\pmod M$ exactly when $m\mid n$. The complete kernel of $q$ and a
lift of its image generator split $\Lambda$ as $\mathbb Zt\oplus V$.
This proves the complete preimage and its index, with no pivot division
or independence assumption on the contact rows.

Its source image is
$\gamma\mathbb Z\cap M\mathbb Z=\operatorname{lcm}(\gamma,M)\mathbb Z$.
The reduction of $u(\Lambda)$ modulo $M$ is generated equally by $\gamma$
and by $ay_0g\,b^{-\ell}$. Hence
$\gcd(\gamma,M)=\gcd(ay_0g,M)$ and the least common multiple is $m\gamma$.
For $1\le r<m$, the source residue is nonzero. Also $q/g=r\pmod m$
cannot be zero as an integer. This proves both nonvanishing statements.

Since $mt\in\Lambda_m$, each $m\theta_i$ is integral. Rounding changes
$rt$ by a vector of $\Lambda_m$. The full price

$$P(B)=\Xi a|q(B)|/b^\ell+\frac{M}{(a-b)a^K}Q(B)$$

is a norm: $Q(B)=(\|\beta\|_1+|\sum\beta_i|)/2$ is a norm and the
other summand is a seminorm. Triangle inequality and
$|\theta-\operatorname{round}\theta|\le1/2$ give the upper bounds.
Some basis row has nonzero source image of magnitude at least $m\gamma$.
The consumer $P(w_i)\ge|u(w_i)|$ gives the radius floor. This floor is
not an upper bound, nor an argument against every possible infinite supplier.

If all coefficients of $v_r$ have gcd $d$, its quotient is an integral
contact vector. Its charge is integral by the same finite consumer and
equals $u(v_r)/d\ne0$; its real value and price divide by $d$ as well.
The residue of the quotient is recomputed rather than assumed unchanged.

For the source-adapted repair assume $m>1$ and choose $w$ with $u(w)=m\gamma$ and a complete
basis of $R=\Lambda\cap\ker u$. These form a complete basis of $\Lambda_m$.
Writing $u(t)=\gamma U$ gives $\gcd(U,m)=1$. The source coordinate of $t$
is $U/m$; choosing $rU=1\pmod m$ permits a rounded charge $\gamma$.
The price still includes $P(w)/m$ and the integral correction in $R$.
If $w=mt_\gamma$ this is exactly the price of a charge-generator lift.
Otherwise $w/m$ may be fractional, so its correction cannot be discarded.
All source-image multiples remain available; L11090 shows why restricting
the complete search to charge $\gamma$ would be invalid.

The construction is tested on the same six GE and four trace windows,
with a separate compatible-phase trace window, complete contents and
every actual guard. Singular source and real-image branches are explicit.
No cumulative rate for the charged direction or its correction is proved.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.
