---
name: theory/g1_tower/L3741_odd_window_collisions
desc: All collisions involving an all-odd lag window have a quadratic total bound; integer partners must be expansive and retain one exact combined-word source equation.
tags: []
sources: []
id: L3741
statement: |
  Let N>=1, a>=3 be odd, c in {-1,1}, and x_0,...,x_(N-1) be distinct positive
  integer states of one shortcut orbit, with the odd branch (a*x+c)/2.
  For p>0 let c_p(d) count starts t<N-p with x_(t+p)-x_t=d, and let
  X=sum_(p,d)c_p(d)(c_p(d)-1). Count ordered pairs. Let R_p count
  all-odd length-p windows and let X_run count the collision pairs
  in which at least one window is all odd. Then
  X_run<=N(N-1)-2 sum_p R_p<=N(N-1).
  Each difference bucket contains at most one occurrence of each parity word.
  A partner colliding with a nonconstant all-odd p-window, with o odd
  steps, must satisfy a^o>2^p. If two colliding windows start t<s,
  q=s-t, their affine maps are (A*x+B)/2^p and (A1*x+B1)/2^p,
  and the intervening map is (R*x+D)/2^q, then
  [2^q(A-2^p)-R(A1-2^p)]x_t=(A1-2^p)D+2^q(B1-B).
  The coefficient of x_t is odd and nonzero. For ternary prefixes,
  if M_N=integral log(1+|sum_(t<N)s^t u^x_t|^2)<=H with H>0,
  the other-window collisions satisfy
  X_other>=N^2 I(N)/(2H)-2N^2+3N/2,
  I(N)=((N+1)/N)^2 log(N+1)-3/2-1/N.
  This is a necessary condition, not a cofinal mass upper bound.
status: proved
tier: 0
depends_on: [L3715]
created: 2026-10-28T07:45:00Z
updated: 2026-10-28T08:09:37Z
---

# theory/g1_tower/L3741_odd_window_collisions

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3741_odd_window_collisions/_proof|_proof]]: Word injectivity bounds every run-involving collision, while integrality excludes contracting partners and keeps the exact original-source equation.

[[theory/g1_tower/L3741_odd_window_collisions/evidence/_index|evidence/]]: Exact same-word and combined-word checks on 240 nested complete integer cuts, including signed and quinary controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the uniform count and integer partner restriction. The
[evidence](evidence/_index.md) checks literal source prefixes and controls;
it supplies no independent tier or assertion about an infinite H1 orbit.

**Dependency roles.**
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715 supplies the logarithmic-mass lower bound used only in the necessary-condition corollary]].

**Roadmap.** The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|full mixed source construction]]
must still bound cumulative original mass. Odd-run involvement alone
cannot supply the required fourth-moment excess; higher signed mixed
correlations and correlations between other windows remain available.
