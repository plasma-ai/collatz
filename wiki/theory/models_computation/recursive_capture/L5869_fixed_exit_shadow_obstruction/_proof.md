---
name: theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_proof
desc: "Complete author argument for L5869 at its stated scope."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_proof

***

All words and counts have the conventions of
[[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_index|L5867's shadow productions]].
At the parameter t=0 the formal packet endpoint is -2, whose literal
S itinerary is p followed by o forever. After p o^j the shadow is
```text
gamma_j=-1-3^j/2^(j+2),  a=j, b=j+2.
```
Every inverse branch preserves the real interval (-infinity,-1), so
no inverse word reaches -1.

Consider a head returning to {-3,-4}. Stop at its first integer.
This integer must belong to that cycle: a subsequent guarded inverse
path ending on the cycle reverses a literal forward path of the cycle.
If necessary append V from -4 to -3. Any further complete UV loops
are neutral for R, and can be removed.

The reduced binary denominator exponent of gamma_j is d=j+2.
Each inverse letter removes one or two denominator bits before the
first integer. The last letter overshoots by at most one bit; the
possible normalization V adds at most one more. Thus the normalized
head has e=d+E with E in {0,1,2}. Put h=f-j. Then
```text
R=2^E*3^(-h)*(9/8)^ceil(h/2),
#U+2#P=e-f=E+2-h.
```
For h=2s the price is 2^(E-3s); for h=2s+1 it is
3*2^(E-3s-3). For E=0,1,2, R<1 forces #U+2#P<=2.
A paying head therefore either has no P and at most two U letters,
or exactly one P and no U.

Without P, only V is available at each gamma_j for j>0.
Those V steps reach gamma_0=-5/4, which has residue 1 modulo 3,
so neither U nor V is then available. No integer has been reached.

With one P and no U, write the head as V^i P V^k with i<=j
and r=j-i. The equation that its endpoint is -3 is
```text
(2/3)^k*(1+(3/2)^r)=2.
```
For r=0 this forces k=0 and gives the neutral reverse word V^j P,
whose R is 1. For r>=1, clearing denominators and comparing powers
of 2 gives k=r+1. The remaining equation
2^r+3^r=3^(r+1) is impossible. These cases exhaust every potentially
paying count pattern. The empty exit at -3 only returns along its
own neutral cycle and cannot reach -1.

Finally, for K>=0,
```text
v2(9^(2^K)-1)=K+3.
```
The base case is 9-1=8, and each squaring adds exactly one factor
of 2 because the other factor is 2 modulo 4. Thus the positive
parameter t=2^K has endpoint X=-2 modulo 2^(K+3), fixing the
literal prefix p o^(K+1). Any finite list of fixed exit words has
bounded length. For sufficiently large K, every possible exit in
that list is either empty or one of the prefixes just excluded.
No fixed inverse head and permitted cycle tail at those exits pays.

The exceptional 2-adic parameter is only a tool for finding positive
finite witnesses t=2^K. No infinite 2-adic orbit is accepted as a
positive counterexample. Variable-length productions such as
p o^H p and p o^H uoppoopuooop lie outside the obstruction;
[[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_index|their conditional captures]]
are valid. A separate
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer|complete reset-transfer counterexample]]
rules out one proposed uniform repair, while preserving the actual
ternary-guard and companion-changing alternatives.
