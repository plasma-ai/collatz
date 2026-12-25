---
name: theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits
desc: |
  As the maximal expected occupation M grows through finite
  values, a shifted walk gives the first-visit mass with
  uniform error o(M). For finite sets the largest unshifted
  error divided by M tends to ln(4/3)/2 times the supremum
  of the densities of escaping components.
tags: []
sources: []
id: L14522
statement: |
  Use T(2r)=r, T(2r+1)=3r+2 on positive integers. For an odd
  target y let P(y) be all positive starts visiting y, of
  density d(y). On P(y) set v(x)=(j,e), the odd and even
  departure counts up to the first visit, and D(x)=3^j x/(2^(j+e) y).
  Set s_y=v(min P(y)). Write mu_y for the weak limit of
  sum_{x in P(y), x<=X} delta_{D(x)}/X. On Q=Z_(>=0)^2 start W
  at zero with independent increments (1,g-1), P(g=k)=2^(-k)
  for k>=1. For any subset A of Q and u in Q put
  U_A(u)=E sum_{j>=0} 1_A(u+W_j), M=sup_u U_A(u).
  Write Phi_y(A,u) for the sum of delta_{D(x)}/x over odd x
  in P(y) with u+v(x) in A. Put c=ln(4/3)/2 and take norms
  as suprema of absolute mass on intervals. As finite M tends
  to infinity, sup_{y odd,u} ||Phi_y(A,u)-c U_A(u+s_y) mu_y||
  is o(M). For fixed odd y prime to three the supremum over u
  of the total mass is comparable with M for all A, even when
  infinite, and its ratio to M tends to c d(y) as finite M grows.
  Along every sequence of finite A with M tending to infinity,
  sup_{y odd,u} ||Phi_y(A,u)-c U_A(u) mu_y||/M tends to c times
  the supremum of the natural densities of escaping meeting
  components, or zero if there are none. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14158, L14169]
created: 2026-12-24T03:24:56Z
updated: 2026-12-24T03:24:56Z
---

# theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits/_proof|_proof]]: The signed coefficients are concentrated near the shift
from the least visitor. Bounded changes of the starting
point have negligible effect on large occupation sums.

***

Use the shortcut map $T(2r)=r$, $T(2r+1)=3r+2$. At a first
visit to an odd target $y$, we count the odd and even departures
separately. An arbitrary subset of the count plane can select,
for instance, a single depth, several durations or a union of
widely separated regions.

## The walk

Write $Q=\mathbb Z_{\ge0}^2$. Start $W$ at zero with independent
increments $(1,g-1)$, where $\Pr(g=k)=2^{-k}$ for $k\ge1$.
For $A\subseteq Q$ and $u\in Q$ put

$$
 U_A(u)=\mathbb E\sum_{j\ge0}\mathbf1_A(u+W_j),\qquad
 M(A)=\sup_{u\in Q}U_A(u).
$$

Every nonempty set has $M(A)\ge1$. For a finite set,
$M(A)$ is at most the number of distinct first coordinates.

## Counting first visits

Write $P(y)$ for all positive starts that reach $y$, including
$y$. For $x\in P(y)$ let $v_y(x)=(j,e)$ count odd and even
departures before the first visit. Set

$$
 D_x^{(y)}=\frac{3^j x}{2^{j+e}y},\qquad
 s_y=v_y(\min P(y)),\qquad
 \Phi_y(A,u)=\sum_{\substack{x\in P(y),\ x\ {\rm odd}\\
                              u+v_y(x)\in A}}
                  \frac{\delta_{D_x^{(y)}}}{x}.
$$

The weak limit of the sum of $\delta_{D_x^{(y)}}/X$ for
all $x\in P(y)$ through $X$ is $\mu_y$, of mass $d(y)$, the
visitor density. Write $\|\nu\|_I=\sup_J|\nu(J)|$ over real
intervals, including the line and singletons, with all endpoint
conventions. Put $\kappa=\ln(4/3)/2$.

As $M=M(A)$ tends to infinity through finite values,

$$
 \sup_{y\ {\rm odd},\,u\in Q}
 \|\Phi_y(A,u)-\kappa U_A(u+s_y)\mu_y\|_I=o(M).
$$

For each fixed positive $y$ prime to six,

$$
 \sup_{u\in Q}\Phi_y(A,u)(\mathbb R)\asymp_y M(A)
$$

for every $A$, with both sides infinite if $M(A)=\infty$.
The ratio tends to $\kappa d(y)$ as finite $M$ grows. For
odd $y$ divisible by three the only odd visitor is $y$.

## Omitting the shift

Two starts belong to the same component if their forward orbits
intersect. An escaping component $C$ consists of starts tending
to infinity. Write $d_C$ for its natural density. Along **every**
sequence of finite $A$ for which $M\to\infty$,

$$
 \frac1M\sup_{y\ {\rm odd},\,u\in Q}
       \|\Phi_y(A,u)-\kappa U_A(u)\mu_y\|_I
       \longrightarrow \kappa\sup_{C\ {\rm escaping}}d_C .
$$

The empty supremum on the right is zero. Every escaping component
has positive density. Thus the limit is zero exactly when all
positive orbits are bounded. This does not exclude other cycles.

## Related results

[[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_index|L14519]]
gives the scalar comparison for target five. Its comparison of
expected future visits works for every fixed displacement. Here
we use the counts from the least visitor to allow the target to
vary, keep the mark and compute the error of omitting the shift.
The corresponding result in the paper is `odd_occupation` in
`paper/parts/p04_backward_tree/odd_first_visits.tex`.
