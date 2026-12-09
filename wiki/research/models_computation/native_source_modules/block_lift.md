---
name: research/models_computation/native_source_modules/block_lift
title: "Paid binary block lifts and two-contact pole cancellation"
desc: "Complete original-price transfers, a single-contact positive-root obstruction, and a useful two-contact pole-cancellation construction with its uniform metric still open."
tags: []
sources: []
created: 2026-10-29T22:30:00Z
updated: 2026-12-09T06:46:49Z
---

# Paid binary block lifts and two-contact pole cancellation

This is an author-recorded algebraic transfer and a limitation of one
construction. It supplies neither an infinite ordinary source nor a uniform
useful-height bound. It acts on the three specified binary languages, not
on arbitrary literal Collatz words or changing reset multipliers.
The [complete native argument](argument.md) and its full-target gaps remain.

## Block dictionary at the unchanged original

Write a literal shortcut step as x'=(3x+1)/2 at an odd input and x'=x/2
at an even input. For a parity word w of length ell with a odd inputs,
put p=3^a, q=2^ell, beta=q/p and z=X^ell/p. Its normalized correction is

U_w(X)=sum_(k=0)^(ell-1) e_k X^k/3^(e_0+...+e_k).

The whole ordinary endpoint is q x'=p x+c_w, where c_w=p U_w(2).
The three pairs, with their literal bits in temporal order, are:

| p,q | w_0 | w_1 | c_0 | delta=c_1-c_0 | s |
| --- | --- | --- | --- | --- | --- |
| 9,8 | 110 | 101 | 5 | 2 | 1 |
| 243,128 | 1110110 | 1101110 | 251 | 36 | 2 |
| 2187,2048 | 11110111000 | 11110110100 | 2363 | 128 | 7 |

In each case U=U_(w_0) has nonnegative coefficients, U(0)=1/3,
U(2)=c_0/p, and

V=U_(w_1)-U=delta X^s(X-1)/(p 2^s),
V(2)=delta/p.                                                     (B1)

These identities follow directly by summing the odd contributions; the
two words move the same odd step one position to the right. Set c=p-q>0.
The original chart y=(cN+c_0)/delta gives q y'=p y+c e for block e.
When an application requires integral y, its chart residue remains a
hypothesis. The algebra below also records rational y without pretending
that it is an ordinary integer. The original N and all literal endpoints
are unchanged throughout any one application.

For a B-block prefix e_0,...,e_(B-1), let
D_B(z)=sum_(j<B)e_j z^j and S_B(z)=sum_(j<B)z^j. The full native
correction polynomial, including every odd contribution, is exactly

E_(ell B)(X)=U(X)S_B(z)+V(X)D_B(z).                               (B2)

The identity is coefficientwise, not a replacement of the endpoint by a
unit. In particular N+E_(ell B)(2)=q^B x_(ell B)/p^B.

## Transfer with all coefficients and the full affine content

Let integer polynomials A,P of degree at most d satisfy
A D_B-P=O(z^K), K<=B. For integers H,t>=1 put
S_H(z)=1+...+z^(H-1), T_t(X)=1+...+X^(t-1), and define

A_L=T_t(1-z^H)A(z),
P_L=T_t U S_H A(z)+T_t(1-z^H)V P(z).                              (B3)

All coefficients are rational with odd denominators. Direct multiplication
gives the complete remainder

A_L E_(ell B)-P_L
=T_t[(1-z^H)V(A D_B-P)-U S_H A z^B].                              (B4)

Thus (A_L,P_L) is a literal native contact to precision ell K, of full
degree at most ell(d+H)+t+s. No surplus degree is free.

Define the original rational affine pair and its expanded coefficient bill
by

(alpha,gamma)=(c A(beta), c_0 A(beta)+delta c P(beta)/p),
W_C=(cN+c_0)||A||_beta+(delta c/p)||P||_beta,
where ||F||_r=sum |F_j|r^j.                                      (B5)

The entire evaluated literal pair is

(A_L(2),P_L(2))=lambda(alpha,gamma),
lambda=T_t(2)S_H(beta)/p>0.                                     (B6)

Consequently it has exactly the same primitive original affine pair as
(B5). To see this without forgetting a denominator, clear *all*
coefficients of either presentation by a common integer D, then divide
the evaluated pair by its entire gcd g. Enlarging D multiplies g by the
same factor, so D/g is fixed by the rational evaluated pair. The positive
rational scalar lambda cancels in precisely this way. This is not a refund
based on just one coefficient or the value at N. A zero image remains
zero; a nonzero affine pair whose value at N is zero still has that zero.
For nonzero value, the full primitive valuation K_* and odd endpoint v in
|aN+b|=2^(K_*)v are identical in the two presentations.

