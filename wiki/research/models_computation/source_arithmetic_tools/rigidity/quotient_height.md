---
name: research/models_computation/source_arithmetic_tools/rigidity/quotient_height
title: "Full-conductor contact forms and the paid quotient norm"
desc: "An exact rank-two lift and odd-coset minimization isolate the remaining same-original height estimate."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T12:52:21Z
---

# Full-conductor contact forms and the paid quotient norm

***

At one hypothetical positive ordinary binary source, useful contact forms
exist at cofinal orders and keep their entire primitive valuation after
transport to the original. The remaining quantitative problem is an upper
bound for their fully paid coefficient norm. Neither a lattice index nor
cofinality supplies that bound.

## Setting and held construction

Use q y_(j+1)=p y_j+c e_j with c=p-q and binary e_j. The native triples
(p,q,c0) are (9,8,0),(243,128,106),(2187,2048,0), with
y_j=c u_j+c0. The unchanged positive original N has chart
y0=(aN+b)/h, where (a,b,h) is (1,5,2),(115,251,36),(139,2363,128).
Every shift s retains C_s=q^s y_s-p^s y0 and every endpoint of this one
path. Native entry and generation guards are additional conditions.

For m=2d and E_m=sum_(j<m)e_(s+j)X^j, define

    L_d={(A,P) in Z[X]^2: deg A,deg P<=d, AE_m-P=0 mod X^m},
    D_d=det(e_(s+i+j+1))_(0<=i,j<d).

[[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|The saturated contact theorem]] supplies these links:

1. If D_d!=0, L_d has rank two. For any integer basis R_i=(A_i,P_i),
   A1 P2-A2 P1=kappa X^m and |kappa|=|D_d|/g_T, where g_T is the
   gcd of the maximal convolution minors.
2. The whole actual prefix gives integral images
   alpha=p^(d+1)A(q/p), eta=c p^d P(q/p), and
   k=(alpha y_s+eta)/q^m. Their two-coordinate determinant is p c kappa.
3. If D_d is odd, the image map modulo 2 is invertible. Exactly one of
   R1,R2,R1+R2 has alpha,k odd. It has a nonzero value and loses no
   2-adic precision on dividing its complete affine gcd.
4. A hypothetical infinite positive ordinary source has nonperiodic
   digits. Their series over F_2 is nonrational, so odd D_d occur
   cofinally at each fixed s. The separate
   [[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|finite-state repetition argument bounds their locations]]:
   with B=bitlen(y0), the first is at most B+s+1 and the next after d
   is at most 2^(d+1)+B+s+2. These bounds concern ordinary odd orders,
   not a subsequence also satisfying a height estimate.
5. The full original pair is

       a_o=alpha p^s a,
       b_o=alpha(p^s b+h C_s)+eta q^s h.

   Its slope and content g=gcd(a_o,b_o) are odd. Its primitive value
   has exact valuation K=(s+2d)v2(q)+v2(h). For the positive charts its
   complete polynomial price is h q^s B_s(R)/g, where

       B_s(R)=p^d[p y_s H_beta(A)+c H_beta(P)], beta=q/p,
       H_beta(F)=sum_i |F_i| beta^i.

All five links are author-recorded proofs. They remove source vanishing
and conductor collapse for this family, but do not control its size.

## Exact optimization after all content

[[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|The paid quotient construction]] inverts the image over Q.
It gives rational pairs V0,V1 with original images
(slope,value/2^K) equal to (1,0),(0,1). Their coefficient denominators
are odd and retained. Define

    F_(N,s,d)(u,v)=h q^s B_s(u V0+v V1),
    mu_(N,s,d)=min_(u,v odd integers) F_(N,s,d)(u,v).

A minimizer has coprime u,v. If D clears its coefficients minimally,
the cleared pair is coefficient-primitive and its full original affine
gcd is exactly D. Thus F is the complete price after clearing and
content division. The normalized image is (u,2^K v-Nu), and

    mu_(N,s,d)>=|uN|+|2^K v-Nu|>=2^K|v|>=2^K.

This floor holds at every actual finite source. Under a hypothetical
forbidden infinite source, an incompatible upper estimate would be a
valid contradiction. The floor does not prohibit that proof strategy.

This minimum covers the balanced degree-d, precision-2d space with odd
primitive slope and exact K. Higher accidental valuation, unbalanced
degrees and all other generated forms are distinct problems. The integral
contact minimum is also distinct: it minimizes before arbitrary rational
normalization and full affine content division.

The finite algorithm is exhaustive. A unimodular LLL coordinate change
transports the parity coset; a Gram projection bounds one coordinate;
convexity restricts the other to parity neighbors of finitely many
breakpoints. LLL itself does not certify optimality. The
[[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence includes 150 independent complete rectangle comparisons]]
and 342 full original quotient minima at eligible native/control windows.
Within each finite family the original is fixed over all d and s;
between families it changes. These are formula checks, not an
asymptotic source estimate.

## Exact failures and repaired links

The [[theory/models_computation/fixed_source_rigidity/L11286_bordered_hankel_content/_index|bordered determinant]] gives
(pD,q^(2n-1)delta-p y_s D) after removing the forced scalar
q^((n-1)^2)c^(n-1). Its apparent quadratic conductor is not primitive
conductor. At odd delta, D/delta=r/t in lowest terms leaves the odd
quotient price t/gcd(p,t), and a large 2-part of r consumes precision.
The saturated two-coordinate parity selection repairs this collapse.

