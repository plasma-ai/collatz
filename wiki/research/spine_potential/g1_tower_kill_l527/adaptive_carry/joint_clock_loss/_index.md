---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss
desc: |
  A whole-L527 sketch using complete joint reset clocks, paid normalization
  and rational residuals; the actual-word loss or primitive-output upper bound remains open.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-12-04T02:00:45Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/alternatives|alternatives]]: Logarithmic-window concentration, exact residue and lattice tests, and the missing pointwise arithmetic estimates.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/center_constructions|center_constructions]]: Exact local, forward, backward, approximate, bank-extracting and periodic centers, with their primitive charges and finite controls.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cut_inventory|cut_inventory]]: Exact joint cut capacities, their bridge overlaps, and the original-source root in the cross-endpoint congruence repair.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|cycle_refinement/]]: Exact generalized-cycle constructions and the unresolved transfer to pointwise-restricted growing integer paths.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|evidence/]]: Exact complete-word witnesses for source normalization, grouping and cut charges, paid rational centers, and the remaining primitive-output obligation.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/moving_forms|moving_forms]]: Exact primitive moving forms, their residual dyadic clock, and the limits of smooth rescaling and fixed cuts.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/positive_compression|positive_compression]]: Exact terminal-source margin ceiling, the remaining phase price, and tested source splitting and moving-bank repairs.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/rational_centers|rational_centers]]: Fully primitive rational-center residuals, the fixed-pair coefficient floor, and the exact missing upper charge against complete word tolls.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|separated_loss/]]: Paid separation reduces the H1 closing argument to one uniform generalized-cycle loss bound; that bound remains open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/signed_carry_image|signed_carry_image]]: Exact signed carry synthesis with local coefficient bounds, a paid endpoint-content quotient, and its remaining primitive-output height.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/_index|small_toll_cycles/]]: Exact finite small-toll generalized-cycle extrema, bank-unbounded closure tests, multiplier and sign controls, and the unresolved uniform loss gap.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/_index|two_place/]]: One-source two-place arithmetic, joint height charges, and exact limits of complete products and signed predictor forms.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/witnesses|witnesses]]: Actual deep finite cancellation families and a diffuse positional H1 word with infinitely many phase ties.

***

The target is L527: no divergent positive integer shortcut orbit satisfies
H1, the condition that checkpoint depths tend to infinity along all late
present-dominated times. This sketch retains one original positive integer,
every intervening shallow step and every bank height. The held arithmetic
input is fixed-dimensional; an estimate for increasing support is still
missing. None of the results below is a proof of L527.

## Complete rows and their original source

For shortcut T, put y=x+1. A selected anchor c_i starts an odd run of
depth d_i=v2(y_(c_i)), with positive odd bank m_i=y_(c_i)/2^d_i and
exit e_i=c_i+d_i. Retain the complete stretch from e_i to c_(i+1):
its length is G_i, its odd-letter count o_i and its positive odd toll A_i.
Set D_i=d_i+o_i, K_i=G_i+d_(i+1), D=sum D_i, K=sum K_i,
alpha_i=sum_(h>i)D_h and beta_i=sum_(h<i)K_h. Elimination gives

```text
X=2^K m_k=3^D M+sum_(i<k)2^beta_i 3^alpha_i A_i,
M=m_0,     K=e_k-e_0.                                (1)
```

The exponent increments are coupled by the actual word:
alpha_i-alpha_(i+1)=d_(i+1)+o_(i+1) and
beta_(i+1)-beta_i=G_i+d_(i+1). They are not arbitrary smooth exponents.
The proof of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies both
this complete-row identity and the fixed-term arithmetic estimate]].

With a=log_2(3), define the fully charged loss

```text
R_epsilon=K-log_2 M-sum_i log_2 A_i-epsilon log_2 X.   (2)
```

All numerical heights in this account are base two. For a positive integer
n, out(n)=n/(2^v2(n)3^v3(n)).

## Current whole-target sketch

