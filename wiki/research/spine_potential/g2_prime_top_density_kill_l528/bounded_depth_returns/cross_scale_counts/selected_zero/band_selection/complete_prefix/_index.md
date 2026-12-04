---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix
title: "Complete prefixes and a shared past-variance budget"
desc: |
  Exact canonical prefixes retain every guarded history and signed
  term; a shared variance identity isolates the open arithmetic supplier.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T22:06:32Z
---

# Complete prefixes and a shared past-variance budget

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/_index|evidence/]]: Rebuilt CRT cylinders, independent transported tails and rational
path estimates check the finite scope without cached success inputs.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/finite_tests|finite_tests]]: Complete bands through 91 retain signed compensation; frozen
current states, independent weights and coarse word budgets lose it.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|type_transfer/]]: Interior P5 occupancy and exact full-type phase sums expose the open interval-weighted joint estimate.

***

**Result and limit.** Complete past prefixes reduce each unresolved
selected count to at most four actual current/next-depth states.
The remaining dependence is one signed determinant. These determinants
share one exact past-tree variance budget per band, across all prefix
depths used by a modulus path. The uniform estimate on the resulting
future coefficients and marginal defect remains open, as do P5
exclusion and the unrestricted-H2 bridge. Closed results here are
author-recorded, with no independent verification asserted.

## End-to-end argument

1. Use the original complete ordinary F_b,P_b in I_b=[2^b,2^(b+1)),
   including forward terminal depth, positive oldest endpoint and
   current depth. Fix labels b_j=floor(12(3/2)^(j-1)), B=b_J.
   [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 gives eventual occupancy from one fixed infinite positive P5 source]].
2. Count literal selected edges e_j(m), where (a-p)/4=0 mod m,
   and ordered distinct-band pairs Psi_J(m)=sum_(i!=j)e_i(m)e_j(m).
   Every true zero edge persists. The
   [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|lacunary consumer]]
   gives (H_J)_2<=C J^2 2^(-B/180)+E_pair on paths of q=9,27
   blocks from m=4 through 2^ceil(19B/20).
3. [[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|L4969 uniquely owns each past integer and factors the count by its complete prefix]].
   The only raw multiplicities are terminal twins. All future word
   types and every canonical past completion remain inside each
   coefficient and weight. This is not a partition into separately
   estimated word-cost families.
4. [[theory/g2_divergence/L4970_p5_shared_past_variance/_index|L4970 retains the exact signed determinant and spends its variance only once across the path]].
   Its inequality below bounds the original error, including all
   cross-band terms and resolved zero mass.
5. **[GAP 1]** Prove that the right side of that inequality is o(J^2),
   or directly supply the stronger
   [[theory/g2_divergence/L4968_p5_lacunary_pair_block_bound/_index|linear allowance with one common block choice]].
   The nonvacuous finite tests pass, but no uniform estimate is held.
