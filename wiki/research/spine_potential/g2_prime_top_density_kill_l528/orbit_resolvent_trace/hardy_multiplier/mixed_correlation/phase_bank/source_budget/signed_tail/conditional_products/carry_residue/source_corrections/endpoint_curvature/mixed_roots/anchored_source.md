---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source
title: "Anchoring the original source and transporting its zero rows"
desc: "A bounded change of observable exposes the full-pd residue; exact reset transport survives local failures, but the old-row inverse-weight variation still lacks a permanent payment."
tags: []
sources: []
created: 2026-10-28T09:20:54Z
updated: 2026-10-28T10:53:46Z
---

# Anchoring the original source and transporting its zero rows

***

The target is the original-source logarithmic supplier for
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
Every completed deduction here is author-recorded. The supplier and L528
remain open. This construction continues the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/construction|complete mixed-root proof sketch]]
by exposing the absolute residue selected by full pd.

## Source, target and conditional implication

Fix one positive integer n and x_t=T^t(n), with y_t=x_t+1.
A full-pd time k satisfies
v2(y_(k+h))<=v2(y_k)+floor(2h/3) for every h>=0.
Assume a divergent orbit has unbounded such cuts of depth at most V.
All states and endpoints below belong to this one source.

The retained consumers
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404]] and
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405]]
convert bounded M_N=integral log(1+|F_N|^2) along unbounded cuts into
boundedness of the orbit. They remain tier0, focused examination
refutation-failed and ungraded.

Thus a sufficient supplier is whole-win equivalent on the hypothetical
divergent H2 class. That equivalence is not an impossibility theorem.
It explains why an unproved quantitative bound cannot be counted as
a weaker keystone merely by changing its notation.

## Exact anchored sketch

1. Put D_N=sum_(t<N)s^t and H_N=uF_N-D_N.
   [[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287 proves the uniform outer cost]]
   |M(H_N)-M(F_N)|<=log8. The negative fixed point has been subtracted
   once globally; neither the source nor the older background is restarted.
2. The row A_(m,N)=sum_(m divides y_t)s^t u^(y_t) is visible in
   C_m|H_N|^2=C_m|uF_N|^2+|D_N|^2-2Re(conjugate(D_N)A_(m,N)).
   At a full-pd cut k of depth d, q>d forces an empty incoming portion
   of A_(2^q,N) for h<ceil(3(q-d)/2). Its earlier portion remains.
3. Split H_N=E_N(s,u^2)+uO_N(s,u^2), with all -D_N in E_N.
   The exact successor is
   Q^H_N=s[E_N(s,u^3)+uO_N(s,u)],
   H_(N+1)=Q^H_N+(u^(y_0)-1)=H_N+s^N(u^(y_N)-1).
   L10287 transports all four actual density factors, retaining the
   joining, signed terms, every h(z)=z-1-log z and both endpoints.
4. The arithmetic zero-row identity is

       A_(m,N+1)(s,u^2)
         =1_(m divides y_0)u^(2y_0)
          +s A_(2m/gcd(3,m),N)(s,u^3)
          +s u sum_(t<N,y_t=-1 mod 2m)s^t u^(y_t).          (1)

   Thus binary depth and ternary divisibility are coupled before any
   averaging of the actual inverse-density weights.
5. Put U=C_m|uF_N|^2, b=1+U+|D_N|^2,
   c=conjugate(D_N)A_(m,N),
   beta=(b+sqrt(b^2-4|c|^2))/2,
   J=integral log(b/beta), and R=2Re integral log(1-c/beta).
   The complete anchor comparison is B=-J+R.
   One has 0<=J<=log2 and -log12<=R<=log4.
   The whole mixed rectangle, with its far faces resolved, gives

       T^H_N=[Lambda_N-L^W_(1,N)]+J_(1,N)-R_(1,N),        (2)

   where L^W_(m,N)=integral log(1+U+|D_N|^2) and
   Lambda_N=integral log(1+Z_N(s)+|D_N|^2).
   The correction is bounded after permanent signed amortization.
6. **[GAP: joint arithmetic payment.]** On consecutive selected original
   shallow returns A_j, construct charges e_j from the successor
   correlations such that

       L^W_(1,A_(j+1))-L^W_(1,A_j)<=e_j,
       sup_J sum_(j<J)e_j<=C(n,V).                       (3)

   Equation (3) is not constructed by defining e_j to equal the unknown
   increment. The old-row variation, joining, nonlinear curvatures and
   original source terms must be paid together.
7. Since 0<=L^W_(1,N)-M_N<=log4, (3) would bound M on those cuts.
   The retained consumers would then contradict divergence and prove
   L528. This last implication is conditional on GAP, which remains open.