Image index one still does not pay a prescribed polynomial direction.
[[theory/models_computation/fixed_source_rigidity/L11289_index_one_lift_overhead/_index|The single-impulse family]] at 9/8 has index one,
a primitive affine value q^(2d), and a unique balanced lift whose
polynomial/affine price ratio is at least p^(d+1)/(q^d+2p), tending
to infinity. The source grows with d. This refutes the index-to-price
inference, not the eventual same-source estimate or the existence of a
different cheap direction.

Direct bounds on the (d-1)-row binary contact cofactors leave
(d-1)^((d-1)/2). Together with |D_d|>=1 this is superexponential and
does not supply an exponential saving. It is not a lower bound on the
optimum. Grouping before Hadamard also retains the full block price,
as the [[research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections|survivor analysis derives]].

## Integral transitions and the remaining metric

[[theory/models_computation/fixed_source_rigidity/L11293_integral_contact_transitions/_index|L11293]]
gives an explicit integral frame at the first odd order t, with determinant
-X^(2t). Every later saturated contact basis has S_D=U_D S_t, with U_D
integral of degree at most D-t. Products of intermediate odd denominators
therefore need not be charged. At one unchanged source the integral evaluation
T_D=p^(D-t) U_D(q/p) maps its fixed initial quotient vector k to
q^(2(D-t)) k_D. Its row lattice has odd index |kappa_D| in the complete
congruence lattice z dot k=0 modulo q^(2(D-t)). The polynomial lift of this
evaluated lattice still requires a norm estimate.

The same-source 9/8 example N=7361771, word 01001010, has exact fully paid
minima mu3=9135964160 and mu4=778176561152. Its normalized price rises by
742127/557615 even though both contact determinants are units and the
transition has coefficients 0,+/-1. The complete affine refunds are 9 and 1.
Thus monotonicity at every odd order is false; a cumulative or eventual
estimate is not refuted by this example.

A stronger sufficient condition is a cofinal bound on the absolute weighted
coefficient norm M_beta(U_D)<=C rho^(D-t), with rho<q^2/p. The exact source
congruence forces p^(D-t) M_beta(U_D)(|k0|+|k1|)>=gcd(k0,k1)q^(2(D-t)).
No such upper bound is supplied. The infinite q=2 control passes every
identity and must have enough transfer growth. The general fully paid
quotient bound can be weaker than this integral-frame criterion, because it
also uses rational polynomial lifts and their complete affine contents.

## Remaining proof sketch

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|unbalanced window extension]]
gives a second exact price model. Its polynomial and state norms agree
within a fixed-original factor, and localized zero-image corrections pay
their full clearing denominators through the entire original affine gcd.
At the native GE class the eventual 5-primary image is an explicit
index-25 congruence. Its first affordable horizon and real quotient price
remain unknown. An extra numerator degree improves one unchanged-source
example but still permits an exact guard penalty above 65.80 elsewhere;
the guarded quantity can also have a nonattained infimum. These results
do not change this page's balanced degree allowance or retire its
conditional height question.

The open [[theory/models_computation/fixed_source_rigidity/L11291_native_odd_quotient_height/_index|native conditional height supplier]] asks for C(N)>0 and
epsilon(N)>0, independent of s, with cofinally many eligible d at each
fixed s satisfying

    mu_(N,s,d)<=C(N) 2^K exp(-epsilon(N)d).

**[GAP 1: unknown]** No binary-source-conditioned bound on these weighted
cofactor ratios or their cancellations is proved. At any fixed s the
displayed estimate contradicts the floor. Conversely, absence of the
stated native sources makes the assertion vacuous. It is not known to
be a strictly weaker keystone. L11284 is the alternative module-remainder
height statement on the native u domain. Extending either supplier to
every positive y, without its native coset, would be a stronger comparison
at the larger ratios; that extension is not part of either filed claim.

**[GAP 2: partly held, height selection unknown]** Odd-order locations
have the explicit exponential bound above. A finite effective consumer
still needs explicit dependence of C(N),epsilon(N) on N and a way to
locate orders on which the required height bound holds. A cofinal
height-good subsequence has no supplied cutoff or gap bound. Thus neither
O(log N) lifetime nor explicit same-root GE_bin credit follows. At y0=q^M,
an M-zero prefix has no nonzero state Hankel
determinant of order >=2 wholly inside it. This is a finite coverage
control, not an infinite counterexample.

**[GAP 3: unknown]** Native guards, admissible generation, occurrence on
every hypothetical forbidden orbit, arbitrary H1, cofinal selection,
mixed-source stabilization, complete native payment and other orbit
classes remain. These three language exclusions alone do not settle the
whole conjecture.

The next coefficient question relates successive odd normal orders of
one path, keeping its original bank, to bound either the paid norm or
the spacing an effective consumer needs. The rational basis makes the
quotient available for a source-conditioned estimate. Its finite tests
do not refute that estimate; the index-one control requires it to use
the original rather than just image index.

The positive infinite 3/2 ceiling path satisfies the contact algebra and
parity argument and retains its full price. A saving must use restrictions
it fails. Signed 0,-1 are eventually constant and lack cofinal unit
orders. The 3x-1 cycles retain their signed charts; complete 5x+1 control
cycles have multiplier 125/128<1. The separate full-native beta=2 system
has growing corrections and lies outside these beta<1 estimates.
