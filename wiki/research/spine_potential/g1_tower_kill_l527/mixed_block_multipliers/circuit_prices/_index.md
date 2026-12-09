---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices
desc: Complete circuit prices, short integer ratio chains and growing covariance corrections isolate the same-source cumulative H1 estimate.
tags: []
sources: []
created: 2026-10-29T01:30:58Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|evidence/]]: Exact replay of quartic full-lattice certificates, complete covariance corrections, finite toll classifications and periodic controls.

***

The target is L527: exclude a divergent positive shortcut 3x+1 orbit
whose depths d_t=v2(x_t+1) tend to infinity at all sufficiently late
present-dominated times. Here time t is present-dominated when 3d_t-2t is
strictly larger than every later score. The method seeks normalized growing
corrections of one original orbit graph, with its entire product norm charged.

The [[theory/g1_tower/L11118_quartic_complete_prices/_index|quartic complete-price theorem]] settles a
particular local comparison at all degrees, including logarithmic initial
normalization. The [[theory/g1_tower/L11120_correction_rank_cost/_index|growing covariance construction]]
escapes that frequency lattice but still has positive complete increments
on two tested returns. The [[theory/g1_tower/L11119_short_ratio_chains/_index|short-ratio-chain theorem]]
uses ordinary integrality to restrict another proposed correction class.
All three results are author-recorded tier zero. The target remains open.

## Argument and exact missing input

1. Fix the original positive integer n and assume a divergent H1 orbit.
   Distinct states escape every finite set. The ternary bound
   3d_t-2t<=3log2(n+1)+t log2(27/32) makes future score maxima attained
   and present-dominated times cofinal. The analogous quinary factor is
   125/32, so it supplies no such closing estimate.
2. Keep the literal additive graph F_N=sum_(t<N)s^t u^(x_t), or the shifted
   character graph Z_N=sum_(t<N)s^t chi(x_t+1), on this same source.
   [[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the shifted integer consumer]]:
   bounded cofinal logarithmic mass implies boundedness. The
   [[theory/g1_tower/L3758_even_graph_projection/_index|even projection and selector consumer]]
   retains depths and has the same boundedness implication. These are
   consumers, not H1 upper estimates. No free analytic transfer between
   character multipliers and bidisk multipliers is assumed.
3. For general odd a and c in {-1,1}, retain v=(a-2)x+c>0, w=s chi(a/2),
   A=1-w, R_N=A Z_N and the complete identity

       R_N=chi(v_0)-s^N chi(v_N)+s chi(1/2)H_N-wG_N,

   where G_N marks even input v_t and H_N marks v_t+c. On complete
   blocks R_N=sum_j eta_j(1-w^(d_j+1)); a truncated final block keeps
   its actual represented length. The initial term, every shallow block
   and the terminal term stay charged. Jensen gives
   M(Z_N)<=log(||h||^2+||h Z_N||^2) under the stated normalization.
4. Form growing positive-time directions from the whole covariance
   |A|^2+|R_N|^2 and their mixed products. Normalize the initial row and
   solve the complete Gram problem. L11120 gives a concrete prefix-adapted
   linear and nonlinear test. Time-outer or ordered-cone limits are
   legitimate larger constructions with their own integrated logarithmic
   normalization; their energy is still the complete energy.
5. **[GAP H1-price]** Bound that complete energy at cofinal cuts by a
   finite C(n), or directly bound cofinal M(Z_N). The exact equivalent
   signed formulation is given below. No theorem here controls its
   all-level forcing, credit or accumulated phase from H1.
6. Step 5 and the consumer in step 2 contradict divergence and would prove
   L527. On the hypothetical H1 class this sufficient estimate is a
   whole-target contradiction condition, not an independently confirmed strictly
   weaker keystone.

At actual cuts N_j put B_j=Z_(N_j), P_j=Z_(N_(j+1))-Z_(N_j), including
every connector and complete following return, and define

    W_j=1+|B_j|^2, A_j=W_j+|P_j|^2, c_j=P_j conjugate(B_j),
    D_j=(A_j+sqrt(A_j^2-4|c_j|^2))/2, r_j=c_j/D_j,
    delta_j=log(D_j/W_j), kappa_j=2log|1+r_j|.

The discriminant is nonnegative and W_(j+1)=D_j|1+r_j|^2, exactly. Hence

    M_(N_(j+1))-M_(N_j)=integral(delta_j+kappa_j).

The missing theorem is a finite C(n) and cofinal actual cuts such that

    liminf_(J->infinity) sum_(j<J) integral(delta_j+kappa_j)<=C(n).

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|Joint retuning has only the finite initial Jensen allowance]];
it cannot replace this estimate. Positive individual increments are
compatible with a finite total allowance and later compensation.

## What the complete tests decide