The new operation in (1) is exact residue transport, not an independent
phase model. Its contact with the true weights is the hard step.
For weights w_j and actual rows A_j, discrete integration by parts leaves

    sum_(j<J)<w_j,A_(j+1)-A_j>
      =<w_(J-1),A_J>-<w_0,A_0>
       -sum_(j=1)^(J-1)<w_j-w_(j-1),A_j>.                 (4)

The last term includes all older rows even in an empty incoming cone.
A plausible next comparison must pair (4) with the actual h-curvatures
and source joining, specify its constants, and survive the tests below.

## Exact failures and their strongest retained repair

The certified unit-scale controls in L10287 show:

| Proposed shortcut | Failure | What survives |
| --- | --- | --- |
| Anchoring improves every mixed-cell credit | Source3,N2,m2 has I^H-I^U>3/40 at a full-pd terminal cut. | A bounded outer change of observable. |
| An empty incoming pd cone pays the earlier row | Source27, full-pd cuts4 to6,m32, loses more than1/200 of cell credit. | The old row must remain in (4). |
| The nonnegative averaged-phase curvature pays the actual comparison | Source10,N5,m2 has R>1/350. | The exact decomposition B=-J+R. |
| Summing the anchor credits supplies the logarithmic bank | The complete correction in (2) is bounded. | Signed complete-rectangle amortization repairs accounting but leaves L^W unpaid. |

For the source-27 example the y prefix is 28,42,63,32,48,72.
The only selected m32 row is the older t3,y32 row. Its isolated
credit has R=0 and J<=1/(2(N+1)), so its entire signed lifetime
loss is bounded by its initial credit. This is the strongest local
amortized repair here. Its allowance is not restarted when isolation
ends; the full rectangle (2) handles all births together.

At unit scale both source10 and the wrong-forcing states2,4,1,6,8
have negative B. Their weak-scale signs at lambda=2^-24 differ.
Thus neither a weak second moment nor the negative useful-scale
sign alone provides the required arithmetic distinction.
All decisive signs have certified errors. Exploratory finite searches
supply no universal premise.

The original source27, powers of two, the odd completions
(4^j-1)/3, ordinary and signed cycles, the quadratic tape and quinary7
remain controls. Signed zero-exponent rows retain their far-face
terms. Quinary7 is a finite control, not an assertion of divergence.
The spatial resolution factor remains3/4 versus5/4, but no drift
estimate follows from resolution alone.

## Necessary implications that cannot be reversed

[[theory/g2_divergence/L10288_collisions_with_divergent_log_mass/_index|L10288 constructs one fixed shallow, height-bounded integer tape with divergent mass and cubic collisions on unbounded cuts]].
It starts at401 and fails exact forcing at401->405. It proves that the
necessary collision condition from
[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823]]
cannot be reversed by a purely analytic argument. An actual-orbit
strengthening remains unproved rather than refuted by this tape.

Likewise M_N<=(1-delta)log N, for0<delta<1, is compatible with M_N tending to infinity.
A rate argument needs an additional lower bound, not just L4405's
qualitative divergence conclusion.

If M_(A_(j+1))-M_(A_j)<=e_j and e_j=P_(j+1)-P_j+r_j with P bounded
above, divergence forces the partial sums of r_j to tend to infinity.
The boundedness premise is essential. L4848 bounds M_N-P_N, not P_N.
Nor is the mixed bank automatically bounded: x_t=t+1 has M_N<=log4
but Tcal_N=log(N+1)-M_N is unbounded. That tape is not an orbit.

An unspecified C(n,V) can absorb any finite list of masses. It cannot
repair a false specified local inequality: on source1, cuts0 and2
are full pd, but e_0=0 fails since
M_2=log((3+sqrt5)/2)>0. Signed partial sums bounded above are enough;
absolute summability is an additional, unnecessary restriction.

These distinctions prevent invalid stopping deductions. They do not
supply (3). The open task is still a quantitative same-source inequality
for the complete weighted window, using positivity, ordinary integer
successors and the all-future shallow restrictions together.

## Normalization variation and its tested repairs

[[theory/g2_divergence/L10289_original_density_variation/_index|L10289 tests an explicit curvature payment for the older-row normalization drift]].
The pointwise comparison fails at actual shallow cuts4 to6, but its original
torus integral is favorable there. Replacing the full curvature by that
integrated payment leaves a residual charge with positive limit on the fixed
1,2 cycle. Retaining the full curvature gives the exact identity
h(r)=C+D-a(r), with D>=0 and a(1/r)=-a(r). The skew term has cubic order
in log r, but its integral has no universal nonpositive sign and its absolute
integrals are not summable even on that cycle.

Consequently (3) still requires a joint signed estimate from the exact reset,
joining and source terms. The ratio identity alone supplies no arithmetic
distinction. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/source_scope|The finite-word controls show why shared identities and long pd horizons do not remove the original source dependence]].
These failures do not exclude a divergence-specific or other signed construction.
