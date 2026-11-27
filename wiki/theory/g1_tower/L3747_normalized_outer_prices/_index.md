---
name: theory/g1_tower/L3747_normalized_outer_prices
desc: "Exact normalization prices separate the finite outer construction from its open source estimate; the raw two-branch weight fails on the ordinary period-two cycle."
tags: []
sources: []
id: L3747
statement: |
  Fix one positive integer shortcut orbit x_t with odd multiplier a>=3
  and toll c in {-1,1}. Put F_N(s,u)=sum_(t<N)s^t u^x_t,
  V_N=1+|F_N(s,u^2)|^2 and M_N=integral log V_N on normalized Haar T^2.
  For every strictly positive trigonometric polynomial W, the time outer
  factor b_W with |b_W|^2=1/W and b_W(0,u)>0 gives
  h_W=exp((integral log W)/2)b_W, with integral log h_W(0,u)=0 and
  complete energy exp(B_N(W)), where
  B_N(W)=integral log W+log integral(V_N/W)
  =M_N+log integral(V_N/W)-integral log(V_N/W).
  Its minimum over W is M_N, attained precisely for W proportional to V_N.
  For P_(N-1)=sum_(t<N-1)s^t u^(2x_(t+1)) and W_c=1+|P_(N-1)|^2,
  M_N<=B_N(W_c)<=M_N+2log((3+sqrt(5))/2).
  The correction and its time Taylor approximations are parameter-Hardy
  functions, not necessarily bidisk polynomials. For the actual source 4
  at N=2, the respective complete minima are (3+sqrt(5))/2 and 3.
  For the actual ternary cycle n=1 and raw weights
  W_m=1+|F_m(s,u)|^2+|F_m(s,u^3)|^2, m=N or N-1,
  the complete energy exp(B_N(W_m)) is Theta(log N) as N tends to infinity,
  while the periodic multiplier 1-s^2 has energy six for every N>=2.
  Consequently B_N(W_m)-M_N=log log N+O(1), including odd cuts.
status: proved
tier: 0
depends_on: [L3746]
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3747_normalized_outer_prices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3747_normalized_outer_prices/_proof|_proof]]: The literal source identity, time Jensen and an outer factor give the exact normalized price and a bounded coupled-weight gap, with a strict scope distinction from bidisk normalization.

[[theory/g1_tower/L3747_normalized_outer_prices/evidence/_index|evidence/]]: Exact coefficient identities charge the terminal term and retain signed and quinary periodic multipliers; the full Haar growth estimate is analytical.

[[theory/g1_tower/L3747_normalized_outer_prices/periodic_failure|periodic_failure]]: A positive-measure family of phase scales forces logarithmic complete raw energy on source 1, although its periodic multiplier has energy six.

***

**Standing.** Author-recorded, tier zero. The [price proof](_proof.md)
and [cycle calculation](periodic_failure.md) give the complete arguments.
There is no independent review or uniform H1 conclusion.

**Dependency roles.** [[theory/g1_tower/L3746_reference_cost_and_outer/_index|L3746 supplies the common time outer construction and full-norm convention]].
The general positive-weight price and coupled-source comparison are proved
here with that convention. The [exact evidence](evidence/_index.md) checks
source identities and complete periodic products; the asymptotic integral
estimate is the mathematical proof, not a finite numerical inference.

## Roadmap

The finite identities and raw-weight failure are closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/reference_cost|same-source H1 sketch]] still requires a
cofinal bound on the coupled price, equivalently on the original mass.
No implication from a bounded Jensen gap to bounded mass is asserted.