For source 871 the depth-six head at time 76 is globally present-dominated.
Its complete return is [76,84), including the zero-depth head at 83. The
head at 84 has depth four and its complete return is [84,91). The quartic
relation involving times 4,18,38,45,46,54,76 is a true integer-lattice
relation of relative order one; an unsaturated certificate denominator
does not give its order.

L11118 proves a signed mass credit at lambda=10^-10 and a positive complete
increment at that scale. Its all-degree lattice energy rises by more than
69/20, and its logarithmically normalized optimum rises by a factor at
least 1+1/119025. These statements concern the declared lattice. They
do not determine the unit-scale sign of the actual full character mass.

The complete covariance correction of L11120 has cut-84 energy about
49.458, below that lattice's lower bound 51.51. Its prefix-adapted linear
prices at 76,84,91 are about 46.353,49.458,54.002. Adding the squares of
the time-one/two covariance parts improves them to about
46.039,49.123,53.631, but the two net increments still exceed 3.08 and
4.50. Thus the higher mixed repair is tested and the full product is paid.
Its unresolved next link is the cumulative upper estimate, not construction
of the finite directions or retention of their normalization.

For an arbitrary frequency group, L11120 gives E>=1+C_N(L), where C_N(L)
counts occupied source cosets. With exactly the published unit-equation
input imported in L3757, bounded energy needs correction rank growing at
least logarithmically with the number of heads. Increasing degree in a
bounded number of generators does not suffice. Large rank alone gives
neither a favorable signed phase nor an upper bound.

## Necessary moments and the remaining ratio count

Put rho=||R_N||^2=2J and Delta=integral|R_N|^4-m4_free, where independent
head phases give

    m4_free=8J^2+4 sum_a n_a^2-6J<3rho^2.

This follows from the fourth-moment expansion and
integral|(1-w^a)(1-w^b)|^2=4+2*1_(a=b). Specializing to actual heads
adds a signed sum over newly merged balanced pair keys. It is not an
unsigned collision count. Cauchy-Schwarz above rho/2 and |R_N|<=2|Z_N|
give the necessary implication

    M(Z_N)<=C => Delta>=rho^2[log(1+rho/8)/(4C)-3].

[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715 already proves the stronger general layer-cake moment bound]].
This necessary condition is not a construction or a sufficient phase
estimate. The source-871 eighth-moment interaction shows that a higher
relation can improve mass while leaving fourth and sixth moments unchanged.
A divergent lower bound would not obstruct an H1 contradiction proof:
a conflicting H1 upper bound is precisely the desired missing implication.

L11119 and L3756 reduce every sufficiently late quadratic head relation
to equal-index-sum products of the frozen Y coordinates. Such a relation
gives equal ratios Y_(i+ell)/Y_i at the same lag ell. A fixed depth word
determines its starting even mark. Lag one cannot repeat on a divergent
integer orbit, but source 97 repeats lag two twice with ratio 64/63.
Three successive equal ratios at ell<=5 force a repeated integer state;
this still leaves disconnected windows and growing lags.

Writing m_ell(r) for the number of windows with ratio r, a potential
counter-link is an O(J^2) bound on

    sum_(ell>=2) sum_r m_ell(r)(m_ell(r)-1).

Endpoint restrictions only reduce the admissible coincidences. A fixed
absolute factor accounts for ordered head pairs and their four endpoint
choices; the finitely many early heads contribute O_n(J^2). No such
aggregate bound is proved. The explicit word formula and the short-lag
chain obstruction do not bound disconnected repeats. This is an open
arithmetic input, not a claim that all analytic suppliers are impossible.

## Failure points and surviving repair

- Nonpositive local payment inside the quartic lattice is false by
  L11118, even with all degrees, pure time and logarithmic normalization.
  New source frequencies or compensation across later returns are outside
  its hypotheses; L11120 tests the former.
- Progression-free toll sets are false at lag four. Exact integrality
  excludes their three rational realizers at the short-lag scope of L11119.
  No extension to all lags or arbitrary polynomials in a translation follows.
- Positive savings or high correction rank do not pay the full accumulated
  source price. The nonlinear covariance/outer construction remains live,
  with its first full-return tests retained, but needs H1-price.
- The additive upper supplier, matching-cut comparison between full and
  even mass, a block-clock frozen-tail rate, an arithmetic class for the
  frozen limit, and a sufficient H1 rank rate are separate open inputs.
  A finite frozen limit supplies none of them by itself.

Every periodic control admits its complete factor 1-s^p. General identities
retain a and c until native specialization; the short-lag exclusion finally
uses an ordinary positive integer. Moving finite realizers, rational poles,
two-adic tapes, densities and sampled Haar means supply neither this source
nor the missing normalized cumulative bound. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]] retains the exact
finite data and the distinction between a verified calculation and an
unproved all-level implication.