1. **Held.** H1 supplies recurrent pd anchors with tending depths and
   clearances, by
   [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's clearance
   characterization]]. For successive late pd anchors,
   [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies
   G_i<3d_(i+1)/2 and F=sum_(i=1..k)d_i>2K/5]]. Fix one starting anchor
   after a chosen depth threshold s; its bank M stays fixed.
2. **Proved at author standing.**
   [[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786 pays
   any fixed phase separation h on the complete row]]. It bounds the
   absorbed original-source clock and adds O_h(k)+O(1) logarithmic
   coefficient cost. Since H1 gives k=o(K), this cost is o(K), including
   a finite shallow initial exception. It strengthens the strict-order
   normalization of L3780 without discarding a shallow step.
3. **Proved conditional calculation.** The normalized loss is
   R'_(1/100)>delta K-o(K), delta=1-61 log_2(3)/100>0. The
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|separated consumer]] fixes one original source
   and keeps every merge and joining-bank charge. No uniform growth
   estimate for Evertse's dimension-dependent constant is invoked.
4. **[GAP 1: unknown.]**
   [[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|Bound the mean
   positive generalized-cycle loss uniformly for one fixed h]]. By
   [[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787]],
   this is equivalent to a source-one separated path bound and to a
   finite arithmetic potential. Either would bound R' by At+B=o(K)
   and contradict step 3. The equivalences supply no estimate.
   A direct actual-word loss bound remains an alternative.
   For bounded-dimensional positive partitions, a source group supplying
   a linear margin must end before the final toll:
   the [terminal-source ceiling](positive_compression.md) otherwise bounds
   its margin by the logarithm of the carry ratio. Earlier-ending source
   groups retain an explicit phase price and an open gcd supplier.
   For signed transformations, the
   [carry-ideal construction](signed_carry_image.md) supplies small input
   matrices under explicit normalized-gap and toll hypotheses. Its full
   endpoint quotient realizes arbitrary positive decompositions of 2^N;
   it supplies no useful primitive output coefficients. Those two height
   obligations must therefore be kept separate. Fractional source shares
   in every output satisfy the
   [unconditional two- and three-output bounds](positive_compression.md).
   The [joint cut inventory](cut_inventory.md) characterizes all finite-word
   profiles and pays their bridge overlaps; it supplies no useful lower
   content along one fixed source. The [rational-center construction](rational_centers.md)
   produces a nondegenerate signed pair after full gcd division. Its
   primitive residual has a proved lower charge, but its required upper
   charge against the actual complete toll product remains open.
5. **Held conditional closure.** Either supplier contradicts the lower loss
   margin. The raw loss version with R_(1/100)<=a_s k+B and
   a_s/s<1/100 is sufficient by L1453. The additive B may depend on the
   one fixed starting bank and depth, provided it is uniform in the prefix.
   Alternatively, rational boundary centers of total height o(K) satisfying
   log_2 out(R/g)<=sum log_2 A_i+o(K) cofinally would close by L3784
   and L1453: their linear coefficients differ by 1-61 log_2(3)/100>0.
   This upper bound is an explicit open obligation, not a consequence of
   the constructed pair or of its lower charge.

The universal actual-chain loss supplier implies L527; a converse is not
proved, so it is not classified as a strictly weaker keystone. A supplier
phrased only on hypothetical H1 chains has a vacuous converse if L527 holds;
that logical equivalence provides no arithmetic estimate.

## The margin after paid normalization

The output of L3780 is

```text
2^(K-q)m_k=3^p_0 C_0+sum_(j=1..m)2^b_j 3^p_j C_j,
p_0>p_1>...>p_m>=0,
product C_j<=out(M) B_s^m product A_i,
B_s=(1-2(2/3)^s)^(-1),      m<=k.
```

For 0<epsilon<1 put

```text
R'_epsilon=(K-q)-sum_(j=0..m)log_2 C_j
                 -epsilon log_2(2^(K-q)m_k).
```

The coefficient-product bound and q's exact price imply

