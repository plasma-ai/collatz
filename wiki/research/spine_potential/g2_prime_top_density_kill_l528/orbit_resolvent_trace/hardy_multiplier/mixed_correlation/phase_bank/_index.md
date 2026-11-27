---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank
title: "Retained phase banks for the mixed mass supplier"
desc: "Separate spatial groups and retained lag cutoffs give a complete finite mass budget; the open supplier is a signed original-source estimate across windows and regularization scales."
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T17:05:33Z
---

# Retained phase banks for the mixed mass supplier

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|evidence/]]: Integer and rational checks reconstruct collision transport, collapsed-cycle failures, grouped filters, retained windows and complete finite mass bounds.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/finite_controls|finite_controls]]: Completed sources, infinite-future glide certificates, quotient prefixes and phase-sensitive counterexamples delimit the retained bank without replacing the fixed ordinary source.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|source_budget/]]: Pay both endpoints once, close the retained bank in scale, and bound the first moment of its full dissipation; the arithmetic source-dependent estimate remains open.

***

The target is L528. Fix one positive integer n and its entire shortcut
history x_t=T^t(n), where T(x)=x/2 for even x and (3x+1)/2 for odd x.
Write d_t=v2(x_t+1). A full pd time k satisfies
d_(k+h)<=d_k+floor(2h/3) for every h>=0; H2(V) means cofinally many
such times have d_k<=V. All measures below are normalized torus measures.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|source-budget refinement]]
closes this prescribed bank under earlier scales, pays both endpoints once per
cut, and reduces the full mass estimate to a positive first scale moment.
Its joint Schur supplier retains a permanent source-dependent charge: completed
halving histories show that an arbitrarily late start cannot make that charge
seed-independent. The original retained-bank formulation below remains valid.

The end-to-end argument is:

1. Retain the exact original graph F_N(s,u)=sum_(t<N)s^t u^(x_t),
   its mass M_N=integral log(1+|F_N|^2), and every prefix identity
   s L F_N=F_N+s^N u^(x_N)-u^n. Both endpoint monomials are fixed
   by this source, as are every shallow restriction and parity split.
2. Use the positive quadratic form
   Lambda_(N,lambda)(q)=||1-q||^2+lambda||F_N q||^2. The exact
   variational identity bounds kappa_N(lambda)=integral
   lambda|F_N|^2/(1+lambda|F_N|^2) by any such trial. This pays the
   entire original mass, including both source-phase components.
3. At each scale lambda_r=4^(-r), form the spatially separated
   correlation groups defined below. Retain all older groups with
   their original coefficients, giving a nested bank. Its exact
   minimum v_(j,r) has a complete finite-window identity and yields
   M_(N_j)<=log(4)sum_(r<J)v_(j,r)+N_j4^(-J).
4. **[GAP 1: PB]** Find unbounded cuts N_j and J_j with
   N_j4^(-J_j)<=1 such that sup_j sum_(r<J_j)v_(j,r)<infinity.
   This is the open arithmetic supplier
   [[theory/g2_divergence/L4817_retained_bank_mass_supplier/_index|L4817]].
   The constant may depend on n and V. The exact signed Schur
   expansion below does not bound that sum.
5. Conditional on PB, M_(N_j) is bounded. The retained
   [[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405 consumer]]
   with [[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404]]
   forces boundedness. Both consumers remain author-recorded tier 0
   with a focused refutation-failed, ungraded examination. Conversely
   every bounded H2 history satisfies PB by the explicit periodic
   trial below. PB is therefore equivalent to L528 on the actual
   H2 class relative to these consumers, not a weaker keystone.

## The prescribed bank

Put H_(N,r)=min(N-1,max(ceil(log_2(N+1)),2^r)). A positive lag
frequency (h,delta), h<=H_(N,r), is eligible when
delta=x_(t+h)-x_t occurs at two or more full pd starts t<N-h of
depth at most V. S_(N,r) contains zero, these frequencies, and
their negatives. In contrast, a_N(h,delta) counts **all** ordered
original graph pairs with that lag and difference. It is not a count
restricted to shallow starts.

