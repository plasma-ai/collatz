---
name: theory/g1_tower/L3373_completed_witness_plateau/_proof
desc: "Every finite depth threshold admits a genuine pd anchor with completed-witness paid loss and no bonus after charging price."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3373_completed_witness_plateau/_proof

***

## Convention and exact finite witness

Use the positive-three chart Y=x_0+1 and the full mixed norm of
[[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370, which includes every full-source cut and excludes the actual root]].
At anchor (t,d) take causal E=t+d, full price Pi=Y+S_t and
r=2^E/(Pi*D_min). A later anchor (t',d') qualifies at threshold D when
3d'-2(t'-t-d)>3D. Completing its block includes its entire odd run and
even gap, up to the next anchor. Present domination compares 3d-2t
against every future time.

At seed 1764009, bank 1764010, the old anchor is (17,3), its first
witness is (21,4), and completion ends at (26,1), with clearance 10.
The exact minima are

    E_old=20, w_old=(-192,-128), D_old=35454016/175099,
    E_new=27, w_new=(24576,16384), D_new=4538114048/175099,
    r_old=837493088931/285275386187584 < 1/2,
    r_new=1831597385492097/623897273598550016,
    r_new/r_old=17597365263/17597365376 < 1.

Both primitive images are (3,2), up to sign, at effective precision 14.
Their value is 323*2^14. Exact full-orbit replay reaches the terminal
one/two cycle and verifies present domination. A separate Fraction
implementation checks all nonsingular triples against the exact rational
optimizer. The following family proves the all-threshold statement
without assuming that arbitrary positive integers converge.

## Arbitrary depth, exact dual norm and full-lattice exclusion

This is not an isolated small-depth exception. Fix any integer D>=3 and
choose k>=max(14,2D+8). Put A=3^k, B=2^k, x=B/A, and choose an odd m>1
such that the positive integer bank

    Y=(4Bm-2)/3

realizes the block types

    (1,1), (k,1), (1,1), (D,1), (D+1,1),

followed by an anchor of depth one. Such banks exist; the pd construction
below supplies them with a complete known future. Write q=2/3 and

    b4=(64/9)q^D, b5=2*b4*q^(D+1), c=28/9.

The six consecutive cuts, with the entire prefix retained, have

    t=(0,2,k+3,k+5,k+D+6,k+2D+8),
    O=(0,1,k+1,k+2,k+D+2,k+2D+3),
    h=(1,4/3,(8/3)x,(32/9)x,b4*x,b5*x),
    S=(0,2/3,2/3+(4/3)x,2/3+c*x,
       2/3+(c+b4/2)x,2/3+(c+b4/2+b5/2)x).

The old cut is index3, the witness index4 and its completed endpoint index5.
Their clearance is3(D+1)-2=3D+1, so the old anchor qualifies at threshold
D0=D, not just at a fixed threshold three. The two causal precisions are

    E_old=k+D+5, E_new=k+2D+9.

The exact lift of the primitive image(3,2) on triple(0,1,2) is

    z=(12x,-21x,6)/(2-3x),
    N=(6+33x)/(2-3x)<4.

It remains a minimum lift after all three later cuts are included. An exact
dual certificate is

    alpha=(5+3x)/(2-3x),
    beta=(-9+24x)/(2(2-3x)),
    gamma=-(3+6x)/(2-3x).

The functional ell_j=alpha+beta*S_j+gamma*h_j equals(1,-1,1) on the first
three cuts and satisfies |ell_j|<=1 on the others. Consequently
3alpha+2beta=N is a lower bound for every lift, and the displayed lift
attains it. Here are all parameter inequalities needed for feasibility.
For a later point S=2/3+c_j*x, h=b_j*x,

    ell_j-1=x[A_j+B_j*x]/(2-3x),
    A_j=14-(9/2)c_j-3b_j, B_j=12c_j-6b_j.

At cut3, A=-32/3 and B=16. At cut4,
A=-(21/4)b4 and B=112/3, so ell4<=1 follows from x<=q^D.
At cut5, A=-(9/4)b4-(21/4)b5 and B=112/3+6b4. Its positive crossing
is at least (81/253)q^D>(8/27)q^D: discard the positive b5 numerator
term and use b4<=512/243 to bound the denominator by 112/3+6*(512/243).
Hence x<=q^(D+3) suffices. For all
three points -12<A<0 and 0<B<50. Since x<1/100, ell_j+1 has numerator
at least4-18x>0. The chosen k satisfies all these bounds.