The literal coefficient bill W_L=N||A_L||_2+||P_L||_2 obeys

W_L <= lambda R_(H,t) W_C,
R_(H,t)=[(1+beta^H)/(1-beta^H)] [(2^t+1)/(2^t-1)].                 (B7)

Indeed T_t and U S_H have nonnegative coefficients, while
T_t V=delta X^s(X^t-1)/(p 2^s). Therefore
||T_t V||_2=delta(2^t+1)/p, T_t(2)=2^t-1, and
S_H(beta)=(1-beta^H)/(1-beta). Applying the triangle inequality to (B3)
gives, after division by lambda, a coefficient of ||A||_beta at most
cN(1+beta^H)/(1-beta^H)+c_0 and a coefficient of ||P||_beta exactly
(delta c/p)R_(H,t). These are bounded by (B7).

After both full gcd refunds, (B7) holds for the actual primitive bills,
and also for those bills divided by their common 2^(K_*). In particular
the odd endpoint is retained, not replaced by one. The factor tends to
one as H,t grow, at the displayed degree cost. This closes a restricted
algebraic and coefficient-price transfer; it supplies no cheap macro
contact in the first place and no universal occurrence of these languages.

## The positive root survives polynomial division

Every head in (B3) vanishes at r=p^(1/ell)>2. If a real polynomial F of
degree at most D has F(r)=0 and F(2)!=0, its normalized signed mass obeys

||F||_2/|F(2)|-1 >= 2/[(r/2)^D-1].                               (B8)

For a proof, normalize sum a_j=1 with a_j=2^j F_j/F(2). If R is the
total negative mass, the positive mass is 1+R. The equality
sum a_j(r/2)^j=0 implies 1+R<=(r/2)^D R. This proves (B8), with no
assumption about sign ordering or the number of nonzero coefficients.

Multiplying the pair by any rational polynomial does not remove this
root. Nor does division by its complete polynomial gcd. Here is the
additional argument needed for the latter statement. In the three rows,
gcd(ell,a)=1, so X^ell-3^a is irreducible over Q. Indeed for d=[Q(r):Q],
the integral field norm of r has its ell-th power equal to 3^(ad);
unique factorization gives ell|ad and therefore ell|d. Since d<=ell,
d=ell. The polynomials U,V have degree less than ell and are linearly
independent over Q, because U(0)!=0 and V(0)=0. Thus U(r),V(r) are
linearly independent over Q as well.

Put Q=1-z, m=ord_(z=1) A and n=ord_(z=1) P, allowing n=infinity
when P=0. After removing the common T_t S_H multiplier, (B3) is
(Q A, U A+Q V P). Its Q-orders are

ord_Q(Q A)=m+1,
ord_Q(U A+Q V P)=min(m,n+1).                                    (B9)

If m=n+1, cancellation would require a nontrivial rational linear
relation between U(r) and V(r), which was just excluded. Thus complete
polynomial division leaves at least one Q in the head. This also covers
an arbitrary common polynomial multiplier. Dividing polynomial content
need not improve a coefficient bill; the actual bill must still be
recomputed. The claim here is persistence of the positive root.

This is exactly at the forbidden native rate, not just a poor constant.
On a fixed infinite positive ordinary source of the specified language,
the block recurrence gives x_(ell j)>=(p/q)^j N. All block starts are
odd. For D>=ell the quantity X_D from the
[first-odd argument](first_odd.md) therefore satisfies

X_D>=N(p/q)^floor((D+1)/ell).

Combining this with (B8), and using D for the full degree if necessary,
gives X_D(||F||_2/|F(2)|-1)>2Nq/p. Hence no contact produced by this
construction, even after common polynomial division, can provide the
required o(1/X_D) head excess. This rules out this supplier class only;
it says nothing against general cross-word native heads.

## Removing the root by a finite background

The direct repair is to write A=(1-z)B+A(1) and use

A_0=A(z),
P_0=U B(z)+V P(z)+A(1)U S_K(z).                                (B10)

For a B-block prefix with B=K this retains contact to precision ell K.
Its exact source value is

N A_0(2)+P_0(2)
=(delta/c)[y A(beta)+(c/p)P(beta)]
 -(c_0/c)A(1) beta^K.                                          (B11)

The last term is the complete terminal bank introduced by deleting the
root. It changes the original affine pair and cannot be discarded.
For the actual continuing block series, the contact error is

V(A D-P)+A(1)U z^K/(1-z).

