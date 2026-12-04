---
name: theory/models_computation/L7970_finite_shadow_good_times/_proof
desc: |
  Count the increasing suffix minima, bound their geometric tails and
  telescope the exact affine shadow identity.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# theory/models_computation/L7970_finite_shadow_good_times/_proof

***

Use the notation of
[[theory/models_computation/L7970_finite_shadow_good_times/_index|L7970]].
Set f_j=S_j-uj and M_j=min_(j<=h<=N)f_h. The sequence M_j is
nondecreasing. If M_(j+1)>M_j, then M_j=f_j, so j is a good
index. Also

    0<M_(j+1)-M_j<=f_(j+1)-f_j<=alpha-u.

Since M_0<=f_0=0 and M_N=f_N>=(r-u)N, there must be at least
(r-u)N/(alpha-u) positive increments, and hence at least that many
good nonterminal indices. In particular the earliest good index has
distance at least that much from N.

At a good j, for 0<=ell<=N-j,

    P_(j+ell)/P_j>=2^(u ell).

The finite shadow is thus bounded by the geometric sum

    epsilon_j <= (1/3)sum_(ell>=0)2^(-u ell)
              =1/[3(1-2^(-u))].

Finally the affine recurrence gives

    x_(n+1)/P_(n+1)-x_n/P_n=b_n/(3P_n).

Here b_n=0 makes both sides zero, and b_n=1 uses
P_(n+1)=3P_n/2. Summing to j and adding the remaining finite
tail proves x_j+epsilon_j=theta_N P_j. No integrality, parity
realization or infinite-tail passage occurs in this proof.

The [[research/record_depth_duality/finite_shadows|research account]]
explains why the varying theta_N leaves the fixed-source FAST gap.
The [[research/record_depth_duality/evidence/_index|finite checker]]
uses exact rational powers, including under optimized Python; it does
not turn the finite statement into a bounded-infinite-shadow assertion.