Every Gamma_E vector w=(u,v) satisfies

    3(Yu+v)=4Bm*u+(3v-2u),

so 4B divides J=3v-2u at either stated causal precision. If w is off the ray(3,2),
then |J|>=4B. For every full-window lift,

    |3v-2u| <= max_j|3S_j-2|*sum|z_j| = 2*sum|z_j|.

Thus an off-ray vector costs at least2B. On the ray, integrality gives
w=lambda(3,2), and the congruence requires respectively

    lambda_old divisible by2^(D+3),
    lambda_new divisible by2^(2D+7),

because m is odd. The candidate costs are these powers times N<4, both
strictly below2B when k>=2D+8. These are therefore the complete root-excluded
minima, with no Gaussian, Fourier-support or formal-divisor substitution.
Their complete gcd is |lambda| and primitive effective precision is k+2 at both ends. Since

    Pi_new-Pi_old=(b4+b5)x/2>0,

we obtain

    r_new/r_old=Pi_old/Pi_new<1,
    r_new*Pi_new=r_old*Pi_old,
    r_old=4B/(Pi_old*N)<1/m<1/2.

Here Pi_old=4Bm/3+c*x and N>3. So even charging the entire price loss cannot assign a strictly positive
uniform gain to every such event: the unpriced quality is exactly flat.
This refutes that local premise at arbitrarily large finite depth thresholds.

## Positive-integer closure and present domination

To give the family a pd anchor without any conjecture about convergence,
let W be the complete prefix consisting of the listed five blocks followed
by one final odd step. Its length is T=k+2D+9 and its odd count O=k+2D+4.
Write its exact affine chart identity as

    2^T R_T=3^O Y+v.

The last letter is odd, so 3 divides v. Choose a positive odd G satisfying

    2^G == 2^(-T)*v-1 (mod 3^O),

and define

    Y=[2^T*(2^G+1)-v]/3^O.

The congruence makes Y integral. Its right side modulo three is-1, so G is
odd. Such a G exists: 2 has order2*3^(O-1) modulo3^O. This order statement
follows directly by induction from v3(4^(3^r)-1)=r+1, expanding
(1+3^(r+1)u)^3; no external theorem is imported. Add a multiple of this
order to G until Y is positive and the induced odd m exceeds one.

Modulo 2^T, this Y is exactly the parity residue of W. Reverse each letter
over the dyadic integers: 2R/3 is even and 2R-1 is odd, so each step fixes
its required parity. An integral starting bank in the resulting residue
realizes the full finite word. Hence the one positive
integer Y-1 realizes its entire prefix. The next chart is exactly2^G+1,
so x_T=2^G, and G even steps lead to x=1. The last anchor of W has depth
one because G>=1. This also proves the asserted original formula
3Y+2=4Bm with odd m: it follows from the first block and the exact depth k
of the second anchor.

After the old anchor, the only later anchors before the terminal cycle are
the witness of depth D+1 and the endpoint of depth one. Their scores relative
to the old score3D-2(k+5) are respectively1-2D and-7D-3, both negative.
The terminal depth-one scores are later and smaller still. Thus the old
anchor is present-dominated on the entire actual orbit. Inside each odd run the score decreases by five per step; during its following even gap the score stays below the preceding anchor score. Thus the comparison covers every future time, not only anchors. The all-threshold
counterfamily is made of convergent positive integer orbits; it does not
assert one H1 orbit or refute an eventual bank-dependent H1 selection.


The equality after charging price attains the nested lower bound in
[[theory/g1_tower/L3371_mixed_window_value_width/_index|L3371, with zero additional local bonus]].
The construction uses one positive integer for its entire prescribed prefix
and known future, rather than a different bank at each cut. It is nevertheless
a family of different integers as D varies. An eventual estimate conditioned
on tending H1 is outside this counterexample's scope.

The dual and lattice arguments transport algebraically to both control maps.
The displayed coefficients, odd multiplier m and closure to the positive
one/two cycle are specific positive-three calculations; no exclusion of a
control-map orbit is inferred.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