6. **[GAP 2]** Transfer a result to unrestricted H2 from one fixed
   positive source, or supply the
   [[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|rooted consumer's bound uniform in band and time horizons]].
   P5 exclusion alone has no held implication to L528. Directly
   transferring every shallow-pd return to the P5 grammar is false.

## The arithmetic input now isolated

For m=4*3^ell and each unresolved prefix pi, let W be its actual
two-row, two-column matrix: original current residue r=8,12 and next
inverse depth d=2,3. Write n_r,t_d,T for its row sums, column sums and
total, and Delta=W_82 W_123-W_83 W_122. Its exact child contribution is

```text
R_pi+(Delta/T)D_pi,
R_pi=sum_(r,d)(n_r t_d/T) A_(r,d)(3),
D_pi=A_82(3)-A_83(3)-A_122(3)+A_123(3).
```

The mixed difference D_pi vanishes unless the prefix odd cost is
exactly ell. With

```text
V_pi=Delta^2/(T t_2 t_3),
B_b=n_(root,8)n_(root,12)/|P'_b|,
Q_b(ell)=sum_(pi:K_pi=ell)(t_2 t_3/T)D_pi^2,
```

the whole canonical tree satisfies sum_pi V_pi=B_b. Thus all used
corrections C_b(ell) obey |C_b(ell)|^2<=V_b(ell)Q_b(ell), with
sum_ell V_b(ell)<=B_b. The current label is a bit of the original
ordinary p; pure terminal leaves make this exact budget possible.

At q=27 set e'=R+C using the actual sums above. At q=9, or at any
exactly evaluated band-step, set R=e',C=Q=0. For the L4967 weights
w_s=product_(t>s)q_t^(-1), define

```text
E_marg=sum_s w_s[Psi(R_s)-Psi(e(m_s))/q_s]_+.
```

Then

```text
E_pair <= E_marg
 +2 sum_(i!=j) sqrt(B_j sum_s w_s^2 R_(i,s)^2 Q_(j,s))
 +2 sum_(i<j) sqrt(B_i B_j max_s[w_s^2 Q_(i,s)Q_(j,s)]).       (PV)
```

This is a uniform algebraic inequality. Its right side is not proved
subquadratic. In particular B_b<=|P_b|/4 can still grow exponentially
in b. The desired input is an interval-sensitive estimate for the
weighted mixed future differences Q together with the actual marginal
slack. Replacing all actual past weights by word counts loses useful
slack even in the retained finite test.

## The zero interaction is retained

When every smaller band is resolved, put Z=sum_(i<J)N_(b_i) and
A0=Z^2-sum_(i<J)N_(b_i)^2. Then at q=27,

```text
M=(1-1/27)A0+2Z(R_J-e_J(m)/27),
Gamma=2Z C_J,
Psi(e')-Psi(e)/27=M+Gamma.
```

A0 is not bounded here. The variance estimate cannot remove a
persistent zero: even a zero variance budget can accompany a true
hit. Exact evaluation of a known-zero selected count is different;
divisibility then keeps that count zero at every later modulus.

There is also no route-exhaustion theorem from the diagonal alone.
For a general factorial count Phi=D+Off and contraction rho,

```text
Phi(child)-rho Phi(parent) >= (1-rho)D-rho Off(parent).
```

Along the path, exact telescoping gives
E=Phi_T-eta Phi_0+sum_s w_s[-delta_s]_+>=D-eta Phi_0,
where delta_s=Phi_(s+1)-rho_s Phi_s and eta=product_s rho_s.
These identities constrain a supplier; they do not prohibit arithmetic
control of its signed terms. For an ordinary bookkeeping example,
take F_b={2^b+8}, P_b={2^b+8+16t:0<=t<=26}, b=10,11.
There is one true zero in each band, but Psi(4),Psi(36),Psi(108)
are 1458,18,2. Both allowed defects are negative. These sets are
not asserted to be full P5 sets; they refute a history-free prohibition
only. Neither these identities nor small diagonal mass bound the
positive path error in reverse, or certify strict weakness against L528.

## Repairs, controls and the next link

The [finite tests](finite_tests.md) show why future types, tail types,
current states and next-depth dependence cannot be separated before
estimating signs. Both exact marginals alone and a broad weight cone
lose a real compensation. Keeping that dependence as a determinant,
then telescoping its variance over the literal past tree, repairs this
loss without paying a positive toll for every prefix.

The next construction is a bound on (PV) using the exact transported
tail interval and the full signed marginal expression. Its first tests
are the independent interval reconstruction, all six-band variance
certificates and complete path calculation in the finite evidence.
An invariant balance cone is not a held premise. The image interval,
binary current residue and remaining past budget must all be carried
through any proposed recursion. A free residue model does not count
the original integers.

The positive 3x-1 cycle z=4 survives as a resolved zero, and the 5x+1
ordinary-lattice examples skip bands. The original nonzero native
translations in bands 60,91,136 survive the selected phase. Their
full carries are replayed. No complete band-136 table is claimed.

For H2, the ordinary shallow-pd return
4090->3068->3452->3884->4370 has depths (1,2,2,2); its x endpoints
4089 and 4369 pass complete pd horizons 135 and 136. It cannot be
transferred unchanged into the P5 alphabet. An eventual extraction
from a fixed divergent orbit remains open, as does the alternative
rooted estimate. This is a separate obligation from (PV).

## Common intervals and a bilateral arithmetic input

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The full-type construction supplies an exact replacement occupancy predicate and explicit character recurrences for both sides]]. [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 retains every interior hit]] and [[theory/g2_divergence/L4973_p5_type_conditioned_variance/_index|L4973 retains the changed marginal under full-type conditioning]]. The original consumers and their uniform estimates remain distinct; the new weighted estimate is also open.