For each spatial difference delta and each cutoff

```text
L in {H_(N,r), min(H_(N,r),2^r)} union {2^k: 2^k<=H_(N,r)},
```

use the real, mean-zero column

```text
Phi_(N,delta,L) = sum_(1<=h<=L,(h,delta) in S_(N,r))
    a_N(h,delta)[s^h u^delta+s^(-h)u^(-delta)].
```

Along cuts N_j let V_(j,r) be the span of 1 and every column
introduced through cut j. Old columns keep their coefficients.
Remove exact linear dependencies, but do not overwrite old columns
with reweighted versions. Then V_(j-1,r) is contained in V_(j,r),
which is contained in the full coherent space of
[[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807]].
The space of current groups alone is not asserted to be nested.

In an independent basis 1,phi_1,...,phi_d the actual Gram matrix is

```text
G_ij=<phi_i,phi_j>+lambda_r<F_N phi_i,F_N phi_j>,
q=G^(-1)e_0,    v=1-(G^(-1))_00.
```

The first term must not be replaced by an identity matrix for this
nonorthogonal bank. The full coherent cost b and current grouped
cost beta_group satisfy kappa<=b<=v<=beta_group<1.

## Paid windows and parity cross terms

[[theory/g2_divergence/L4816_retained_phase_bank_budget/_index|L4816 proves the finite bank budget]].
On A=N_(j-1)<B=N_j, reoptimize the old bank at B before adjoining
new columns. If q_A,q_o,q_B are the old minimizer, reoptimized old
minimizer and new minimizer, respectively, then

```text
v_B-v_A=T-K_old-Gamma,
T=lambda[||(F_B-F_A)q_A||^2+2 Re<F_A q_A,(F_B-F_A)q_A>],
K_old=||q_A-q_o||_(G_B)^2,    Gamma=||q_o-q_B||_(G_B)^2.
```

With Gram blocks A_o,K,D on independent old and new coordinates,
Sigma=D-K* A_o^(-1)K, z=K* A_o^(-1)e_0, and Gamma=z*Sigma^(-1)z.
Stars denote adjoints. Every matrix is formed from the same F_B.

The parity substitution is exact and has been made, rather than
left as an unspecified operation. For monomial old/new coordinates,

```text
K=K_ee+K_eo+K_oe+K_oo+K_src-K_term.                    (1)
```

The four parity kernels count ordered pairs in the successor graph
sum_(t<B)s^t u^(x_(t+1)), labeled by their two predecessor parities.
For positive lag h, the source and terminal kernels are

```text
a_src(h,delta)=1_(delta=x_h-x_0),
a_term(h,delta)=1_(delta=x_B-x_(B-h)),
```

with reflection at negative lag. At lag zero both are 1_(delta=0)
and cancel. To prove (1), for each h subtract the initial pair and
add the terminal pair when shifting the h-lag autocorrelation one
time step. Explicitly, if A_(B,h)(u)=sum_(t<B-h)u^(x_(t+h)-x_t),

```text
A'_(B,h)=A_(B,h)-u^(x_h-x_0)+u^(x_B-x_(B-h)).         (2)
```

Split the successor pairs by their two original parities. Their
differences are given by the local formulas on the control page.
This proves every coefficient in (1), including both endpoints.
A nonorthogonal feature bank adds the known cross matrix
K^I_ij=<phi_i,phi_j>; it must be included as a seventh piece.
Equivalently project new columns off the old space in unweighted
L2 before (1). This is a change of coordinates in the same bank.

Apply all pieces to the same q_o, incorporating the terminal minus
sign into its vector. With z=sum_i z_i, exactly

```text
Gamma=sum_i z_i*Sigma^(-1)z_i
        +2 Re sum_(i<j)z_i*Sigma^(-1)z_j.              (3)
```

