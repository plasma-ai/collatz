---
name: theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_proof
desc: "Complete author proof and exact scope of L12423."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_proof

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

Let R=Z[1/6]. For H(x)=lambda*x+mu with lambda,mu in R and lambda!=0,
at q=Y/d in lowest terms and r=H(q), every prime p>=5 satisfies

    v_p(den(r))=max(v_p(d)-v_p(lambda),0).

Indeed mu is p-integral. Negative valuation of lambda*q cannot cancel with
mu; otherwise both summands are p-integral. In particular den(r)|d.

**Converse (proved).** For two rational cyclic words of the same ratio, with
fixed points Y/d and Z/f, a free affine intertwiner between suitable positive
repetitions exists if and only if f|d. Choose a positive integer lambda with

    lambda*Y == (d/f)*Z (mod d)

and put mu=Z/f-lambda*Y/d in Z. This is possible because gcd(Y,d)=1.
Take repetitions making the clocks equal. Their slopes agree, and mapping
fixed point to fixed point is exactly the affine intertwining identity.
Thus H can be chosen in Z[x]; a bounded slope box need not contain it.

For positive unit slopes, exact denominator and the numerator coset modulo
<2,3> are necessary and sufficient. For signed unit slopes replace that group
by <-1,2,3>.

**Signed-unit counterexample to the unsigned-coset obstruction.** Put

    U=(1,1,2,3), q_U=73/47,
    V=(1,1,3,1,1,1,1,2,1,2,1,3,2,1,2,5), q_V=25/47.

Both points are minima, and

    H(x)=(11-4x)/9,   T_V H=H T_(U^4).

The subgroup <2,3> modulo 47 has order 23. The quotient 25/73 is 10 modulo
47 and lies outside it; the signed unit -4/9 is 10 modulo 47. Positivity at
the actual source is satisfied despite the negative slope. The positive
nonunit free map H(x)=10x-15 joins the same cycles. The unsigned obstruction
therefore applies only with the positive unit-slope restriction.

`native_controls.py` checks complete declared classes with every smaller
start resolved, never silently dropping a timeout. Adding -1 also joins the
two unsigned classes at d=167 and d=191. The classes at d=73 remain distinct;
d=55 separates exact denominators 55 and 11. Complete ratio-class
bounds use the exact inequality 2^A B^N>(3B+d)^N.

The set of same-ratio cycles with denominator dividing d is finite, by
scaling to the native integer map and the minimum bound. Its least-minimum
member cannot have a free affine dip. Conversely, every member with a
smaller member has such a transfer. Thus unrestricted affine residuals are
exactly these denominator-downset minima. This classification does not
construct a smaller member.

For the unit converses, choose a unit lambda representing Z/Y modulo d. Then (Z-lambda*Y)/d lies in Z[1/6]. Equal-clock repetitions give the full identity exactly as above. Negative lambda is allowed only in the signed case. The valuation argument also covers lambda*q+mu=0, with denominator 1.
