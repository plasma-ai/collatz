---
name: theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_proof
desc: "Proof of L8999."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_proof

***

By L6001 the orbit is distinct and divergent. The exact identity
log(x_u/m)=log(lambda_u)+sum_(v<u,odd) log(1+1/(3x_v)) and L6000
give a finite limit of x_u/lambda_u. It is positive. Divergence then
gives lambda_u -> infinity. Direct substitution in the shifted branches
gives Gamma_u=m+1+sum_(v<u,even)1/lambda_v, so Gamma_u increases to
the same finite positive limit Gamma_infinity. This proves the tail
identity and, by subtracting one step of its sum, both stated updates.

Future ladder minima exist arbitrarily late since lambda tends to
infinity. At one such u, Gamma_v>=Gamma_u and lambda_v>=lambda_u imply
x_v>=x_u for v>=u. For every finite terminal M, L6000 therefore gives
sum_(v=u)^M 1/x_v<=K*x_u^(-1/40). Also
1/lambda_v=Gamma_v/(x_v+1)<=Gamma_infinity/x_v.
Monotone convergence proves the asserted bound on Gamma_infinity-Gamma_u.

Writing delta=K*x_u^(-1/40) gives
t_u/(x_u+1+t_u)<=delta. For delta<=1/2,
t_u<=2delta*(x_u+1)<=4K*x_u^(39/40). This is sublinear in height,
not an absolute error tending to zero, and it yields no upper bound
on lambda. Positivity and distinctness are essential to the use of L6000;
repeated negative cycles and native-five orbits are not its domain.