The same full Sigma occurs in every term. The mixed sum is signed.
On source 1, A=8,B=16,r=2, the actual gain is less than three
quarters of the sum of separate energies; its ee/eo cross term is
exactly -329744040/81814135397. The exact evidence checks this and
26 other windows/scales, including source 27 windows with positive
total mixed sum but negative individual cross terms. Both endpoints
of the stated source-1 window are full pd. Omitting the mixed sum
is therefore a false proposed lower payment, even on an allowed
ordinary cycle. A source-dependent signed multi-window estimate
remains possible and is exactly what PB requires.

## Why the bank is retained

[[theory/g2_divergence/L4814_matched_phase_collapse_failure/_index|L4814]]
rules out collapsing all eligible correlations to one matched
direction: its cost tends to 1 on the cycle 1,2 at every fixed r.
A stronger repair first centers the new columns against the old
bank and uses the direction z. Its paid gain is
||z||^4/(z*Sigma z). But
[[theory/g2_divergence/L4815_centered_birth_collapse_failure/_index|L4815]]
proves that over long source-1 windows from A=4 this gain tends
to zero, whereas the separated pair (2,0),(-2,0) keeps gain
tending to 2/(3+4lambda). Thus a large collision count, or even
centering before a single direction, loses necessary information.
Retaining independent spatial groups and scale cutoffs removes
these particular failures and makes a legitimate window telescope.

If the original H2 history is bounded with minimal preperiod K and
period p, the current zero-spatial column with cutoff L=2^r gives
q=1-Phi_0/(2 sum a_j), a_j=N-K-jp. Its finite product retains every
terminal factor 1-s^(p*l). The proof in L4816 gives, uniformly,

```text
v_(j,r)<=(2K+2p+2)2^(-r).
```

This permits all bounded signed and quinary positive cycles with
H2(V). K,p enter this proof only; no unknown source is presumed
periodic. The bank construction itself does not need them, though
membership in its full-pd support refers to the entire actual future.

## Exact remaining arithmetic input

PB is equivalently a uniform bound for the finite signed sums

```text
sum_(r<J_m)[v_(0,r)+sum_(1<=j<=m)(T_(j,r)-K_(j,r)-Gamma_(j,r))].
```

Substituting (3) specifies the mixed expression to be estimated.
The missing statement is an upper bound for this complete debt
derived from exact ordinary-integer forcing and all full shallow
restrictions. No separate column-size estimate supplies it.
The initial source charge, changes of shallow membership, both
endpoints and new scale rows remain costs to pay. If
U_(j,J)=log(4)sum_(r<J)v_(j,r)+N_j4^(-J), the bound for an increment
is U_B-L_A for a certified L_A<=M_A, not U_B-U_A alone. One may
take L_A=log 2. Initial slack U_A-L_A must be retained.

The weaker total-scale formulation avoids imposing exponential
pointwise decay as a necessary input. It does not avoid the energy
requirement of
[[theory/g2_divergence/L4818_selected_correlation_energy_requirement/_index|L4818]]:
b is nonincreasing in r, and a bounded scale sum forces its
critical-scale value toward zero and order N^2 selected correlation
energy. That condition is necessary, not sufficient.

The normalized inherited displacement has factors 3/4 for ternary
and 5/4 for quinary. The
[[theory/g2_divergence/L4813_collision_transport_lifetime/_index|actual-source Gram-norm counterexample]]
rules out converting this directly to norm gain. No ternary
distinction sufficient for PB has yet been supplied. The finite
bank algebra works for both controls, as it should. Every cut keeps
the same ordinary u^n; a sequence of completed seeds, formal tape,
generic 2-adic source or independent-phase mean cannot replace it.

The next attempted estimate must use (3) jointly across retained
groups and windows and must survive the exact cycle cancellation
above and the source-27 mixed signs. The construction, bounded
converse and first tests are complete; the signed arithmetic
estimate is open. Neither L528 nor the original coherent supplier
L4812 is proved or refuted.
