---
name: theory/spine_potential/L10856_geometric_age_forces_convergence/_proof
desc: "Fixed geometric age imposes a convergence demand: finite geometric head energy beyond the checked core implies full Collatz. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:04:10Z
---

# theory/spine_potential/L10856_geometric_age_forces_convergence/_proof

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

For a window from x>=2 with h=floor(log_2 x), positivity gives
x_t>=x/2^t>=2^(h-t), 0<=t<h. If all its ordinary states are >=m>=2,
write J=floor(log_2 m). The positive carry in

```text
R(x)=lambda_h(x)*x*C_R(x),
C_R(x)=product_(t<h,x_t odd)(1+1/(3x_t))
```

satisfies

```text
log C_R(x)<=(1/3)sum_(j>=1)1/max(m,2^j)
           =(J/m+2^(-J))/3=:c_m<=(J+2)/(3m).
```

For m>=64 this is at most 1/24: on each dyadic interval its maximum
is bounded by (J+2)/(3*2^J), decreasing for J>=6.

Suppose an integer orbit never reaches 1. Its ordinary states have a
least member m, attained at a finite time, by well-ordering. Exact
finite replay proves that all 1<=m<4096 reach 1 in at most 17 sampled
windows. Thus m>=4096. Restart at this same integer m. All future
ordinary states are >=m, so its half-head never exits and

```text
lambda_tau_g(m)>=exp(-g*c_m),
eta^g*lambda_tau_g(m)^(7/10)
 >=exp(g*[log(21/20)-(7/10)c_m]).
```

The last exponent is positive, because log(21/20)>=1/21>7/240.
Its single original atom w(m)>0 therefore forces infinite geometric
energy in its band, a contradiction. The argument excludes both a
divergent orbit and a nontrivial positive cycle. It is a conditional
implication, not a proof of its finite-energy antecedent.

The positive-defect premise implies finite energy through the exact
finite identity, c=4/5,

```text
(1-c*eta^2)sum_(g<N)eta^g*V_g
 =W_H+eta*V_1-eta^N*V_N-eta^(N+1)*V_(N+1)
  +eta^2*sum_(g<N)eta^g*(V_(g+2)-c*V_g).
```

Here 1-c*eta^2=59/500>0. Drop the outgoing nonpositive boundary,
bound by positive defects, then take the monotone limit. W_H and V_1
are finite since the original band is finite.

The native-five cycle 208,104,52,26,13,33,83 has R_5(208)=208 and
lambda=125/128. Its unweighted head energy is finite, but
(21/20)^10*(125/128)^7>1 makes the geometric energy infinite. This
is a rate-control comparison, not a 3x+1 counterexample. Polynomial
age permits its convergent tail, as it does every fixed contracting cycle.
The native positive 1,2 cycle has two-step multiplier 3/4 and is paid
even at this geometric age, since (21/20)^20*(3/4)^7<1.
