---
name: theory/spine_potential/L10871_return_power_bound_consumer/_proof
desc: "Author argument for L10871 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10871_return_power_bound_consumer/_proof

***

Put q=1/4 and phi_theta(E)=(E+1)^theta. The initial mass is finite.
For theta=1/4 its valuation ratio is
A/3^(5/4), A=(3/2)^(7/4), with fourth power 9/128<1; the remaining
integer series has exponent 5/4>1. Theta=0 is smaller.

Suppose an actual even-return chain E_i has its first G states distinct.
The exact affine formula for S gives

```text
B_g(E_0)=((E_g+1)/(E_0+1))^q
          product_(i<g)(1+1/(E_i+1))^(-q).
```

Distinct positive even inputs imply

```text
product_(i<g)(1+1/(E_i+1))
 <=product_(j<g)(2j+4)/(2j+3)<=sqrt(g+1).
```

The second inequality telescopes from
(2j+3)^2(j+2)-(2j+4)^2(j+1)=j+2>0.
Write p=q+theta. The G distinct positive even endpoints satisfy
sum_(g<G)(E_g+1)^p>=2^p G^(p+1)/(p+1), by ordering them and
integrating the increasing power. Hence

```text
sum_(g<G)B_g(E_0)phi_theta(E_g)
 >=[2^p/(p+1)](E_0+1)^(-q)G^(1+theta+q/2).
```

For an original z, let a=v_2(z+1) and E_0=T^a(z)(z), as in [[theory/spine_potential/L10870_even_return_source_identity/_index|L10870]].
Multiply the last inequality by w(z)o^a. Its prefactor simplifies because
o^a(E_0+1)^(-q)=(z+1)^(-q). The complete original-source return sum

```text
R_G=sum_z w(z)sum_(g<G)
       lambda_(a(z)+tau_g(E(z)))(z)^q phi_theta(E_g(z))
```

equals sum_E zeta(E)sum_(g<G)B_g(E)phi_theta(E_g). [[theory/spine_potential/L10870_even_return_source_identity/_index|L10870]] bounds it by
7 sum_(g<G)M_g(theta)<=7C G^(1+eta). If the one original z never repeats,
its own contribution gives the preceding lower bound for every G.
The exponents contradict one another since theta+q/2>eta. Thus no
nonperiodic positive orbit exists. Positivity and distinct ordinary integers,
not a residue mean, supply the contradiction.

For theta=1/4, the lower bound is explicitly

```text
R_G>=[2sqrt(2)/3]w(z)(z+1)^(-1/4)G^(11/8)
    >=[2sqrt(2)/3](z+1)^(-2)G^(11/8).
```

Comparing it with the upper bound for any finite distinct prefix proves
G=O((z+1)^(2/(3/8-eta))) before repetition. This is a conditional bound
on even returns, not an unconditional ordinary stopping-time estimate.

For theta=0, bounded M_g alone suffices. [[theory/spine_potential/L10870_even_return_source_identity/_index|L10870]] also bounds the complete
ordinary Green sum through G actual returns by O(G), whereas the same
single nonperiodic source forces order G^(9/8). Finite complete Green
mass implies bounded unweighted M_g; the converse is not used or proved.

No hypothesis is deduced from [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]. No finite-cycle census, exclusion of
nontrivial positive cycles, or necessity claim is supplied. The proof is
specific to the displayed plus-map return identity. A native minus cycle
at 10 has multiplier 9/8 and defeats every polynomial mass bound.

**Verification record.** Complete conditional author proof, tier 0. The
uniform hypothesis remains open in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]]. Finite tests do not prove it.
