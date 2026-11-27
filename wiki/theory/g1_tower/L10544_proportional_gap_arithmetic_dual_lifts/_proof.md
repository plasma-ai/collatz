---
name: theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_proof
desc: "Trace-dual exactness isolates the arithmetic A-lift coset and proves the full-B real relaxation too small."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_proof

***

The fixed-tape exclusion and Q55 remain open. The arguments below have
author standing. They use the actual integral source image and its original
weighted input norm. They do not infer a last minimum from covolume.

## Source image and the exact lift sequence

Use the safe sources of L3693 and the metric of L3695, with
F=Q(t), t^20=2, O=Z[t], q=t^26/a, z0=t^295/a^11,
z1=t^275/a^10, a=3 or5, h>=12 for the asymptotic statements, m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1. Write

    N=sum_delta O(A_delta,B0_delta,B1_delta) inside O^3,
    I_A=pr_A N,
    T={ (b0,b1): (0,b0,b1) in N } inside O^2.

The trace dual uses Tr_(F/Q) in each component. Since I_A is a free
abelian group, dualizing the exact sequence 0->T->N->I_A->0 gives

    0 -> I_A^vee -> N^vee -> T^vee -> 0.                 (G1)

This is an exact sequence of additive lattices. In particular, membership
of a B pair beta=(gamma1,gamma2) in T^vee guarantees an integral source
dual lift, but does not allow an arbitrary first coefficient gamma0.
Its allowed first coefficients are one coset

    chi(beta)+I_A^vee inside F.

The five descent equations have the fixed real annihilator S_A. Passing
to Q*=the projected dual of Y/K leaves a pure-A lattice Lambda_A of
rank15 and a surjective B map onto T^vee of rank40. The pure-A spacing
bound is in [[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|the first-source ideal argument]];
its asymptotic conclusion retains that argument's fixed-base gcd premise.

All these identifications use the actual full image N. A selected source
triple, a larger fractional module, or the continuous span alone would
change the allowed cosets.

## Exact orthogonal coset formula

Let E_A be the real pure-A subspace of Q*, of dimension15. For
beta in T^vee, choose any integral lift z(beta) in Q*. Let s(beta) be the
unique least-norm real lift of that same B pair. It is orthogonal to E_A.
Then delta(beta)=z(beta)-s(beta) lies in E_A, and its class modulo
Lambda_A is independent of the integral lift. Exactly,

    min_(integral lifts of beta) ||z||^2
       = ||s(beta)||^2 + dist(delta(beta),Lambda_A)^2.    (G2)

This follows by writing all integral lifts as z(beta)+Lambda_A and using
orthogonality. No theta value is identified between completions.

The shortest nonzero pure-A functional is already controlled. The
remaining Q55 estimate is therefore the uniform lower bound on the right
side of (G2), for every nonzero beta in T^vee, at scale
2^[-(8/15+o(1))h^2]. This is a precise reformulation of the coupled case,
not a strict weakening or a theorem about its gluing classes.

## Dropping the A-lift is insufficient even with the full B lattice

Put k=m+h+1, and let S_delta be the safe scalar. The two actual dyadic
remainders R_s,delta=A_delta Theta_s-B_s,delta have least values

    20 v2(R_s,delta)
      =20 v2(S_delta)+26[binom(k,2)-2hk]+b_s(k-2h),
    b_0=295, b_1=275.

The first tail term is unique. Its root factors have the form
1-(z_s/z_u)q^j, j>=1, each a dyadic unit because
v2(q)=13/10 and v2(z_s/z_u) is 0 or plus/minus1. Subsequent tail
terms have strictly higher value. Define the integer

    n_h=floor(min_(delta,s) v2(R_s,delta)).

If (0,b0,b1) is in N, choose any integral preimage y. Then
b_s=-sum_delta y_delta R_s,delta has dyadic value at least n_h.
It is also in O. In the power basis, a value at least n_h implies that
every integer coordinate is divisible by 2^n_h. Hence

    T is contained in (2^n_h O)^2,
    (2^-n_h O^vee)^2 is contained in T^vee.             (G3)

Thus these small B pairs satisfy the FULL projected arithmetic condition,
and (G1) gives genuine integral lifts for them.

For the ordinary norm, put alpha=log2(a), c=18/5, theta=1/6 and

    x=1+c^2/2=187/25,
    tau=(c^2+2c-1)/2-theta^2=8597/900.