```text
R'_epsilon >= R_epsilon
 -(1-epsilon)log_2(out(M))/(a-1)-m log_2 B_s.          (3)
```

The nonnegative improvement log_2(M/out(M)) has been dropped. Positivity
also gives log_2 A_i<=G_i+(a-1)o_i and
log_2 X<=a(K+d_0)+log_2 M, as in L1452. Thus

```text
R_epsilon >= a F-(a-1)K-epsilon a(K+d_0)
                            -(1+epsilon)log_2 M.     (4)
```

Choose a fixed late anchor with all subsequent pd depths at least 10.
Then m<=k<=K/10 and log_2 B_10<1/10: one may use
-ln(1-rho)<=rho/(1-rho), ln(2)>1/2, and the exact value
rho=2(2/3)^10. Since a<8/5, the mass coefficient 1-3a/5 exceeds
1/25, while a/100<2/125. Equations (3)-(4) give

```text
R'_(1/100) > (7/500)K-C(M,d_0).                      (5)
```

For each fixed m, the Evertse input used by L1452 bounds R'_epsilon by
a constant depending on m and epsilon. Positivity excludes vanishing
subsums, and the source term is odd, so the maximum dyadic norm is one.
Therefore (5) forces m to tend to infinity along a hypothetical H1 orbit.
It does not bound the fixed-dimensional constant as m increases.

The decisive multiplier-three comparison is 3^3<2^5. For multiplier five
the analogous closing coefficient 1-3 log_2(5)/5 is negative. For 3x-1
the tolls are negative and the positive group comparisons change. The
cyclic controls and seed seven's original bank M=1 remain admissible.

## What the repairs do and do not provide

[[theory/g1_tower/L3782_general_toll_grouping_charge/_index|L3782 gives the
correct raw grouping bound]], including the exact cancellation charge
Gamma. Its seed-45 counterfamily refutes replacing Gamma by the sum of
individual toll valuations. Large depths in finite windows do not repair
that omission; [the deeper witnesses](witnesses.md) retain all costs.

[[theory/g1_tower/L3781_cofinal_valuation_gap/_index|L3781 supplies cofinal
terminals with D_i-v3(A_i)>2d_i/5]] using a paid bank potential. This
can select groups inside the original list. It supplies neither a small
coefficient vector nor a large common outside factor. L3780 removes all
extra normalized cancellation by a different, bounded-prefix operation;
it leaves those same height and support questions open.

The [moving-form calculation](moving_forms.md) constructs the actual point
and forms. Its dyadic proximity is K-v2(C), not K. Smooth diagonal
rescaling cannot hide the resulting height cost. A fixed source singleton
retains the whole clock but has coefficients at least as large as its smooth
point, up to a fixed additive height. The [alternative tests](alternatives.md)
specify the missing small-residue and successive-minima estimates.

L1457 rules out unrestricted smooth-sum uniformity. L1459 and L1460 rule
out raw and restart-only savings at their stated scopes. None supplies a
counterexample to the ordered actual-word supplier in step 4.

[[theory/g1_tower/L3783_rational_center_boundary_height/_index|L3783 prices
exact homogeneous transport at both rational boundaries]], including the
admissible zero exception.
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784 gives
a fixed-pair lower residual charge]] after full primitive normalization.
[[theory/g1_tower/L3785_complete_cut_content_profile/_index|L3785 shows
that all finite cut capacities can be saturated simultaneously]], with
varying positive integer sources and all bridge overlaps retained.

The remaining arithmetic input is an actual-word restriction that supplies
the primitive residual upper bound, or the original growing-support loss.
The [tested center repairs](center_constructions.md) include backward
word cancellation, simultaneous real/ternary approximation and extraction
of the entire endpoint bank. They retain the center prices and the
remaining coefficient. General signed/interleaved grouping and a choice
of remainder parameters using the complete word remain outside their
failure scopes. Merely repeating finite counts, CRT or exponent-ratio
rounding supplies no such restriction.
