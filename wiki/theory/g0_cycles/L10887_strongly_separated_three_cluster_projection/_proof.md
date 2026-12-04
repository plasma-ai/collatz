---
name: theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof
desc: "Argument and exact qualifications for L10887."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof

***

The complete author argument with its stated hypotheses follows. Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]]. The quiet bound (Q), the descent lemma and (BOTTOM) are those of [[theory/g0_cycles/L10886_quiet_lowest_slope_descent/_proof|the proof of L10886]]. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/three_cluster_ratios|Three cluster ratios]] keeps its section 6, with the tests and the open extensions. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters|The cluster argument]] keeps its section 6, with the remaining generality.

Sections 1-5 treat small primitive divisors; section 7 proves that every
remaining actual divisor reduces to exact higher cancellation. The projection
uses section 8 below,
and [[research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces|the complete repunit and synchronization lemmas]].

Verification record: author argument and exact checks only. External premises
retain the qualifications at their consumption sites. No independent review
or promotion is claimed.

## 1. Restricted class and scale

Two genuine three-height canonical triangles each have one label in
each of the same three clusters C0,C1,C2, in temporal and height order.
C0 lies in the initial O(Theta) rows; each cluster has span O(Theta).
There are long nonclosing gaps between clusters AND after C2. Put
Theta>=c log(K+2), retain actual contents s+alpha*t=O(Theta), and assume

    log2(g_j+1)=O(Theta),
    g_j=2^gcd(m_j,d_j)-1,                            (SG)

where m_j is the top-minus-middle height difference and d_j the
middle-minus-bottom difference. The constants in O(Theta) are fixed.
The two height gaps, and the physical terminal gap, exceed

    C_* Theta log(K+2),                              (SEP)

for a sufficiently large fixed C_*. This is deliberately stronger than
constant-ratio logarithmic clustering. It is a specified long-gap class,
not an argument that every remaining support admits these scales.

Claim, conditional on the inputs: a quiet distinct close comparison in
this class supplies an original strict pair. Equivalently the class is
excluded on the no-original-strict event. All actual primitive divisors
are retained in (SG); large ones outside (SG) are not covered.

## 2. Quietness bounds both higher local slopes

Use the notation and exact quiet inequalities (Q) in section 1 of the proof of L10886.
For a noninitial cluster, its incoming and outgoing responses satisfy

    lambda_j=3(w_(j-1)-w_j).

Dividing by the multiplier at a reference label in C_j shows

    |lambda_j/mu_ref|<=2^(C Theta),  j=1,2.             (LS)

This response-difference derivation uses the after-C2 long gap for j=2.
The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes|terminal slope identity]]
supplies the same bound using only internal gaps. Neither argument treats
the closing edge as a free nonclosing window. All constants in
(LS) absorb only local spans, the logarithmic contents and quiet-window
allowances, not either large height gap.

## 3. Eliminate the leading coefficient terms simultaneously