Since s>=1 and U(0)=1/3, when A(1)!=0 the coefficient at X^(ell K)
is A(1)/(3p^K), so the precision is exactly ell K. No additional block
or digit choice removes that first unpaid coefficient.

If K>=d+2 and A(1)!=0, the highest term in (B10) comes uniquely from
A(1)U S_K. Thus deg P_0=ell(K-1)+deg U, which is M-2 for the first
two languages and M-4 for the third, where M=ell K. The high-window
length M-deg P_0-1 is respectively 1,1,3. Each binary block contains
a run of that many even inputs within the tested start range: both
three-bit blocks contain a zero, both seven-bit blocks end in zero,
and both eleven-bit blocks end in three zeros. The actual nonzero-window
guard fails. If A(1)=0, the repair instead keeps the original positive
root. The direct truncation repair therefore supplies neither alternative
needed by the native first-odd route.

## A two-contact repair that does remove the pole

The individual-root obstruction does not close linear combinations with
different polynomial multipliers followed by joint division. There is an
explicit useful repair. Let two integer macro contacts satisfy

A_0 P_1-A_1 P_0=kappa z^K, K=2d, kappa odd and nonzero,
deg A_i,deg P_i<=d.                                             (B12)

This is the ordinary odd-normal two-contact domain; it is a hypothesis
here, not acquisition at every word or synchronized native cut. Set Q=1-z
and use the unsmoothed literal pairs
B_i=Q A_i(z), C_i=U A_i(z)+Q V P_i(z). Define

