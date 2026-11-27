---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget
title: "A permanent source charge for the joint mixed budget"
desc: "Pay both endpoints once, close the retained bank in scale, and bound the first moment of its full dissipation; the arithmetic source-dependent estimate remains open."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T19:16:50Z
---

# A permanent source charge for the joint mixed budget

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/arithmetic_incidence|arithmetic_incidence]]: An exact word-root formula and a critical-scale energy bound give a necessary aggregate incidence condition, while positivity and suffix shortcuts fail on explicit complete sources.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/controls|controls]]: Complete full-pd sources refute finite contraction rules, while persistent late mass forces a permanent source charge and a paid first-moment budget.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|evidence/]]: Portable integer and rational checks for endpoint payment, shifted-cycle witnesses, coupled parity windows, scale dissipation and persistent source charges.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/grid_payment|grid_payment]]: A spatial-span condition makes a dyadic grid exact for the entire mixed Gram form; the ternary height factor guarantees eventual resolution but not a mass estimate.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed_tail/]]: A source-cutoff signed estimate and joint phase products retain the original arithmetic gap after exact periodic payments and decisive controls.

***

The target is L528 for one positive integer n, never a changing family of completed seeds or a generic two-adic source. Write x_t=T^t(n), F_N=sum_(t<N)s^t u^(x_t), and M_N=integral log(1+|F_N|^2). A full pd time k obeys d_(k+h)<=d_k+floor(2h/3) for every h>=0, where d_t=v2(x_t+1). H2(V) supplies cofinally many such times with d_k<=V. Measures and norms use the original normalized time and spatial circles.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|retained-bank construction]] defines the support, all original correlation counts, and the bank V_(j,r). Its old columns keep their original coefficients. Define the scale closure

    Vhat_(j,r)=span_(0<=k<=r)V_(j,k).

It remains a subspace of the current original coherent support, nested in cut and scale. These are prescribed spaces determined by the original history; no optimal choice of arbitrary frequencies is smuggled into the supplier.

## Complete sketch and standing

1. Keep the exact parity split F_N=E_N(s,u^2)+u O_N(s,u^2) and the complete successor

       Q_N=s[E_N(s,u)+u^2 O_N(s,u^3)]
          =F_N+s^N u^(x_N)-u^n.

   Each monomial comes from the same original source. Full shallow membership is tested on its entire future. This is a held identity, including both endpoints.
2. Minimize ||1-q||^2+lambda||Q_N q||^2 in Vhat_(j,r), with lambda=4^(-r), obtaining w_(j,r). The full squared norm couples the two parity branches and all their time and spatial phases. [[theory/g2_divergence/L4819_two_endpoint_variational_payment/_index|L4819 pays the original-versus-successor comparison]] by at most 10/3 after summing all scales. It bounds the whole M_N, hence includes both source-phase components without requiring their signed correction to be positive.
3. At fixed cut let Delta_r=w_(r-1)-w_r. [[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 decomposes Delta_r into three nonnegative, fully coupled terms]]: regularization of the previous trial, reoptimization in its old space, and enlargement to the new space. This is a proved finite identity, not a positivity assertion for separated parity terms.
4. Put L=ceil(log_4 N), J=L+ceil(log_4(L+1))+2, and T_N=sum_(1<=r<J)r Delta_r. The same result pays the final weighted row and the remaining scale tail, giving

       M_N<=log(4)(T_N+13/3)+1/(16(L+1)).

   The 13/3 pays both endpoint monomials and the final scale row. No difference of two upper mass bounds is used as an increment bound.
5. **[GAP 1: joint credit]** On one H2(V) history find unbounded cuts with sup T_N finite. Equivalently, prove the source-charged Schur estimate below. Neither positivity of Delta nor the three-quarter height factor supplies this bound.
6. Conditional on GAP 1, bounded M along these cuts invokes [[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405's boundedness consumer]], using [[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404's rationality input]]. Their focused examination was refutation-failed and ungraded; they remain author-recorded tier 0. Conversely a bounded H2 history satisfies the bank bound by L4820's inherited periodic trial. Thus the supplier has the same truth value as L528 on this class relative to the retained consumer. It is not a weaker keystone.

## The joint Schur corrector

Use any independent basis 1,phi_1,... of Vhat with the other columns mean zero. In the full weighted Gram matrix write

    G=(c,b*; b,H),   c=1+lambda N,   t=b*H^(-1)b.

The unweighted term is the actual inner product of the columns. It need not be an identity. Positivity gives 0<=t<c; the quadratic minimum is

    w=1-1/(c-t).

The optimized constant cost is g=N/(N+4^r)=1-1/c. Consequently

    gamma=g-w=1/(c-t)-1/c=t/[c(c-t)]>=0.                 (1)

For the constant-only bank take t=gamma=0. The formula is invariant under a change of mean-zero basis. All four predecessor-parity terms are combined in b and H before inversion. This gamma is not the old signed source-phase correction C_N=W_N-M_N.

The precise open statement is [[theory/g2_divergence/L4822_source_charged_joint_schur_supplier/_index|L4822]]:

    sum_(r<J_j) gamma_(j,r)
      >=sum_(r<J_j) N_j/(N_j+4^r)-C(n,V).               (2)

The constant may depend permanently on n and V. The baseline is log_4 N+O(1); equation (2) asks the joint credit to pay it up to a finite allowance. By (1), this is exactly bounded sum w. By the paid final-row identity, it is equivalent to bounded T_N. This re-expression enables a positive Schur-block calculation and a positive first-moment calculation; it does not reduce the logical difficulty of the missing arithmetic theorem.

[[theory/g2_divergence/L4821_persistent_source_mass_lower_bound/_index|L4821 proves that the source charge cannot be replaced by a source-dependent delay]]. An arbitrarily long completed halving prefix retains positive logarithmic mass at every later cut. No explicit sufficient C(n,V) for an unbounded H2 history is known.

## What remains to construct

The next operation is a source-dependent estimate of the full form (1), or equivalently of the weighted sum of all three terms in Delta. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed-tail and phase-product construction]] specifies a permanent cutoff from the original integer and an exact packet density for joint products. L4824 proves its periodic and completed-family payments; L4828 remains open for every actual H2 source. L4825 excludes uniform nonzero-return averages, while L4826 gives an all-degree product ceiling at one original cut. These exclusions do not reject the joint product construction across later windows.

The arithmetic estimate must exploit exact forcing and the entire shallow history beyond the height estimate. L4827's fixed non-orbit already has full shallow support, the ternary height bound and lattice Z^2, yet its logarithmic masses diverge. L4823's finite-cylinder genericity varies the source and therefore supplies no barrier against a permanent C(n,V). The original-source joint estimate remains unrefuted; its coefficient-density payment is still missing.

The controls in [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/controls|the finite and persistent source tests]] reject forgetting the source, dropping the final weighted row, or summing separated parity energies. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/arithmetic_incidence|Shifted-cycle incidence]] gives an exact necessary collision concentration and identifies the false suffix and positivity shortcuts. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/grid_payment|Exact spatial-grid lifting]] isolates the three-quarter versus five-quarter arithmetic distinction while explaining why it provides no value contraction.

The finite identities and bounded-source converse apply to signed-three and quinary positive cycles. A valid ternary supplier must preserve those controls. The quadratic and formal non-orbits cannot use the endpoint lemma: their internal forcing errors remain in the polynomial. No numerical quadrature decides any retained inequality.
