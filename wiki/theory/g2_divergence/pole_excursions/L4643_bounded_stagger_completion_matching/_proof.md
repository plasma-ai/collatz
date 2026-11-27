---
name: theory/g2_divergence/pole_excursions/L4643_bounded_stagger_completion_matching/_proof
title: "Cofinal bounded ties at finitely many staggers force matching: proof"
desc: "Exact argument, ordinary guards, controls and limitations."
tags: []
sources: []
created: "2026-10-27T16:30:00Z"
updated: 2026-10-31T21:28:12Z
---

# Cofinal bounded ties at finitely many staggers force matching: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/evidence/_index|Shared evidence and its owned input files]] accompany this author proof. Paths beginning `evidence/` below are relative to that research package.

At a pole tie y_s+1=a(x_t-c), set q=a P_n(t)/P_m(s). The exact identity

    K_m(s)/q = K_n(t)-(c+1)/P_n(t)

shows that cofinal uniformly bounded poles imply q tends to kappa(m)/kappa(n), since both ordinary sources diverge and [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 gives finite positive completions]] and [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 gives divergence of P_n(t)]]. If the staggers t-s lie in a finite set S, then q lies in the locally discrete set union_(d in S) rho*2^(-d)*3^Z. Hence q is eventually constant. Unique factorization fixes the stagger too. Consecutive late ties have equal segment lengths, their slopes propagate by 3^(O_Z-O_U), and equality at the actual input point forces equality of the affine constants. No time-gap bound is needed.

The shifted-offset version and the exact finite quantitative controls follow below. These conditions are necessary, not an occurrence theorem or a converse bound on poles.

## Exact completion and finite-clock controls


At y_r+1=a(x_e-c), set q=a P_n(e)/P_m(r). For two divergent ordinary orbits,
x_e+1+sigma_n(e)=P_n(e)kappa(n) and its output counterpart give exactly

    kappa(m)-q kappa(n)
      =[sigma_m(r)-a(1+c+sigma_n(e))]/P_m(r).       (A)

The relative tail estimate uses the minimum of the entire future tail, not
merely the current height. For the even-index sum S_n(e) of1/(x_i+1),

    (kappa(n)-K_n(e))/kappa(n) <= S_n(e)
      <=512*(min_(i>=e) x_i)^(-1/40).

The first inequality follows by telescoping the increasing K or comparing
its logarithmic increments. The same qualification applies to m.

### Unequal-clock identity — proved with quantitative repairs

For odd x -> (q0*x+s)/2 and even x -> x/2, put u=2(q0-1)x+s. Exactly
u'=(q0^e/2)(u+s). At two shifted ties v=a u+c_tilde and
v'=a' u'+c_tilde', with words U,Z of lengths h,k, set
Delta=O(Z)-O(U), ell=h-k and a'/a=q0^(J'-J). Multiplication gives

    a'+c_tilde'/u_end
      =q0^Delta 2^ell (a+c_tilde/u_start)
        product_Z(1+s/v_i)/product_U(1+s/u_i).

Taking logarithms proves, for k'=J'-J-Delta,

    |k' log(q0)-ell log2| <= E,                   (B)

Here E is the sum of the endpoint terms
|log(1+c_tilde/(a*u_start))| and |log(1+c_tilde_prime/(a_prime*u_end))|,
and all step terms |log(1+s/u_i)| and |log(1+s/v_i)| on the two words. `evidence/util/rigidity.py` checks the
unequal-clock identity exactly on160 finite pairs for each of3x+1,3x-1,5x+1,
with a rigorous rational logarithmic majorant. The clock lengths vary independently; Decimal separation tables are illustrative only.

For 3x+1, if all endpoint and segment values are at least M>=max(1,beta),
where beta bounds |c_tilde|/a at both endpoints, then

    E <= beta/M + (h+k)/(4M).                     (C)

