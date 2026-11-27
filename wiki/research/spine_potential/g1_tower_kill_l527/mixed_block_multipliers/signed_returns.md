---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/signed_returns
desc: Complete signed phase corrections have summable approximation error; certified deep-return reversal forces a cumulative same-source estimate over the full heat range.
tags: []
sources: []
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/signed_returns

The [original ternary cascade](ternary_cascade.md) reduces its H1
contradiction route to cofinal bounded logarithmic mass for one ordinary
positive integer source. All results below are author-recorded; the
source estimate and L527 remain open.

For actual cuts N<M retain F=F_N and the entire B=F_M-F_N. Define

    W=1+|F|^2, C=B conjugate(F), A=W+|B|^2,
    D=(A+sqrt(A^2-4|C|^2))/2, r=C/D,
    Q=integral log(D/W), S=-2integral log|1+r|.

[[theory/g1_tower/L3731_complete_signed_return/_index|L3731]] proves
D>=W and M_M-M_N=Q-S. The signed series retains the complete
inverse weight D. With m=min(N,M-N),

    |r|<=rho_m=m/(sqrt(1+m^2)+1),
    |S-S_J|<=2rho_m^(J+1)/((J+1)(1-rho_m)).

Choose positive summable epsilon_i, of total at most one, across actual
return cuts, and J_i=ceil((m_i+1)log(2(m_i+1)/epsilon_i)). For
U_0>=M_(N_0), the update U_(i+1)=U_i+Q_i-S_(i,J_i)+epsilon_i
and time-outer correction H_i=exp(U_i/2)/G_(N_i) give

    complete energy(H_i)=exp(U_i),
    0<=U_i-M_(N_i)<=U_0-M_(N_0)+2sum_(j<i)epsilon_j.

Thus normalization does not vanish, both norms are charged, and the
whole approximation error is paid. These are time-Hardy corrections,
possibly spatial Laurent; their direct mass bound does not assert a
bidisk-origin polynomial optimizer.

At distinct-state endpoints, the cubic deficits pair exactly with the
whole return baseline:

    sum_k delta_(M,k)-sum_k delta_(N,k)
      =log((M+1)/(N+1))-Q+S.                           (1)

[[theory/g1_tower/L3730_uniform_cascade_tails/_index|L3730]] pays
the full omitted Taylor tails of the cubic deficits uniformly over
every finite original graph. Neither of the two approximations in (1)
is an additional unresolved H1 input.

## The live link

For selected cofinal cuts N_j of one actual H1 source, prove that

    sum_(i<j)(Q_i-S_(i,J_i))                           (2)

has a bounded cofinal subsequence. A bound on all these partial sums is
sufficient. By the telescoping identity and summable errors, (2) is an
equivalent formulation of the direct mass supplier. It has not been
shown strictly weaker than, or equivalent to, L527 itself. No keystone
classification is claimed.

Every cut includes the intervening shallow runs. The source identity

    F_N(s,u^2)=u^(2n)+s[E_N(s,u)+u^c O_N(s,u^a)]
                -s^N u^(2x_N)

and the exact odd-run/halving coupling
3^D m-1=2^E(2^D' m'-1) remain constraints on the signed quantities.
They are not yet estimates for (2). Source pinning, fixed-prefix
convergence, unsigned moments and a moving family of finite realizers
cannot substitute for that inequality.

## Repairs with exact failure points

The [internal phase lattice](../../../../theory/g1_tower/L3731_complete_signed_return/phase_symmetry.md)
filters the full weighted series to orders divisible by the relative
phase order q. This is a valid exact simplification. But on an actual
mixed ternary prefix containing equal adjacent parities, its internal
lattice is Z^2. Then q=1 at every later return, so this filter yields
no late source saving. The toll also forces q=1 on every complete
depth-D return with D>=3. This rules out that rotation shortcut, not
every possible use of the source equation.

[[theory/g1_tower/L3732_complete_return_phase_reversal/_index|L3732]]
refutes stronger local premises using full Haar certificates:

- At source 9, cuts 1,3, S=0 and Q>=(log 2)/2. At cuts 11,14,
  the full mass increases by more than 0.08. Every return need not
  pay its own cost, even with all phase orders retained.
- At source 10, cuts 1,6, S<-0.02. At source 7, cuts 3,5,
  S<-2e-6. Both blocks include the whole following return. Negative
  total payment cannot be discarded by replacing S with max(S,0).
- Source 7 has its first charged relation at order eight, with
  Delta_8=9408 and all lower differences zero. Its scaled payment
  is 1176lambda^8+O(lambda^9), positive near zero, but negative
  at full coupling. Even first-relation parity does not fix the
  complete weighted answer.

These are eventual bounded sources. At source 10, h=1-s^2 has full
energy 14 at every N>=6, despite its negative local payment. More
generally an eventual period p after K gives energy at most 2+2K+2p.
Global amortization is therefore consistent with all these failures.

## A full-range continuation of the signed construction

L3731 also expresses S as

    S=integral_0^infinity exp(-t)K(t)dt/t,
    K(t)=integral exp(-t|F+B|^2)
          -integral average_phi exp(-t|F+exp(i phi)B|^2).

The two tails have absolute bounds M^4 delta^2/2 and exp(-R)/R,
so choosing delta=sqrt(epsilon)/M^2 and R=max(1,log(2/epsilon))
pays them by epsilon. The middle integral retains every phase order.
The unsigned colored moment differences are nonnegative at every order,
but the heat and logarithm sums alternate. The source-7 contrast is
positive near t=0 and negative somewhere else; a pointwise nonnegative
Gaussian comparison is false even on that complete deep return.

The surviving next attempt must estimate these signed integrals jointly
over actual compatible returns, charging the Q_i costs in (2). The
coupled even/odd source expression can be inserted into the elementary
complex Gaussian characteristic integral before expanding in moments.
The first test of a local comparison is the source-7 reversal; any
proposed pairing must cover the whole heat range and permit this sign
change. No such joint inequality is currently proved. This is the exact
remaining input, not a missing approximation theorem or an imported
claim about independent orbit rows.

The conditional
[[theory/g1_tower/L3733_positive_drift_window_finiteness/_index|positive-drift window theorem]]
is a separate lower-bound result. H1 supplies no proved positive drift,
and a large collision count has no generic upper-mass converse. These
facts leave (2) as the commissioned analytic task.

All finite identities keep odd a>=3 and c in {-1,1}. Signed and quinary
cycles retain their exact energy-eight and energy-sixteen periodic
multipliers. The ternary factor 27/32 still pays only checkpoint
attainment; no ternary-specific closing gain for (2) is claimed.
