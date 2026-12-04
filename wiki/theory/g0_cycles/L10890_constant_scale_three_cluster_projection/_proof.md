---
name: theory/g0_cycles/L10890_constant_scale_three_cluster_projection/_proof
desc: "Argument and exact qualifications for L10890."
tags: []
sources: []
created: 2026-10-29T00:48:18Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10890_constant_scale_three_cluster_projection/_proof

***

The complete author argument is the three sections below. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|The literal-source conventions]] state its definitions. [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|The proof page of L10887]] holds the three parts shared with that claim: the class notation with (SG), (LS), (EL) and (AMP) in its sections 1 to 3, the geometric-quotient argument in its section 7, and the original-pair projection in its section 8. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/constant_transport|Constant transport]] keeps the three-triangle control.

The small-divisor branch uses complete affine constants and literal {1,3}-word recovery. The large-divisor branch retains exact geometric quotients and every unit-bottom exception. The result does not exhaust support patterns or establish the carrier events.

Verification record: author derivation and exact rerunnable evidence only. The finite local cover used by L10894 is exhaustively checked by the owning entry point; it is not an independent review or ordinary integer coverage. No external source proof is accepted or promoted.

## Class, notation and conclusion

Fix all local-span, content and quiet-bound constants, and let
Theta>=c log(K+2). Each of two genuine three-height triangles has one
label in each of the same three clusters C0,C1,C2, in temporal and height
order; C0 lies in the initial O(Theta) rows. Cluster spans and the actual
contents s+log2(3)t are O(Theta). Assume quietness on the two internal
gaps, and both internal physical and height gaps greater than C_*Theta
for a sufficiently large fixed C_*. No after-top window is assumed.

For ordered labels (a,b,c), put m=h_c-h_b,d=h_b-h_a,
g=2^gcd(m,d)-1 and U=u/g. The actual positive-top primitive vector is
((2^m-1)/g,-(2^(m+d)-1)/g,2^m(2^d-1)/g). The quiet response is
w_j=P*Lambda+(1/3)sum_(k>j)lambda_k, where lambda_k is the complete
normalized slope of the difference on cluster k. All canceled labels and
primitive divisors remain in the presentation.

Every distinct close comparison in this class supplies an original strict
ordinary pair. This is a deterministic implication on the stated events;
it does not establish their probability or exhaustion of support patterns.

## Constant-scale residual rigidity

**Standing: proved as a deterministic author implication from the stated
class hypotheses.** Its probabilistic use remains conditional on the
simultaneous carrier, type and quietness events. The proof needs the small
primitive-divisor hypothesis SG here; the retained geometric-quotient
argument handles the other divisors separately.

Use the three-cluster notation after simultaneous leading elimination (EL) and actual amplitude equality (AMP). In particular, these are actual
normalized primitive coefficient vectors, not arbitrary signed units:

    d'=d, P_w=mu_b'/mu_b=mu_c'/mu_c=3^r/2^F,
    delta=m'-m, U2=U1/(P_w*2^delta), v=1-2^-delta.

Let z_i=T_(0->i)(0), x_i=mu_i(x0+A_i), F0=x0/P=3A_K<32,
C_i=mu_i(A_K-A_i), and let c_b,c_c be the normalized inverse constants
of the words b->b' and c->c'. Thus 0<=C_i,c_b,c_c<=64. Put

    kappa=z_a-z_a'/P_w+c_b,
    E0=C_b+z_a'/P_w-c_b.

Direct substitution gives the complete identity

    (Z-F0*w0)/U1
      = (2^m-1)*kappa - v*E0 +
        2^m*(2^d-1)*(c_b-c_c).                      (KR-ID)

Here w0 is the actual first-gap response
P*Lambda+(lambda_1+lambda_2)/3. In particular it retains the cyclic
1/rho factor in the expanded response. Nothing conditions on observed
normalizers or drops a closing constant.

### Explicit domination check

Choose H=C*Theta>=6 large enough that

* 1/|U1|, |w0|, |v|, |E0| and |kappa| are at most 2^H;
* any nonzero c_b-c_c and any nonzero kappa have modulus at least 2^-H.

These bounds are local: c_b-c_c is in 3^-r Z, and kappa is in
3^-r 2^(-S_a-S_a') Z. The initial labels, r,F,delta, actual contents
and log2(g1+1) are O(Theta). No global exponent is smuggled into H.
The quiet bound is absolute at the initial first gap. If |Z|<2, KR-ID gives

    |(2^m-1)*kappa+2^m*(2^d-1)*(c_b-c_c)|
        <= 2^(2H+6).                                (B)

For example, m>=3H+8 and d>=2H+3 suffice for the following deductions.
If c_b-c_c is nonzero, its large term dominates the kappa term by the
displayed floors, contradicting (B). Hence c_b=c_c. If kappa is nonzero,
(2^m-1)|kappa|>=2^(m-H-1)>2^(2H+6), again impossible. Hence kappa=0.
The bounds are independent of the sign of the local carry target.

### Backward uniqueness and its exact use

For words over {1,3}, W -> T_W(0) is injective. A nonempty image t is
positive and congruent to 2 modulo 3 in Z_(3). Candidate predecessors are
p1=(2t-1)/3 and p3=(8t-1)/3, and p3-p1=2t=1 modulo 3. A positive
predecessor must be 2 modulo 3. They cannot both satisfy that condition.
The zero exceptions do not create a second candidate: p1=0 gives p3=1;
p3=0 gives p1=-1/4. Empty words are distinguished by image zero. Induct.

The equality c_b=c_c, together with their already equal multipliers, gives
the same upper words. The equality kappa=0 says
T_(p.w)(0)=T_q(0), where p,q are the actual initial prefixes of lengths
a,a'. All their letters are nonclosing letters in {1,3}. Thus q=p.w,
a'=a+r and x_a'=T_w(x_a). KR-ID's companion exact gap identity now gives

    Z=U1*v*(x_b-x_a).

For delta=0, Z=0. For delta!=0, |v|>=1/2 and d>=2 give
|Z|>=2^(h_b-H-2)>2 at the stated separation. This contradicts closeness.
Thus the small-divisor three-genuine-cluster class has no distinct quiet
close gap at **constant-ratio** separation. Matveev and a sign theorem are
unnecessary for this class. The large-divisor branch retains its original
pair projection, not a claim that every such gap is zero.

## All primitive divisors and the original-member conclusion

The terminal slope lemma supplies local bounds on both higher whole slopes
using only the two internal responses. The simultaneous elimination in
section 3 of the proof of L10887 therefore applies without its after-top
window. When both actual divisor exponents are O(Theta), it supplies EL
and AMP above. Residual rigidity excludes a distinct close gap in that
branch using only constant multiples of Theta.

For the other divisors, use the complete geometric-quotient proof in
section 7 of the proof of L10887. Quietness first makes the divisor
exponents comparable. Its two leading geometric terms force exact
cancellation; pure-power top and unit-bottom exceptions remain. That
argument needs only the local slope bounds and constant-ratio separation.
In the unit-bottom case it uses L10886. Hence both higher whole slopes
vanish. The repunit classification, actual binary synchronization and
full affine-constant projection in section 8 of the proof of L10887 give an
original lower pair. Its scalar is u2*c_low; the positive integer
strip23(c_low) is retained and need not equal one. Thus a distinct gap
below two supplies a strict original pair. The long-return scalar
25185954575304774473045/486 remains a mandatory example.

The entire proof is elementary relative to the stated deterministic
source and carrier bounds. The optional Matveev argument for the stronger
L10887 hypotheses is not a premise of this conclusion.
