---
name: theory/spine_potential/L8965_section_source_intertwining
desc: "A leading-ternary section gives bounded return times, exact source intertwining, full birth support and a complete Green identity."
tags: []
sources: []
id: L8965
statement: |
  Let T,lambda,s=1/4,h and nu=Gamma v be as in L8963, where Gamma
  transports each m for h(m) actual steps with coefficient lambda_(h(m))(m)^s.
  Let S=union_(q>=0)[3^q,2*3^q) intersect positive integers and
  ell(x)=floor(log_3 x). The first positive return tau to S is 1 or 2.
  Set R(x)=T^tau(x)(x) and Ua(y)=sum_(R(x)=y)a(x)lambda_tau(x)(x)^s.
  Then ell(R(x))=ell(x)+o_tau(x)(x)-1 and supp(nu)=S minus 3Z.
  For Ja(y)=(3/2)^s 1_(y==2 mod 3)sum_(e>=0)2^(-es)a(2^e(2y-1)/3)
  one has U Gamma=Gamma J and U^j nu=Gamma J^j v for every j>=0.
  With C(x)=sum_(t<tau(x))lambda_t(x)^s and M,E as in L8964,
  M=E+sum_y C(y)sum_(j>=0)(U^j nu)(y), with 1<=C<=1+(3/2)^s.
  For return states x_j, cumulative times t_j and u_j=x_j/3^ell(x_j),
  u_j/u_0=(3^j/2^t_j)product_(odd z before t_j)(1+1/(3z)),
  so 3^j<2^(t_j+1). A summable nonnegative w on S, positive on
  supp(nu) and satisfying Uw<=w, would imply L529. Neither the
  existence of w nor the all-return norm is asserted.
status: proved
tier: 0
depends_on: [L8963, L8964, L8958]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T16:50:37Z
---

# theory/spine_potential/L8965_section_source_intertwining

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8965_section_source_intertwining/_proof|_proof]]: A leading-ternary section gives bounded return times, exact source intertwining, full birth support and a complete Green identity. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination,
formal verification, or solution of L529 is asserted.

**Dependency roles.** [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 supplies the birth bracket]]; [[theory/spine_potential/L8964_transported_two_window_identity/_index|L8964 pays the early segment]]; [[theory/spine_potential/L8958_source_grouped_green_finiteness/_index|L8958 supplies the distinct-integer Green obstruction]].

The [complete argument](_proof.md) gives the hypotheses, boundaries and
scope. The [[research/spine_potential/late_source_green/transported_seed/evidence/_index|shared executable evidence]]
retains exact inputs, coefficient certificates and selected finite controls.
The finite checks do not replace the universal analytic arguments.

## Roadmap

The stated result is proved at author scope.
The [[research/spine_potential/late_source_green/transported_seed/_index|transported-source sketch]]
keeps the remaining all-horizon source-price estimate explicit.