If both segments are nonrepeating, [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's finite reciprocal bound]] also gives

    E <= beta/M + 256*M^(-1/40).                  (D)

The endpoint bound follows from |log(1+z)|<=|z|/(1-|z|), with
|z|<=beta/(4M+1). Thus the minimum of(C),(D) is valid on divergent ordinary
pairs. If k'=ell=0, the two affine compositions have equal slopes and agree
at the actual input, so their constants agree: the second tie is exact
propagation of the first.

Two incorrect quantitative bounds have exact counterexamples:

* **False signed majorant.** On the positive 3x-1 fixed orbits n=m=1, take
  a=a'=1, zero shifted offsets and one step per orbit. Then
  E=2log(3/2)>2/3>1/2, whereas the claimed length bound is1/2. A safe signed
  version is beta/M+(h+k)/(4M-2).
* **Missing nonrepetition hypothesis.** For 3x+1, both orbits at1, zero
  offsets, and1000 periods10 on each give E=2000log(4/3)>500. The claimed
  summability branch would be256. The local length bound remains valid.
  Divergent ordinary pairs are nonrepeating, so that application is repaired.

### Separation and stagger rigidity — elementary version proved

For nonzero(k,ell), |ell|<=H,

    |k log3-ell log2| >=2^(-H-2).

Ratios outside[1/2,2] have logarithms at least log2. In the remaining case
invert if necessary to take nonnegative exponents. The two integer powers
differ by at least one and are at most2^(H+1); use
|log(A/B)|>=|A-B|/max(A,B). Zero or opposite-sign exponents are easier.
This and(B)-(D) prove the elementary threshold. Same-stagger re-ties become
rigid regardless of their time gap, since nonzero k' then has separation at
least log3 while(D) tends to zero.

A stronger qualitative result needs no external irrationality measure. Put

    lambda_n(e)=(x_e+1/4)/P_n(e),
    eta=c_tilde/a, |eta|<=beta.

Every exact tie gives

    lambda_m(r)/q = lambda_n(e)+eta/(4P_n(e)).     (E)

For cofinal clocks of divergent ordinary orbits, lambda_n->kappa(n),
lambda_m->kappa(m) and P_n->infinity. Hence bounded shifted ties satisfy
q_j->kappa(m)/kappa(n). If their staggers take finitely many values, q_j is
in a locally discrete set rho*3^Z*2^S. It is eventually constant. Unique
factorization then makes its stagger and unit exponent constant. Consecutive
ties propagate exactly, and kappa(m)=q kappa(n). Arbitrarily long gaps are
allowed. This is necessary for those ties, not a proof that they occur or
cannot occur.

A numerator-only two-epsilon estimate loses a denominator. With
R_i=kappa(m)/(q_i kappa(n)) and |R_i-1|<=epsilon_i, the valid estimate is

    |q_0/q_1-1| <=(epsilon_0+epsilon_1)/(1-epsilon_0).

The proposed epsilon_0+epsilon_1+epsilon_0*epsilon_1 is false as algebra:
R_0=9/10,R_1=11/10 gives2/9>21/100. For epsilon_i<=1/2 its eventual log
bound2(epsilon_0+epsilon_1) is safe. Bounds using(A) need full future minima;
the direct finite-segment identity(B) instead uses segment minima.

No external irrationality measure or polynomial sparsity threshold is used. The bounded-stagger conclusion follows directly from the completion identity.

### Merge arithmetic — proved

If two divergent ordinary orbits merge at clocks b,a, their positive finite
completions satisfy kappa(m)/kappa(n)=P_n(b)/P_m(a) in3^Z*2^Z. A class with
a fixed prime103,17 or7 outside{2,3} retains that factor in its matched q,
so matching there cannot be a merge. This does not obstruct nonmerging matching.


## Limits and formal controls

Matching does not bound poles on prescribed positive real branch histories. With input period110, output periodU, a0=3^12/206 and y0=a0(x0+5)-17, the real completions match, but c_(33k)=-5+(3296/3^12)*3^k tends to infinity. This is not an ordinary divergent counterexample.

The prescribed words B U^infinity and U^infinity give exact 206-class real matching, yet their unique literal 2-adic sources are -30859/2187 and -17, not positive ordinary integers. A word-level matching obstruction is therefore false; ordinary acquisition remains an extra input.

Bounded poles are not necessary for all direct full-depth exits. For r>=2, x=2^(r+1) and y=2^r have full D=0 and a tie with J=0 and c=-204*2^r-206. This does not supply a paid divergent pair. Bounded-window certificates remain sufficient, not exhaustive. Recurrence may itself establish matching rather than presuppose it.

The finite identity has versions for 3x-1 and5x+1. The ordinary reciprocal hypothesis and actual supplier must be checked separately; no cousin exclusion follows. A bound on a only from above does not make bounded poles and bounded normalized shifted offsets equivalent. The exact formulas above avoid that inference.
