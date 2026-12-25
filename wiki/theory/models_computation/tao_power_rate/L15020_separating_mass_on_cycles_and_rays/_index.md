---
name: theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays
desc: |
  Averages of consecutive increments in reciprocal mass approach
  a mixture of uniform cycle measures and moving segments on odd
  rays. Two disjoint windows recover the densities of escape and
  of attraction to other cycles separately.
tags: []
sources: []
id: L15020
statement: |
  On positive odd x let Sx=(3x+1)/2^v_2(3x+1).
  Put M_j(y)=sum_(S^j x=y) 1/x including all visits,
  kappa=(ln(4/3))/2, and d_C the natural density among all positive
  starts of component C (paths meeting at possibly unequal times).
  Write rho, delta_c, delta_e for the densities reaching one,
  reaching other cycles and escaping. With integers n,w>=1, put
  V(y)=[y<=Y](M_(n+w)(y)-M_n(y))/w. If n,w tend to infinity,
  Y<=3^n and Y/(3/2)^(n+w) tends to infinity, V differs by o(1)
  in l1 from kappa sum_C d_C pi_C, where pi_C is uniform on the
  odd cycle or on positions n through n+w-1 of a fixed odd ray
  of C. Transport V by b>=0 further odd returns and delete one,
  calling the result B. For any two such disjoint date intervals,
  uniformly in the same b, ||B||_1 -> kappa(1-rho),
  ||B-B'||_1 -> 2 kappa delta_e and the overlap of positive parts
  tends to kappa delta_c. With Y=3^n and 1<=w<=n, even bounded w,
  the sum over C of |sum_(y in C)V(y)-kappa d_C| is O_A(n^-A)
  for every fixed A>0. [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14133, L14170]
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof|_proof]]: Cut off the boundary term. Each fixed source eventually
occupies its cycle or a translated segment of its ray. After
grouping by component only omitted sources cost mass.

***

**An orbit moving to fresh sites leaves a different trace in
two disjoint windows from one traveling around a cycle.**

## Statement

Set $Sx=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers and
$M_j(y)=\sum_{S^jx=y}1/x$. Include every visit and all odd
starts. Write $P_Y$ for restriction to $y\le Y$ with zero
extension, $Q$ for deletion of site one, and $L$ for transport
along $S$ by summing over parents. Put
$$
 V=P_Y(M_{n+w}-M_n)/w,\qquad B=QL^b V,\qquad
 \kappa=\tfrac12\ln(4/3).
$$
Let $n,w\to\infty$ with $Y\le3^n$ and $Y/(3/2)^{n+w}\to\infty$.
For a component $C$ use the uniform law $\pi_C$ on its odd
cycle, or on positions $n,\ldots,n+w-1$ on a fixed escaping
odd ray. Its density $d_C$ counts all positive starts. Then
$$
        \left\|V-\kappa\sum_C d_C\pi_C\right\|_1\to0 .
$$
For disjoint windows and the same integer $b\ge0$, uniformly,
$$
 \|B\|_1\to\kappa(1-\rho),\qquad
 \tfrac12\|B-B'\|_1\to\kappa\delta_e,\qquad
 \sum_y\min(B(y)^+,B'(y)^+)\to\kappa\delta_c.
$$
Here $\rho,\delta_e,\delta_c$ count visitors to one, escapes
and attraction to other cycles. For $Y=3^n$ the sum by component
has error $O_A(n^{-A})$ in first norm for every $A>0$ and
$1\le w\le n$. The rate applies to these totals only.

## Standing

Proved, tier 0. Derived from the source expansion and checked
against [[../library/subbarao_2026_two_windows_of_inverse_mass/theorem_3_1|Subbarao, Theorem 3.1 and §7.1]]
and the [[../library/subbarao_2026_two_windows_of_inverse_mass/theorem_4_1|estimate for invariant sets]].
The same quantitative argument works for all $1\le w\le n$.
See `mass_windows` in `paper/parts/p04_backward_tree/inverse_mass.tex`.
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|The summable source construction]]
gives both the flux and decay. The
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|positive density of each component]]
turns a vanishing limit into a universal assertion.

## How to verify

Do not sum the uncut boundary over all sites. Check that each
fixed source stays below the cutoff at all dates for large $n$.
In the comparison the same shift preserves disjointness of
the two ray segments.

## Roadmap

[[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|The start cutoff]] makes the two measurements
finite. No bound here forces either exceptional density to vanish.