R_0={U A_1(1)+Q[U(K A_1(1)-A_1'(1))+V P_1(1)]}/kappa,
R_1=-{U A_0(1)+Q[U(K A_0(1)-A_0'(1))+V P_0(1)]}/kappa.           (B13)

These are polynomials in X of degree below 2ell. Because
z^(-K)=(1-Q)^(-K)=1+KQ modulo Q^2, the two R_i are exactly
C_1/(kappa z^K), -C_0/(kappa z^K), respectively, modulo Q^2.
It follows from (B12) that both numerators in

F=(R_0 B_0+R_1 B_1)/Q^2,
G=(R_0 C_0+R_1 C_1)/Q^2                                      (B14)

are divisible by Q^2. Moreover R_0 A_0+R_1 A_1=Q V modulo Q^2,
so F=V modulo Q. In particular F(r)=V(r)!=0: this repair genuinely
escapes the earlier root class. Since Q(0)=1, polynomial division
preserves native contact to precision M=ell K. All denominators remain
odd, including kappa, and the degree is at most ell(d+1)+s before a
possible source selection below.

The unselected pair need not be assumed nonzero at N. The evaluated
determinant of the two base pairs is Q(2)^2 V(2)kappa beta^K!=0,
so the two original values N B_i(2)+C_i(2) cannot both vanish. If
N F(2)+G(2)=0, add one base pair with nonzero original value. Its
head is divisible by Q, so F=V modulo Q remains true. This gives a
nonzero original form, full native contact and degree at most
ell(d+1)+s+1. The selection uses the actual original N; it is neither
a polynomial nonidentity argument nor a change of source.

The full coefficient price is explicit. Put
W_i=N||B_i||_2+||C_i||_2. Before that optional addition,

N||F||_2+||G||_2
 <= [||R_0||_2 W_0+||R_1||_2 W_1]/(1-beta)^2.                   (B15)

Indeed the formal inverse Q^(-2) has nonnegative coefficients and
weighted norm (1-beta)^(-2); truncation to a polynomial quotient
cannot exceed this convolution bound. A selected base row adds its
entire W_i. Clear every coefficient of the final pair, divide by its
full evaluated affine gcd, and retain its actual odd endpoint. Formula
(B15) must receive exactly that same clearing and refund. It gives no
automatic small primitive price.

This improves the construction, but its metric is the remaining gap.
For either numerator in (B13), with the associated A,P,

||R||_2 <= { (c_0/p)|A(1)|
 +(1+beta)[(c_0/p)(K|A(1)|+|A'(1)|)+(3delta/p)|P(1)|] }/|kappa|. (B16)

The values at 1, the derivative, both complete macro rows and kappa
are all exposed. Even their comparison with a beta-weighted coefficient
norm costs beta^(-d), since |A(1)|<=beta^(-d)||A||_beta and
|A'(1)|<=d beta^(-d)||A||_beta. Generic binary-minor bounds permit
logarithmic heights of order d log d, which do not prove the required
native little-o excess or the separate primitive upper. No assertion
that the actual-source quotient has that generic worst size is made.
Cancellation in the full combined numerator, or a source-specific
choice of the two contacts, could do better than (B15).

The first test covers all odd-normal two-contact cases in the stated
word domains: 42,2730,42 at ratios9/8,243/128,2187/2048. Respectively
35,2728,40 have the actual nonzero-window guard. Every produced form
has a nonzero original value in this finite domain; no selection addition
is needed there. The fixed original
N=36*389961010600340513669297705657816-5 is separately used at macro
lengths2,6,14,18. The last contact has M=126, full degree71, the actual
guard, primitive valuation127 and odd endpoint36165756221815513473499.
Its full real bill/value ratio is strictly between2 and3, so it is
neither the desired small excess nor a primitive contradiction. All
four lengths refer to that same integer, whose finite orbit is a
control, not an infinite forbidden orbit.

The repaired live link is now precise: choose or combine these root-free
contacts at cofinal guarded orders with the required complete metric.
Here root-free means that the prescribed factor Q has been removed;
another positive real root can remain. The
[complete mixed-numerator analysis](joint_lift.md) proves constant-basis
invariance, tests that further root obstruction, and represents every
native contact by two polynomial multipliers and a fixed divisor.
It retains the full original price and leaves the cofinal quotient
metric open.
This represents only an orbit that stays in the chosen block alphabet;
acquiring such a representation on arbitrary literal orbits remains separate.
The construction itself succeeds. Its cofinal source-dependent price
does not follow from polynomial saturation, a nonzero determinant,
finite nonvanishing or the finite census. It remains an actual-source
arithmetic estimate, without an independently confirmed strict weakening.

## Tests, controls and the remaining application gaps

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/native_source_modules/evidence/main.py --part block_lift
```

The checker reconstructs every binary word of lengths 1..12 for 243/128
(8190 words), and lengths 1..6 for each other language (126 each).
For each it constructs one positive ordinary original, verifies every
literal intermediate parity and the whole endpoint, constructs an exact
integer macro contact, and checks (B2)--(B11), including all coefficient
denominators, both affine coordinates, full content, actual primitive
valuation and odd endpoint. Selected words additionally test H,t=(2,3)
and (3,6); all odd-normal two-contact rows test (B12)--(B16), followed by
the four fixed-original tests just stated. The word census uses different
finite originals, not a stabilized infinite
source. No floating approximation or optimization decides a check.

The three positive zero fixtures are retained: y=173654016 with word001
and its next residual128; the full zeta0=14038596381612258492094717403681372
form; and its native x0=zeta0-1, v0=389961010600340513669297705657816
form with all thirteen gamma coefficients. Differencing their constant
carry moments produces a complete macro contact whose lifted primitive
value is still zero. Smoothing does not manufacture nonvanishing.

The exact 3x-1 cycles through 5 and 17 have negative corrections, so the
positive block growth used for X_D fails. The 5x+1 cycles through 13
and 17 have complete multiplier 125/128<1, so r>2 fails. The checker
retains all four complete cycle endpoints and their zero source forms.
The algebraic block identity itself works for other signs and multipliers;
it makes no cycle-exclusion claim.

The seven consumer rows have the following exact dispositions.

| Consumer | Consequence and remaining supplier |
| --- | --- |
| GE_bin R_* | The 243/128 chart and unchanged primitive pair transfer; true inverse-root credit and a uniform R_* lower bound are not obtained. |
| Three ratios | All three literal substitutions and complete coefficient prices are supplied; actual-source useful height and nonvanishing remain open. |
| Mixed-block phase | The construction requires one fixed length and odd weight; changing multipliers and the cumulative phase are not represented. |
| Thue reset | No growing-term reset is compressed or endpoint discarded; its varying multiplier and complete nonunit endpoint still need a new supplier. |
| Fixed-u0 stabilization | Finite positive realizers do not stabilize an original; mixed 3/2 and 1/2 prefixes remain outside these two-letter alphabets. |
| Native re-entry | A macro pair transfers literally with its full bill; two odd-normal contacts give a useful root-free native pair, but no donor occurrence, continuation or cofinal metric follows. |
| Common endpoint tail | The transfer gives no population or original-uniform moment estimate. |

The direct single-contact lift, its smoothing and polynomial-division
repairs, and finite-background deletion have exact stopping points for
the native head-rate supplier. Two-contact mixing repairs the positive
root and useful nonvanishing, with the full metric (B15)--(B16) still
unpaid. It is a concrete live construction inside general cross-word
cancellation; the three arithmetic families remain live as well.
The universal divergence-conditioned
native rate is still L529-equivalent by contradiction and vacuity; it is
not an independently confirmed weaker keystone. No full-target gap or proof
standing is closed by the finite census.