[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|The uniform two-completion remainder bound]] gives

    log2 |sigma R_s,delta|
       <= X_delta-(alpha-13/10) tau h^2+O(h),
    Xmin=alpha x h^2+O(h),
    n_h=(13/10) tau h^2+O(h).

Fix nu=1/20 in O^vee. Choose beta=2^-n_h(nu,0), or the pair
2^-n_h(nu,nu) with BOTH entries nonzero. In the relaxed real source
dual, set gamma0=-Theta_0 beta0-Theta_1 beta1, using the convergent
ordinary theta values at all embeddings. The resulting source values are
exactly -beta0 R_0,delta-beta1 R_1,delta. With the original weights,
all twenty trace coordinates and their Euclidean norm paid, this gives

    ||s(beta)||
      <=2^[-alpha(tau-x)h^2+O(h+log h)]
       =2^[-(373/180)alpha h^2+O(h+log h)].             (G4)

At a3, the exponent coefficient is about3.28439, exceeding8/15.
The relaxed lower-bound claim is therefore FALSE cofinally, even though
the B pair belongs to the exact T^vee and has an integral source-dual
lift. The real gamma0 chosen for (G4) need not be that lift.

This refutes replacing the A-lift coset by an arbitrary real coefficient,
or trying to prove the desired separation from B-component discreteness
alone. It does not refute Q55. The missing cost is precisely the second
term of (G2). It also explains why a sharp ordinary tail frame and a
sharp projected B ideal still cannot by themselves close the argument.

## A fully paid projective-height inequality

Let J_B be the fractional O ideal generated by the two B-coordinate
projections of N^vee. For a nonzero pair beta define

    I_beta=O beta0+O beta1,
    H_O(beta)=[sum_sigma log2 max(|sigma beta0|,|sigma beta1|)
                 -log2 Norm(I_beta)]/20.

Norm here is the determinant covolume in the fixed power basis, also for
fractional ideals. The height is invariant under multiplication by a
nonzero element of F and is nonnegative: I_beta contains each principal
ideal beta_s O. This definition does not assume O is maximal.

Choose an integral basis for Q*, so its metric is G_Q^-1. Let J be the
40-by55 rational matrix of power-basis B coefficients. Set

    C_B^2=max_i (J G_Q J^T)_(i,i),
    C_h=log2(40 C_B)-log2 Norm(J_B)/20.

Cauchy--Schwarz gives every B coordinate absolute value at most C_B||z||.
Every conjugate has absolute value at most40 times the maximum coordinate.
Since I_beta is contained in J_B, the following bound is exact:

    log2 ||z|| >= H_O(beta)
                   +log2[Norm(I_beta)/Norm(J_B)]/20-C_h.  (G5)

No fractional B coefficient was treated as integral. Omitting the
fractional ideal price would invalidate the bound. Formula (G5) excludes
directions with a sufficiently large paid projective height, but supplies
no uniform lower height for the remaining integral duals. In view of
(G3)-(G4), a general repair still has to use their A-lift classes.

## Finite evidence

[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/finite_tests|The finite-test account gives exact certificates for specified lift fibers and three restricted dual cuts]].
These tests do not establish the uniform bound in (G2).

## Controls and remaining link

Eta reverses C and leaves N,T,I_A, the dual and its weights unchanged.
The all-order relaxed countermodel holds at a3 and5. The a5 finite
certificates above test its proper auxiliary source lattice; the positive
value-height consumer for a3 is not transferred to a5. The bank chart
there remains 2^d M=eta modulo3. None of this family includes the
bounded-depth cyclic control tapes.

The direct finite-theta-shear repair is tested and blocked at its exact
scope in [[theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_index|the two-prime Taylor-line barrier]].
The surviving next link is a uniform bound for the cosets delta(beta) in
(G2) over the small-real-lift B ellipsoid. The canonical tests above
show a large gluing gap for both a one-component and a genuinely coupled
pair; they do not prove it throughout that ellipsoid. A useful continuation
must derive quantitative congruences for these cosets from the actual
source recurrence, not replace them by arbitrary representatives or
infer them from source covolume. Recognized published open-problem implications of the uniform gluing gap: none known. No external equivalence is asserted.

The final integer consumer still requires one original positive integer
M equal to the dyadic bank at every prefix and an actual nonzero output
at M. The target, other X_c words, K_c and L527 are unchanged and open.
