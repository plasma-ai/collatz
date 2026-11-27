---
name: theory/g2_divergence/L4566_inverse_depth_credit_bound/_proof
title: "An inverse-price credit bound for the full depth potential \u2014 proof"
desc: "Complete author-recorded argument with exact hypotheses and remaining scope."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# An inverse-price credit bound for the full depth potential — proof

***

This proves [[theory/g2_divergence/L4566_inverse_depth_credit_bound/_index|the displayed claim]] at author standing.

Put a=6/5, R=3/2 and Phi(D,d)=a^D(1+R^d)/2. For the full envelope, D_i=max(3d_i,D_(i-1)-2). All clocks and states in the proof refer to the given literal inverse word.

The estimate concerns the bare depth potential. The ternary-content
factor g(x)=3^v3(x+1), whose instantaneous recharge can be arbitrarily
large, is absent. The inverse word must still be literal.

Let its states be (D_i,d_i), its prices lambda_i>0, and fix a finite prefix
0<=i<=N. Set

    H=max_{0<=j<=N}lambda_j,  v_j=lambda_j/H,
    S_N=sum_{j=0}^N 1/lambda_j,
    C_0=max(R^{d_0}a^{D_0}, R^{ceil(12d_0/5)}).

Then for every i<=N,

    v_i^3 Phi(D_i,d_i)
       <= C_0 (H sum_{j=0}^i 1/lambda_j)^{9/10}.         (7)

This is a full-word estimate, including all even excursions. The running
maximum H is an explicit input, not an assumed constant across roots.

To prove it, note first the exact numerical inequalities

    a^15 < R^7,   a^4 > 2.                               (8)

Every uninterrupted inverse odd run multiplies price by 1/R and increases
d by one. The initial run may start at d_0; every later one starts at zero.
Thus R^{d_j} <= R^{d_0}/v_j. Also lambda_i/lambda_j<=2^{i-j}, since every
inverse multiplier is at most two. The depth recurrence unrolls as

    D_i=max(D_0-2i, max_{1<=j<=i}[3d_j-2(i-j)]).

For each term in the inner maximum, (8) gives

    a^{3d_j-2(i-j)}
      <= R^{7d_0/5} v_i^{-1/2} v_j^{-9/10}.

Use (1+R^{d_i})/2<=R^{d_i}<=R^{d_0}/v_i and multiply by v_i^3.
The initial term is at most R^{d_0}a^{D_0}; every inner term is at most
R^{12d_0/5} (min_{j<=i}v_j)^{-9/10}, since v_i^{3/2}<=1.
Finally 1/min v_j <= sum 1/v_j proves (7).

The normalized price ratios and H times the reciprocal sum in (7) are
rational: the common initial price cancels. The exact evidence checks
tenth powers at every vertex of the nine complete-price words described
in the finite-test page. Both comparisons in (8) are rational
inequalities. No numerical logarithm argument is used.

`depth_price_pole_check.py` additionally checks (7) on the eight retained
original-source inverse words for input 1173343695007 and companion
938243579647, and on L4515's separate expensive-excursion word. It replays
the literal words directly, with all original input prefix multipliers;
it does not rerun their inverse-tree searches. The root normalization uses
the exact endpoint ratio, not the older positive-gap optimization. The
separate example retains starting price37179/16384, peak51/2 and ending
price139264/177147. These finite tests cover price peaks explicitly; no
uniform peak ceiling or cofinal occurrence is inferred.

For an ordinary inverse word starting at u, L4515 additionally gives

    S_N < (4u+2)/lambda_0.

If the root itself has normalized source budget (u+1)/lambda_0<=B, this
is less than 4B. Hence (7) has the valid consequence

    (lambda_i/H)^3 Phi(D_i,d_i) <= C_0 (4BH)^{9/10}.    (9)

This pays the whole-word increases using the inverse-price bank. It is
consistent with [[theory/g2_divergence/L4565_full_price_depth_obstruction/_index|L4565's unbounded gain]]:
there the reciprocal-price bank grows through the long cheap odd block,
and the original cost ceiling B grows with u. The present bound retains
H and assumes an existing word. Neither an affordable branch nor a future
shallow-depth exit follows.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|evidence owner]] identifies the finite checks and their limits.
