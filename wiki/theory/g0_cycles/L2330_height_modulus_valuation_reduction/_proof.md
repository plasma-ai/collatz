---
name: theory/g0_cycles/L2330_height_modulus_valuation_reduction/_proof
desc: "Scaling preserves seed reachability, valuations and eligibility; the source event then lifts to the height modulus."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2330_height_modulus_valuation_reduction/_proof

***

Put $T_n(Y)=\operatorname{oddpart}(3Y+n)$. For odd positive $h$,

$$h\operatorname{oddpart}(n-3v)=\operatorname{oddpart}(hn-3hv),
\qquad T_{hn}(hY)=hT_n(Y).$$

The seed $hv$ is odd and $0<3hv<hn$. Thus $hS(n)\subseteq S(hn)$,
even for infinite orbits. Also
$\nu_2(3hY+hn)=\nu_2(3Y+n)$ and $3hs\ge hn$ exactly when $3s\ge n$.
Taking extended supremums proves monotonicity.

For an ordinary source let $B=2^H$, $c=B-1$ and let $d$ be the reduced
denominator of $W/c$, with $W=l-B\sigma$ in the oriented half-pair.
The L2017 proof supplies $d\mid c$, $\gcd(d,3)=1$, and a crossing seed
$0<3v<d$; in particular $d>3$. It also supplies $H<\Lambda(d)$.
Thus $d\mid n_H$, with odd quotient, and

$$H<\Lambda(d)\le\Lambda(n_H).$$

The source input is not merely a closed difference walk: L2017 uses
L1084's strict decrease of a phase of one positive ordinary integer
source. Full sum and difference coordinates, every inverse phase, and
the source's primitive rank remain part of that hypothesis.

For the equivalence, if the height bound holds and $L=\operatorname{ord}_d(2)$,
then $d\mid n_L$, so $\Lambda(d)\le\Lambda(n_L)\le L$.
Conversely, for $n_H>3$, its order divides $H$, whence the order bound
gives $\Lambda(n_H)\le H$. The only smaller three-free height modulus
is $1$; it has no seed and $\Lambda(1)=-1$.
