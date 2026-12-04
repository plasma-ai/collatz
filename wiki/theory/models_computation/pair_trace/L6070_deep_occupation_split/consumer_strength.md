---
name: theory/models_computation/pair_trace/L6070_deep_occupation_split/consumer_strength
desc: "Conditional height consequences, dyadic occupation equivalences, and the unavoidable first-exit source tail."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6070_deep_occupation_split/consumer_strength

***

Use L6070's p=3 notation and L_t(m)=x_t(m)/A_t(m).
All upper-bound conclusions below are conditional. No claimed
constant is supplied by a finite collection of trajectories.

## Quantitative consequence

If S(B)<=CB for every integer B>=1, each actual head gives

```text
(x_t/L_t)^s <= G_s(x_t) <= S(x_t) <= C*x_t,
x_t <= (C*L_t^s)^(1/(s-1)).                            (8)
```

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds L_t<=Gamma*m on nonrepeating prefixes]].
Repeats add no new maxima. Thus (8) implies a uniform maximum-height
bound C' m^(s/(s-1)), cubic at s=3/2, and excludes divergence.
This is stronger than merely saying every orbit eventually cycles.
Positive nontrivial cycles remain a separate obligation.

More generally, suppose Delta(B)<=CB^gamma for a fixed gamma<s.
If 2^t>L_t, then 3^O_t>x_t, so that head belongs to Delta(x_t).
It yields x_t^(s-gamma)<=C*L_t^s. If 2^t<=L_t instead, then
x_t<=(3/2)^t L_t<=L_t^(log_2 3). The resulting height exponent is

```text
max(log_2 3, s/(s-gamma)).                              (9)
```

For gamma=kappa and s=3/2 the second exponent is about 2.73.
It would be incorrect to assign this Delta exponent to S's
unavoidable shallow linear term.

## Qualitative consequence and dyadic bands

Set W(B)=sum_(B/2<x<=B)G_s(x)/x^s. Positivity gives

```text
(B/2)^s W(B) <= S(B)-S(floor(B/2)) <= B^s W(B).        (10)
```

Dyadic summation proves S(B)=O(B) iff W(B)=O(B^(1-s)).
It also proves S(B)=o(B^s) iff W(B)->0: separate finitely many
small bands, and bound the remaining geometric sum by an arbitrarily
small multiple of B^s. These are equivalent formulations, not weaker
suppliers. By L6070 they are equivalently estimates on Delta.

[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 gives finite completion on a hypothetical divergent source]].
Its single head contributes G_s(x_t)/x_t^s>=L_t^(-s), bounded
away from zero, so S=o(B^s) excludes divergence. A converse from
qualitative no divergence is not proved here. It would follow under
the additional assumptions of finitely many positive cycles and
summability of m^(-s) times the supremum, over B, of each source's
pre-repeat visits to (B/2,B]. Beyond twice the largest cycle element,
only pre-repeat visits remain, and dominated convergence applies.
Those occupation and cycle assumptions are unpaid.

## First-exit rate

Let U_B be L6066's first-exit bound, with a=0 and theta=s.
Its source tail alone gives

```text
U_B >= sum_(m>B)m^(-s) >= (B+1)^(1-s)/(s-1).          (11)
```

Thus U_B=O(B^(-delta)) is impossible for delta>s-1. This does
not force delta=s-1: every 0<delta<=s-1 is compatible with (11).

Conversely assume S(B)<=CB. A first exit from [1,B] has its last
inside state y in (B/2,B]. For B>=2, use T(y)<=2y for y>=2;
y=1 cannot exit. For B=1 the assertion is immediate. Since L_t
increases, the first-exit weight L_tau^(-s) is at most the weight
L_(tau-1)^(-s) counted by W(B). Distinct sources label distinct
heads, so summing these inequalities and (10) gives

```text
U_B <= [1/(s-1)+2^s*C] B^(1-s).                       (12)
```

This is conditional on the unproved linear occupation bound. The
five-map step 5->13 at B=10 can skip the required band, and no
three-map completion bound is imported for that map.