For labels (a,b,c) and (a',b',c'), orient every primitive vector positive
at its top. Put

    U_j=u_j/g_j,
    A_j=U_j 2^(m_j+d_j),
    B_j=U_j 2^m_j.

The exact normalized coefficients at bottom, middle, top are

    (B_j-U_j, -A_j+U_j, A_j-B_j).

Let X=2^m_1, Y=2^d_1, M=2^(m_2-m_1), D0=2^(d_2-d_1).
The ratios M,D0 are local powers of two because corresponding labels
are in the same clusters. Refer the middle and top slopes to b and c.
Their expressions are

    lambda_1/mu_b=-XY eta1+eta0,
    eta1=U1-U2 M D0*(mu_b'/mu_b),
    eta0=U1-U2*(mu_b'/mu_b),

    lambda_2/mu_c=X(Y zeta1-zeta0),
    zeta1=U1-U2 M D0*(mu_c'/mu_c),
    zeta0=U1-U2 M*(mu_c'/mu_c).                        (LE)

Every eta or zeta has rational height 2^(O(Theta)), by the ACTUAL
small-divisor assumption (SG), the actual content bound, and the local
multiplier ratios. Thus each nonzero one has modulus at least
2^(-C Theta), and every one has modulus at most 2^(C Theta).
These are local heights of these specified coefficients after extraction
of X,Y, not local heights of the original long triangle coefficients.

(LS) and large X,Y force, in order,

    eta1=0, zeta1=0, zeta0=0.                           (EL)

For instance a nonzero zeta1 gives |Y zeta1-zeta0|>=Y2^(-C Theta)/2,
contradicting (LS); after zeta1=0, a nonzero zeta0 contradicts (LS)
because X is large. The same domination treats eta1. All residual
constant terms eta0 remain.

The two zeta equalities give D0=1, so d_1=d_2=d. They and eta1 give

    mu_b'/mu_b=mu_c'/mu_c=P_w,
    b'-b=c'-c=r,  S_b'-S_b=S_c'-S_c=F,
    U2=U1/(P_w 2^delta),  delta=m_2-m_1.                (AMP)

Orient r>=0. Its value and F are O(Theta). The integer delta is O(Theta);
no sharper carry bound is needed in this proof. If delta=0, the actual
primitive vectors agree, both higher slopes are zero, and section 8
below supplies the full-constant original-pair projection.

## 4. The nonzero carry has a genuinely local target

Suppose delta!=0. Set v=1-2^(-delta), and

    beta=mu_a-mu_a'/P_w,
    beta0=mu_a-mu_a'/(P_w 2^delta).

All these numbers have rational height 2^(O(Theta)); their definition
uses only the initial labels and the LOCAL shift b to b'. Equations
(EL) retain the exact slopes

    lambda_0=U1(2^m beta-beta0),
    lambda_1=U1 v mu_b,
    lambda_2=0,               m=m_1.                   (RES)

The first-gap response is therefore exactly

    w_0=P U1 [2^m beta-beta0+(v/rho)mu_b].              (WR)

Here P=3^(K-1)/D is the source scale, while P_w is the local word
multiplier. The factor 1/rho is essential. No affine constant was
discarded: (WR) concerns the exact cyclic permutation response of the
whole normalized gap, including its closure.

If beta=0, the lowest whole slope is locally bounded. The quiet descent
lemma then makes lambda_1 zero, contrary to v!=0. Thus beta!=0.
Define the rational LOCAL target

    R=-beta/v,
    V=mu_b/(rho 2^m)=2^(E-S_b-m)/3^(K-b).

(WR) gives the exact error identity

    V-R = beta0/(v 2^m)+w_0/(P U1 v 2^m).              (ERR)

Quietness, initial support locality, actual contents and (SG) bound the
right side by 2^(C Theta-m). Also R and 1/R have modulus at most
2^(C Theta). If R<0, positivity of V contradicts this bound for large
m. If R>0, it is precisely the local-height input needed for a
three-logarithm estimate. The original unproved global ratio-height
assertion has not been restored: the local target was derived AFTER
the simultaneous coefficient eliminations (EL).

## 5. Exact primary-source specialization for R>0

Source interface: [[../library/matveev_2000_linear_forms/_index|Matveev (2000)]],
section 2, Corollary 2.3, display (2.6), its B-star clause and conventions
(1.4),(2.4). The specialization uses the statement and its retained source
card; it is not a proof reconstruction. Its card
records the source statement checked against the print, with proofs
unread. This use is conditional at that statement interface; it is not
a source proof or a claim of independent acceptance. The preprint
carrier's multiplicative restatement is NOT used as a premise.

Let p=E-S_b-m, q=K-b. Then |p|,q=O(K). If R!=1, use the real logarithms

    L=p log 2-q log 3-log R,
    (alpha1,alpha2,alpha3)=(2,3,R),
    (b1,b2,b3)=(p,-q,-1), field Q, degree one,
    (A1,A2,A3)=(log2,log3,max(log H(R),0.16)),
    B*=max(|p|,q,1).

H(R) is max of the absolute coprime numerator and positive denominator.
These choices meet the actual additive Corollary 2.3 hypotheses. If R=1,
omit its logarithm and use n=2. No independence of the three logarithms
is required by this corollary.

Nonvanishing is exact: v3(V)=-q, whereas |v3(R)|<=C Theta from its
local rational height. The long gaps make q>C Theta. Hence V!=R and
L!=0. The corollary's B-star form gives

    |L| > exp[-C_M Theta log(K+2)].

For |L|<=1 use |exp L-1|>=|L|/e; for |L|>1 the multiplicative
distance is at least 1-e^-1. Multiplying by R>=2^(-C Theta) gives

    |V-R| > exp[-C_M' Theta log(K+2)].                  (LOG)

With C_* in (SEP) sufficiently large, (LOG) contradicts the upper
bound 2^(C Theta-m) from (ERR). This excludes delta!=0. The delta=0
case was projected with its full constants and actual nonunit scalar.

This completes the conditional deduction for the restricted class in
section 1. It does not prove Matveev's theorem, change its source grade,
or produce an effective K for the whole probabilistic argument.

## 7. Remove the small-divisor restriction in this three-cluster class

This is an elementary geometric-quotient argument, separate from the
conditional logarithmic input. It does not set a large divisor equal to
one. Write n_j=gcd(m_j,d_j), so the actual odd divisor is 2^n_j-1.
Choose H=C Theta, with C large enough to bound all local unit/multiplier
numerators and denominators by 2^H, all corresponding height differences
by H, and the local slope bound (LS) by 2^H. The definition of H excludes
the actual large n_j.

### 7.1 Quietness makes the divisor exponents comparable

The positive top coefficient satisfies

    2^(m_j+d_j-n_j) <= c_top,j <= 2^(m_j+d_j-n_j+1).

Both actual signed normalizers are positive in the positive-top orientation:
the separated top height makes the top contribution dominate the middle one,
since |c_mid|/c_top<=2 and x_mid/x_top<=2^(1-m_j).
The two top cluster multipliers and actual units have logarithms of
modulus O(Theta). Their width difference is also O(Theta). If
|n1-n2|>C_0 H, one normalized top contribution would exceed the other by
at least a factor two, and their difference would still be exponentially
large in the total width. This contradicts (LS). More explicitly,
the logarithm of their ratio differs from -(n1-n2) by at most 3H+1;
each contribution is at least 2^((m_j+d_j)/2-H), because n_j is at
most half the total width. Thus |n1-n2|<=3H+3 eventually suffices.

If the smaller n_j is at most 8H+16, both are O(H), which is exactly
(SG), with a possibly larger fixed constant. Sections 1-5 apply.
Otherwise both n_j exceed 8H+16. Treat that branch next.

### 7.2 Two leading terms of long geometric sums

Let A,B>0 have numerator and denominator at most 2^H. Consider the
difference of two finite geometric sums with constant coefficients A,B,
binary step sizes n1,n2>8H+16, and nonnegative exponents. Suppose its
modulus is at most 2^H. If both highest exponents E1,E2 are at least
min(n1,n2), their leading terms cancel EXACTLY.

Proof: if |E1-E2|>4H+4, the larger leading term dominates the other
geometric sum, its own tail, and 2^H. Otherwise their difference, if
nonzero, is at least 2^(min(E1,E2)-2H), by clearing the two rational
denominators. Each tail is bounded by its own leading term times
1/(2^n_j-1). Both tails together are smaller than

    2^(min(E1,E2)+5H+7-min(n1,n2)),

which is less than half that nonzero leading-term lower bound. The
remaining difference would exceed 2^H, contradiction. The same argument
can be applied to the next terms after the leading terms cancel.
If both next exponents are still at least min(n1,n2), their exact
cancellation together with the first gives n1=n2. If just one side
has a further large term while the other has only an exponent-zero
term or no term, the difference cannot be small. Exponent-zero terms
are retained; they are the exception in 7.3, not silently deleted.

The bound on a geometric tail is independent of the number of terms.
No fixed-dimensional S-unit theorem is applied to a growing expansion.

### 7.3 Apply the lemma to the actual primitive vectors

Put m_j=p_j n_j, d_j=q_j n_j. Exact primitive division gives

    c_top,j=sum_(l=p_j)^(p_j+q_j-1) 2^(l n_j),
    -c_mid,j=sum_(l=0)^(p_j+q_j-1) 2^(l n_j),
    c_bottom,j=sum_(l=0)^(p_j-1) 2^(l n_j).              (GS)

These are integer identities for the actual coefficients. The two local
normalizer/multiplier factors are the A,B in 7.2. Their slopes satisfy
(LS), so the lemma applies.

If both q_j>=2, the first two top terms cancel, forcing n1=n2. Since
|m1-m2| and |d1-d2| are at most H<n1, divisibility then gives m1=m2
and d1=d2. The common primitive vector and first cancellation give
zero WHOLE top slope. The middle slope is the common large integer
coefficient times a local rational difference. Its nonzero lower bound
would exceed (LS), so its whole slope is zero as well. Section 8
below gives the original-pair projection.

If exactly one q_j is one, cancellation of the first top terms leaves
an unmatched large term on the other side, impossible. If both q_j=1,
both top coefficients are single powers of two, so their exact leading
cancellation already makes the whole top slope zero. Apply the lemma
to the middle sums. If both p_j>=2, their first two large terms cancel
and force n1=n2, whence m,d and the primitive vectors agree. If just
one p_j is one, the other has an unmatched large second middle term.
Finally p1=p2=1 gives both bottom coefficients equal to one. The
bounded-lowest-slope descent lemma applies and makes the middle slope
zero as well; the exact three-cluster classification/projection handles
that case. This is why the exponent-zero terms must remain.

Thus every large-divisor quiet comparison in the stated three-cluster
class has both higher whole slopes zero and supplies an original pair
if distinct and close. This branch needs only constant-ratio long-gap
separation; the extra log K in (SEP) is required by the small-divisor
R>0 logarithmic branch. Together with sections 1-5, the three-cluster
result retains ALL primitive divisors.

## 8. Three separated clusters: exact high cancellation is enough

Here each genuine triangle has one label in each of the same three
clusters: (a,b,c) and (a',b',c'), with a,a' initial. Suppose the WHOLE
middle and upper cluster slopes are already known to be zero. This is
a hypothesis; section 6 of the cluster argument states the remaining generality, while
sections 1 to 7 above supply the strongly separated subfamily.

Write m=h_c-h_b, d=h_b-h_a, g=gcd(m,d), and use the positive-top vector

    c_a=Q(m,g), c_b=-Q(m+d,g), c_c=2^m Q(d,g),
    Q(n,g)=(2^n-1)/(2^g-1).

The separated height gaps make m,d, and their primed versions large.
From zero middle slopes, the quotient Q(m+d,g)/Q(m'+d',g') is a power
of three. L8571's elementary repunit classification implies m+d=m'+d'
once these widths exceed 63. The possible unequal divisor pairs at the
same width are only {1,2} or {3,6}.

Zero upper slopes likewise make Q(d,g)/Q(d',g') a power of three.
If both quotients are nontrivial, their large lengths force d=d', hence
m=m' and g=g'. If both are one, g=d and g'=d' are large, so the small
unequal-divisor exceptions in the middle equality are impossible; again
g=g', d=d', m=m'. A one/nontrivial match would have nontrivial length
2 or 6, excluded by the large d. Thus the actual primitive vectors agree.

The two slope equalities now imply b'-b=c'-c=r and equal exponent sums
F on these two upper segments. Orient r>=0. They also imply
u2/u1=2^F/3^r, so s1=s2+F>=F+1. Their local position shifts give
F=O(Theta), while m is much larger. Hence c_c is divisible by 2^(F+1),
and c_a,c_b are odd with c_a+c_b=-c_c. The actual divisibility of T1
forces x_a=x_b modulo 2^(F+1). Thus the lower segment from a to a+r
is the same actual word v as b to b'. Let w be c to c', which so far
only has the same length and exponent sum. Retaining both constants gives

    Z=u2[c_a(x_(a+r)-x_a')+c_c(C_v-C_w)].               (3C)

If the lowest slope is zero, alias spacing applies. Otherwise (BOTTOM)
makes all states in this low pair at most 2^(C Theta). Also

    c_c/c_a > 2^d-1,
    C_v!=C_w implies |C_v-C_w|>=2^(-F),
    |u2|>=2^(-C Theta).

The long lower height gap d makes the second term in (3C) dominate the
first and the allowed interval |Z|<2, unless C_v=C_w. Thus the constants
are equal. A valuation word of fixed length and total exponent is uniquely
determined by its full affine constant (the retained recursive binary
decoding), so v=w. L8601 applies, with

    Z=u2 c_a (x_(a+r)-x_a'),
    N(u2 c_a)=strip23(c_a)>=1.                          (3P)

This proves original-pair projection for the stated exact-cancellation
subclass. The scalar need not be a 2,3-unit. The retained long comparison
(9,153,283)/(5,154,284) is the first test: c_a=2^76-1 and the scalar is
25185954575304774473045/486. It remains unchanged.
