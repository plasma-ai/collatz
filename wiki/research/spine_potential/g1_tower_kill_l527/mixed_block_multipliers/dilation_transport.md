---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport
title: Charged transport from source dilations to complete returns
desc: Complete relative-return weights and growing dilation averages give normalized new-metric corrections with paid overhead; the cumulative signed mass of one ordinary H1 source remains open.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T04:00:27Z
---

# Charged transport from source dilations to complete returns

The target is the [whole-source H1 exclusion](_index.md). Fix one ordinary
positive n, its shortcut orbit x_t, and F_N=sum_(t<N)s^t u^x_t.
The analytic supplier seeks cofinally bounded original mass
M_N=integral log(1+|F_N|^2), or a normalized complete energy that
bounds it. Every correction and later return must use this same source.
All held results below are author-recorded; the cofinal estimate is open.

## End-to-end sketch and implication scope

1. Assume a divergent positive ternary H1 source. Its attained discounted
   maxima give cofinal present-dominated times. States are distinct and
   escape, and no positive exponential drift is assumed. All intervening
   shallow rows are retained in any selected complete return.
2. Use the exact coupled source identity and full signed weight in
   [[theory/g1_tower/L3734_source_dilation_balance/_index|L3734]].
   It has bounded endpoint payment, but a different weight from a later
   time-block return.
3. Build the normalized growing mixed corrections of
   [[theory/g1_tower/L3735_centered_outer_corrections/_index|L3735]].
   Their complete numerator Gram gives a finite-cut upper bound L_N on
   the original M_N, with exactly paid logarithmic normalization.
   Alternatively, the
   [[theory/g1_tower/L3737_relative_return_transport/_index|relative-return construction]]
   gives an exact new-metric saving and a certified source-3 repair, while
   [[theory/g1_tower/L3738_growing_dilation_averages/_index|growing dilation averages]]
   make the fixed-cut excess above exp(M_N) arbitrarily small.
4. **[GAP 1]** Bound the original mass on cofinal cuts of the same H1 source by
   charging complete return forcing against the new full-metric savings.
   Alternatively bound the cumulative Q_i-S_i of the
   [signed-return construction](signed_returns.md). The tail schedules
   and the construction overhead are already paid; the actual cumulative
   signed source payment is unknown.
