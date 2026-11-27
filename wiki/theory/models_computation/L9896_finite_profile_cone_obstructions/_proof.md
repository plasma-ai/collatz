---
name: theory/models_computation/L9896_finite_profile_cone_obstructions/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9896_finite_profile_cone_obstructions/_proof

***

Use P,C from
[[theory/models_computation/L9892_profile_gram_obstruction/_index|L9892's literal height profiles]]. For an integer filter v put

```text
V_h=sum_j v_j P_(h+j),  U_h=sum_j |v_j| C_(h+j),
E_(v,p)=sum_(h>=2) h^p V_h^2,
F_(v,p)=sum_(h>=2) h^p (U_h^2-V_h^2)/4,  p=0,1.
```

Every quantity is natural: U_h>=|V_h| and U_h,V_h have equal parity.
The two factors (U_h+V_h)/2 and (U_h-V_h)/2 are nonnegative integers.
In particular complement reserves have a genuine lower bound even
though expanding them introduces negative signed-profile squares.

The three exact filter lists and positive edge weights are in the
shared inputs `energy_six.json`, `energy_eleven.json` and
`complement_seventeen.json`. The first two use respectively six and
eleven filters with E only; the last uses seventeen filters with both
E and F. Each cone allows H and both global and arbitrary q-guarded
nonnegative coefficients. A local correction Phi(f) is arbitrary real.
All feature formulas are set to zero at n=1 for the halted convention.

The checker recomputes all literal n->T(n) edges. Its weighted drop
sums are nonpositive for every feature and zero for each local
indicator. The positive weight supports have sizes 144,235,286 and
respectively 31,63,290 strictly negative columns. Thus no cone member
can strictly pay every unit edge: all such drops would have positive
weighted sum. The same coordinatewise positive-weight argument as in
L9894 handles finite lexicographic tuples. There is no independent
source/quotient realization in this certificate.

The q=17,p=0 energy with filter (0,2,-1) has positive weighted drop
against each of the two E-only certificates. Thus those particular
balances do not exclude all PSD filters. L9892 supplies a different,
stronger native Gram witness through width twelve. Its signed-square
increase is escaped by the simple F reserve, but the seventeen-filter
E/F cone is excluded by the separate 286-edge balance. These are
separate exact tests, not inferences from solver infeasibility.

This theorem does not exclude all complementary filters, arbitrary
oriented e/o products, or signed quadratics with a separately proved
lower bound. The oriented extension has no retained exact exclusion;
a numerical optimizer verdict is not one.