5. Bounded cofinal original mass supplies a nonzero time-Hardy quotient
   by the integer-Hardy argument in
   [[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|L3710's proof]].
   On any divergent actual shortcut orbit, fixed-lag differences tend
   to infinity, so a rational graph recurrence is impossible. This
   contradicts step 1 and would prove L527.

The last separation assertion uses integrality and one fixed source.
For any length-j word, x_(t+j)-x_t has nonzero slope
(a^o-2^j)/2^j as an affine function of x_t. The oddness of a makes
the slope nonzero, and there are finitely many words for fixed j.
Thus the late monomials cannot cancel a recurrence with fixed finite
Laurent-polynomial supports. Unbounded positive deterministic orbits
escape because a repeated state would give an eventual cycle.

Given this consumer, the assertion that every actual divergent H1
source has bounded cofinal M_N is equivalent to L527: it implies the
exclusion by contradiction, and the exclusion makes its antecedent
empty. This is not a strictly weaker keystone. It also is not a
method-exclusion theorem: the consumer's contradiction is precisely the
intended use of an H1 upper estimate. No actual source satisfying the
whole H1 antecedent has been exhibited as a counterexample.

## What the coupled source identity retains

Let G=F_N(s,u^2), H=s u^c F_N(s,u^a), R=G-H=B+J, where
B is the two endpoint monomials and J contains every internal even
row. L3734 proves ||R||^2=2+2e_N and, with Z_theta=H+theta R,

    Lambda(U)=2 Re integral U integral_0^1
                     conjugate(Z_theta)/(1+|Z_theta|^2) dtheta,
    Lambda(R)=0, Lambda(J)=-Lambda(B), |Lambda(J)|<=2.     (1)

Its whole phase factorization gives a positive scale payment
0<=Q_sc=S_sc<=log(3+2e_N). The full heat identity is also retained,
with no selected favorable range. These joint assertions are stronger
than merely substituting a time shift into a single Haar marginal.
For an all-odd source 2^D-1, the mixed fourth moment is
D^2+(D-1)(D-2), rather than the independent value D^2.

There are exact failures of cheap scalar conversion. Direct division
R/F has a noncancelled boundary pole already at source 3,N=2.
Dividing by the time outer factor instead gives energy 2+2e_N but
loses M_N/2 in logarithmic normalization; repairing it costs exp(M_N).
The bare two-scale geometric outer ratio has energy at least N-e_N, including
on periodic controls. These scoped failures leave signed mixed
corrections available.

## A concrete normalized family

Use scales d_j=2^(K-j)a^j and canonical factors
|A_j|^2=1+|F_N(s,u^d_j)|^2, A_j(0,u)>0. The directions

    D_j=A_j-(A_j(0,u)/A_0(0,u))A_0,
    T_p=s^p A_0

have zero time constant. Project A_0 onto their complete coefficient
span, retaining all N+p rows. L3735 proves h_0=1 and

    e_N(u)=N+1-b*Gamma^dagger b,
    A_0(0,u)^2<=e_N(u)<=N+1,
    L_N=integral log e_N(u), M_N<=L_N.                   (2)

Multiplying h by exp(L_N/2)/sqrt(e_N(u)) gives complete energy
exp(L_N) and exactly zero integrated logarithmic normalization.
At fixed N, adding scales or time shifts decreases L_N. Increasing
all time shifts converges to M_N; this general approximation fact
does not bound its dependence on N.

The bare dilation directions all vanish at the signed fixed point.
Adding T_p admits 1-s^p and gives the one-direction optimum
2(p+1)-(p+1)^2/(N+1) on a pure period-p source. Thus the entire
family admits positive signed and quinary cycles, with full terminal
costs. Nothing here treats their controls as divergent or as H1.

The construction is in the time-Hardy spatial-parameter class. Its
approximants may be spatial Laurent polynomials. The inequality for
the original M_N is the consumer input; changing d_0 with N does
not change the original source to which that consumer is applied.

An optional reproducible numerical prototype is retained with
[[theory/g1_tower/L3735_centered_outer_corrections/evidence/_index|the construction's evidence]].
It tests the same source 2^60-1 through its odd cut 60, complete
even return at 64, next odd row at 65, and later cut 200. Increasing
K from 4 to 16 gives finite savings, but the tested energies still
grow between cuts. These floating experiments neither certify Haar
integrals nor decide a source-dependent C(n). Their role is to test
the actual construction and the full row accounting.

## The uncharged return step is false

The precise finite test is
[[theory/g1_tower/L3736_complete_return_energy_overrun/_index|L3736's normalized source-3 overrun]].
For beta=(3-sqrt(5))/2, its bidisk polynomial
h_8=sum_(k=0)^7(-beta)^k s^k u^(2k) has

    E_2(h_8)=-317808+832039 beta<3,
    E_5(h_8)=-744192+1948336 beta>6.                   (3)

The prefix is 3,5 followed by the full even return 8,4,2. Both the
normalization and every terminal coefficient are exact in (3).
Thus an old gain cannot simply be subtracted from a later baseline.
This does not assert that a new correction cannot pay the return.

For a complete appended block V=F_M-F_N and a retained correction h,
the exact cost is

    Delta_(N,M)(h)=integral |h|^2
                      (2 Re(V conjugate(F_N))+|V|^2),
    E_M(h)=E_N(h)+Delta_(N,M)(h).                         (4)

In the new complete metric with weight 1+|F_M|^2, project onto a
chosen growing family of zero-time directions. Its additional saving
is b_M*Gamma_M^dagger b_M, with an integral for pointwise spatial
coefficients. Both the Gram matrix and gradient use the new metric,
including the old gradient in newly admitted directions. This is the
same fully charged requirement as the [source transport](source_coupling.md).

Writing sigma_N=b*Gamma^dagger b/(N+1), the explicit remaining
estimate for (2) is

    log(N+1)+integral log(1-sigma_N)<=C(n)                (5)

on cofinal cuts of one actual H1 source, allowing both K and the time
shift set to grow. A small unweighted residual, more directions, or
fixed-cut convergence does not prove (5).

## Complete relative weights repair the specified return

Write R_d=W_(M,d)/W_(N,d), where W_(N,d)=1+|F_N(s,u^d)|^2.
The normalized relative correction of
[[theory/g1_tower/L3737_relative_return_transport/_index|L3737]]
has complete energy

    exp(M_N)integral sqrt(R_2 R_a)
      =exp(M_N)[integral R_2-S],
    S=(1/2)integral(sqrt(R_2)-sqrt(R_a))^2>=0.             (6)

Its old correction retained at cut M costs exp(M_N)integral R_2.
The denominators in (6) retain the preceding metric. The absolute
two-scale lower bound N-e_N therefore does not apply to (6).

On the actual source 3 and cuts 2,5, the complete energy in (6) is at
most (2514-961beta)/360<1491/250<6. The proof uses one cosine in an
exact new-metric variational estimate; its larger retained rational
trial gives the upper bound 545671/100000. These are certified
comparisons, not torus quadratures. They repair the first test (3)
without claiming a bound on all later returns.

For a general current correction, form Z_i=|h_i|^2W_(N_(i+1),D_i).
The binary geometric update gives a new saving
S_i=(1/2)integral(sqrt(Z_i(u^2))-sqrt(Z_i(u^a)))^2. A separately paid
time outer correction and a time-only restart give nonnegative
additional savings K_i,J_i and the exact balance

    e_(i+1)=e_i+Delta_i-S_i-K_i-J_i.                       (7)

Delta_i is the full signed forcing in (4). Spatial updating alone
preserves its time logarithmic profile and fails at the signed fixed
point. The time correction repairs that control, and the restart
retains the literal periodic-energy bounds. No old Gram saving is
subtracted from a different metric in (7).

## Growing width isolates the intrinsic mass cost

The construction in
[[theory/g1_tower/L3738_growing_dilation_averages/_index|L3738]]
replaces binary averaging by P_K f=(K+1)^(-1)sum_(j=0)^K
f(s,u^(2^(K-j)a^j)). A geometric product of the complete forced outer
factors followed by time normalization is admissible. A finite
Fourier correlation estimate and a paid logarithm-series tail give an
explicit integer width at every cut with

    exp(M_N)<=e_N<=exp(M_N+1/(32m^2)), m>=1.               (8)

The width may be large; (8) is an existence construction, not a fast
algorithm or a cofinal source estimate. A fixed binary update has no
uniform positive saving fraction throughout the admissible class,
even on the source-1 complete return. Growing width repairs its
long-frequency-chain counterexample, with all norm and normalization
costs included.

For the iterated construction, let R_i be the spatially centered log
of the complete corrected weight after time normalization. Exactly,

    log e_i=M_(N_i)+chi_i,
    chi_i=integral_s log integral_u exp(R_i)>=0,
    log e_I-log e_0=sum_(i<I)mu_i+chi_I-chi_0,
    mu_i=M_(N_(i+1))-M_(N_i).                            (9)

The centered weights have an explicit recurrence under P_K that
retains all earlier return increments. Formula (8) makes generic
construction overhead chi arbitrarily small. The remaining gap is
to bound the signed sum of mu_i on cofinal compatible cuts of one
positive ternary H1 source. In full return variables it is

    mu_i=integral_0^1 2 Re integral
      V_i conjugate(F_(N_i)+tV_i)/(1+|F_(N_i)+tV_i|^2) dt. (10)

No sign or summability bound for (10) follows from the nonnegative
savings in (7). A closing comparison must use the literal coupled
source and all its intervening return rows. Equal Haar marginals do
not erase the nonzero saving in (6), while smoothing those marginals
does not supply the missing intrinsic mass bound in (9).

## Further controls and the next comparison

The [finite source controls](../../../../theory/g1_tower/L3734_source_dilation_balance/controls.md)
give opposite exact source-shift heat signs at (n,N)=(6,5),(7,10).
The certified
[[theory/g1_tower/L3732_complete_return_phase_reversal/_index|complete-return phase reversal]]
at source 7 also rules out extrapolating a favorable first nonzero
coupling coefficient to physical coupling. A surviving comparison must
allow local losses and cover the entire heat range.

The depth graph has a different check: (1-s)(1-s/u) gives complete
energies 8,10,14 on a deep run, its full even return and the next odd
row. Its small mass is not an original-graph bound. Neither marking's
finite tests may be treated as an infinite ordinary H1 realization.

For further numerical exploration, prime-grid agreement alone is not a
Haar certificate: exponents L2^t alias to a time Dirichlet sum on every
root grid whose order divides L. Actual integer exponents must be
evaluated without fixed-width overflow, and both mesh and sampling
errors remain charged. The complex Gaussian benchmark is not the
exact finite law of independent unit phases.

The live comparison is to pair the joint weight (1) with the full
signed source increments (10), using successive compatible
present-dominated returns of the same positive integer. Equation (3)
and its certified repair, the source-1 coercivity failure, source-7
reversal, complete deep-return test and signed/quinary directions
are its scope tests. The required inequality is a cumulative payment
after all forcing. No ternary-specific gain sufficient for (5) or
(9) is proved; the factor 27/32 pays checkpoint attainment only.
