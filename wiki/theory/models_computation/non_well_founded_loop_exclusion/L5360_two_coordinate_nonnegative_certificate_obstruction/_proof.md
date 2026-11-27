---
name: theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/_proof
desc: "Support reduction, rank-one classification, and the triangular mantissa argument for the two-coordinate certificate obstruction."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/_proof

All vectors called positive have every coordinate strictly positive.
Rows act on columns; word digits are applied in written order.

## From coefficients to canonical comparisons

Let Y_1=a, Y_(2n)=F Y_n and Y_(2n+1)=T Y_n. The binary row-sum
hypothesis makes all Y_n positive. The boundary comparisons make Aa,
Ba and Ca positive, so A,B,C also have positive row sums. Every mixed
state starting at a is positive.

The six carries and three boundary comparisons implement normalization
of a finite mixed binary-ternary numeral to its canonical binary
numeral without increasing its state. This follows by moving each
ternary digit left using the displayed carry and then applying its
boundary comparison at the leading unit. Nonnegative matrices preserve
each componentwise comparison in every remaining suffix. In particular,

    Y_(3n+d) <= M_d Y_n  (n>=1, d=0,1,2),
    Y_(3^k) <= A^k a.

Put h(n)=rY_n. For even n, h(n)>=h(n/2), strictly if e=rF-r is
nonzero, because a nonzero nonnegative row evaluates positively on
every positive state. For odd n>=3, o=rT-rC>=0 followed by normalization
gives h(n)>=h((3n+1)/2), strictly if o is nonzero. At least one of e,o
is nonzero, so an entire parity of comparisons is strict.
These are comparisons on finite positive-integer numerals; no rational
or 2-adic fixed word is substituted.

For dimension one, f>=1 and t>0. Odd and the third boundary comparison
give t>=c>=tf, forcing f=1 and c=t. Both dynamic rows vanish,
contradicting their strictness condition. Henceforth the dimension is two.

## Common positive right eigenvector obstruction

In any dimension of the stated coefficient class, suppose there is v>0
and scalars lambda,mu with Fv=Tv=lambda*v and Av=Bv=Cv=mu*v.
Evaluating the dynamic rows on v gives lambda>=1 and lambda>=mu.
At least one is strict: the first if e is nonzero, the second if o is.

Choose positive constants c_- and c_+ with c_-*v<=a<=c_+*v.
The numeral L0^k has arithmetic
value 3^k, so normalization gives A^k a>=Y_(3^k). Its canonical binary
word has length m=floor(k*log_2 3). Therefore

    c_+*mu^k*v >= A^k a >= Y_(3^k) >= c_-*lambda^m*v.

Taking kth roots gives mu>=lambda^(log_2 3). With lambda>=1 and
lambda>=mu this forces lambda=mu=1, contradicting the strict comparison.

## Positive eigenvectors and the singular exact-carry cases

If Mx=alpha*x and My=beta*y for a nonnegative matrix M and positive
vectors x,y, comparison at the minimum and maximum of x_i/y_i gives
alpha=beta. In two dimensions, independent positive eigenvectors
therefore force M to be a scalar matrix. In the next four cases all
six carries are exact. The support reduction below explains why these
cases, together with simultaneous triangularity, exhaust the theorem.

## F singular, A invertible

Write F=u p with u>0 a column and p>=0 a nonzero row; let lambda=p u>0.
Since BF=TA and A is invertible, T has rank one. Write T=v q with v>0.
Commutation AF=FA makes u a positive eigenvector of A. From AT=TB,
v is another positive eigenvector of A.

If u,v are dependent, F and T share a positive right vector u. The
relations BF=TA and CF=FB then make u an eigenvector of B,C as well as
A. Every eigenvalue is positive, by row positivity. The scalar carry
identities force F,T to have one common eigenvalue lambda and A,B,C
another common eigenvalue mu. The common-right-vector obstruction
above applies.

If u,v are independent, A=mu I with mu>0. Rescale v so q=p, using
BF=mu T. The identities give

    B u=mu v,  p B=mu p,  C u=mu u.

CT=TC makes v a positive eigenvector of C, so C=mu I. Also B v=mu u.
Applying p to B u shows p v=p u=lambda. Even comparison on u gives
lambda>=1; odd comparison on v gives lambda>=mu, with at least one
strict. The boundary C a>=TFa, multiplied by p, gives mu>=lambda^2.
These force lambda=mu=1, contradicting the strict comparison.

## F singular, A singular

Again F=u p, u>0,p>=0,lambda=p u>0. The commuting rank-one matrices
have A=(mu/lambda)F for some mu>0: AF=FA puts the positive vector Au
in span(u), so A has the same image, and commutation fixes its row.
Put w=Tu>0 and delta=pw>0. The carry identities give, in order,

    Bu=(mu/lambda)w,       Fw=Tw=delta u,
    Cu=(mu delta/lambda^2)u,
    Bw=(mu delta/lambda)u,
    Cw=(mu delta/lambda^2)w.

If w is a multiple of u, Fw=Tw forces w=lambda u and the common
positive right-vector case applies.

Otherwise u,w are a basis. Hence C=(mu delta/lambda^2)I,
B=(mu/lambda)T and T^2=delta I. In particular B,T are invertible.
But AT=TB then equates a rank-one matrix with an invertible matrix.
This is impossible. Thus the noncommon branch is excluded by the
exact carries alone, before the certificate comparisons.

## F invertible, T singular

The exact carry system is invariant under F<->T and A<->C (B fixed).
Apply the two previous classifications with these names exchanged.
The common-right-vector case is excluded as before. The first
noncommon case would make both F,T singular, so cannot occur. The
second noncommon case has already contradicted the exact carries.

## F,T invertible, A singular

Write A=mu u p, where u>0,p>=0 and pu=1. Commutation gives
Fu=lambda u and pF=lambda p with lambda>0. Put w=Tu>0. The first
three carries determine

    B=(mu/lambda)w p, C=(mu/lambda^2)Fw p.

AT=TB gives pT=tau p and T^2u=lambda*tau*u for some tau>0.
BT=FC then gives F^2w=lambda*tau*w. The positive eigenvectors u,w
of F^2 have the same eigenvalue, so tau=lambda. In particular

    pT=lambda p, T^2u=lambda^2u, F^2w=lambda^2w.

We claim w=lambda u. If F has no eigenvalue -lambda, factorization
(F-lambda I)(F+lambda I)w=0 gives Fw=lambda w. Independence of u,w
would force F=lambda I. Then C=B, and CT=TC yields
mu w p=mu lambda u p, so w=lambda u, a contradiction to independence.
Thus the claim holds in this case.

If F has eigenvalue -lambda, nonnegativity gives trace(F)=0 and
F=((0,b),(c,0)) with b,c>0. Its left lambda-eigenvector p is strictly
positive. If T has no eigenvalue -lambda, factorization of
(T^2-lambda^2I)u=0 gives Tu=lambda u directly. If T has eigenvalue
-lambda, it too is off-diagonal with positive off-diagonal entries.
Its common left eigenvector p and eigenvalue lambda determine those
two entries uniquely, so T=F and again w=lambda u.

Consequently F,T share the positive right vector u with eigenvalue
lambda, and A,B,C share u with eigenvalue mu. The common-right-vector
obstruction applies. This exhausts all exact-carry singular cases.

## Weak carries and the invertible exact case

Put S=F+T and V=A+B+C. The six entrywise defects sum to VS-SV>=0.
If S is irreducible, positive left/right Perron vectors give a positive
weighted sum of these defects equal to zero. Every defect is zero.

Otherwise permute coordinates to put S=((s1,s),(0,s2)), s>=0. F,T
are upper triangular. If s>0, the (1,1) entry of VS-SV is -s V21,
so V21=0 and all three ternary matrices are upper triangular. If s=0
and s1!=s2, the two off-diagonal entries of the commutator force one
off-diagonal of V to vanish. After possibly reversing coordinates,
all five matrices are upper triangular. If s=0 and s1=s2, S is scalar,
so all carry defects vanish.

Thus either all matrices are simultaneously triangular, as treated
below, or all carries are exact and S is irreducible or scalar. In the latter
case the singular cases above are excluded. The invertible case has
the following dimension-two proof.

If F,T,A are invertible, BF=TA and CF=FB imply that B,C are invertible
too. Put U=TF^-1 and W=FUF^-1. The exact carries give

    B=UA, C=WA, AU=UWA,
    FWF^-1=U^2W, WUW=U^3W.

Cancellation gives W=U^2, so FUF^-1=U^2 and AUA^-1=U^3.
Squaring and cubing therefore permute the two eigenvalues of U,
counted with multiplicity. Squaring either fixes both (which makes
both equal 1), or exchanges them, in which case both are cube roots
of 1. Cubing invariance excludes the nontrivial cube roots. Thus
U=I+N with N^2=0.

If N=0, F=T. Then h(3)=h(2)=rFa and h(5)=h(4)=rF^2a.
The even comparison at 4 gives h(5)>=h(3), while the odd comparison
at 3 gives h(3)>=h(5). At least one is strict, a contradiction.

If N!=0, choose a basis with N=((0,1),(0,0)). From FN=2NF,
F=((2q,b),(0,q)) for nonzero q. Trace(F)=3q is nonnegative in the
original nonnegative coordinates, so q>0. Then

    S=F+T=(2I+N)F=[[4q,2b+q],[0,2q]].

It is not scalar. Hence the remaining support case makes S
irreducible, whose positive Perron vector v belongs to ker(N).
Now Fv=Tv=2q*v. Since AN=3NA, A preserves the one-dimensional
ker(N), with Av=mu*v, mu>0. B=UA and C=U^2A have the same action
on v. The common-positive-right-vector obstruction applies.

## Simultaneously upper-triangular matrices

Write F=((alpha,f),(0,lambda)), T=((tau,t),(0,eta)). The bottom scalar
carry equalities and B imply lambda=eta>0 and all three ternary bottom
diagonals equal mu>=max(lambda,lambda^2). Indeed the six scalar defects
are nonnegative and sum to zero; the bottom B0 forces its A diagonal
positive, and binary bottom entries are positive.

If r's first entry is zero, h(n) is a positive multiple of lambda^k,
k the below-leading binary length. The even comparison gives lambda>=1
and the odd step 3->5 gives lambda<=1. At least one is strict, a
contradiction. Otherwise rescale r=(1,z), z>=0.
Even comparison gives alpha>=1. Write the ternary off-diagonal entries
a0,b0,c0. Row positivity of A and C follows from the boundary comparisons.

If tau=0, scalar diagonal carries give B_11=C_11=0, and row positivity
gives t>0. Odd comparison and the t2 carry give

    t>=c0+z(mu-lambda)>=c0,
    lambda*c0>=mu*t.

Hence mu=lambda<=1 and c0=t. The f2 and t1 carries then give

    lambda*t>=alpha*b0+lambda*f,
    lambda*b0>=alpha*t+lambda*f.

Thus (lambda^2-alpha^2)t>=lambda(alpha+lambda)f. With alpha>=1>=lambda
and t>0, this forces alpha=lambda=1 and f=0. The even output row is
zero. Also mu=lambda and c0=t make the odd output row zero, a
contradiction.

Suppose tau>0 but A_11=0. Scalar diagonal carries force B_11=C_11=0.
Since A,C have positive row sums, a0,c0>0. Carry f0 gives
(lambda-alpha)a0>=mu*f, hence lambda>=alpha>=1. Odd comparison gives
t>=c0>0. Carry t2 gives (lambda-tau)c0>=mu*t>=lambda*c0,
contradicting tau*c0>0.

The remaining case has A_11>0 and tau>0. The diagonal carries imply
tau=alpha and A_11=B_11=C_11>0. Therefore the binary matrices have
common positive diagonal (alpha,lambda), alpha>=1. If lambda>=1,
both F and T are entrywise >=I, so their output is prefix-monotone and
the prefix obstruction L5358 applies.

It remains that 0<lambda<1. Write the positive initial state (x,y),
and d_0=f,d_1=t. For a numeral of length k with below-leading bits b_j,

    S_k=sum_{j=1}^k alpha^(k-j)*lambda^(j-1)*d_(b_j),
    h(n)=alpha^k*x + y*S_k + z*y*lambda^k.

Put q=lambda/alpha<1. For x_real in (1,2) with binary fractional bits
b_j define

    H(x_real)=x+(y/alpha)*sum_{j>=1} q^(j-1)*d_(b_j).

The series has a uniform tail bound and is continuous at every
non-dyadic x_real; jumps at dyadics are allowed. It is bounded and
H>=x>0. Along canonical integers with mantissa tending to a non-dyadic
x_real, alpha^-k*h(n) tends to H(x_real).

For alpha>1 put p=log_2(alpha)>0 and
K(theta)=2^(-p*theta)H(2^theta). It is bounded, measurable and positive.
Approximating every admissible mantissa by odd integers gives, except
at the countable binary cuts and the odd-rotation cut,

    K(theta)>=(3/2)^p*K(theta+log_2(3/2) mod 1).

The +1 in (3n+1)/2 disappears in this leading limit. Integrating over
Lebesgue measure on the circle contradicts positivity of the integral,
because (3/2)^p>1.

For alpha=1 the same comparison is K>=K composed with the irrational
rotation: log_2(3/2) cannot be rational, since that would equate a
positive power of 3 to a power of 2. Equal integrals imply equality
almost everywhere. Taking
Fourier coefficients shows K is constant almost everywhere: every
nonzero Fourier coefficient is multiplied by a nontrivial phase.
Here K=H. Its conditional means on the two first-bit halves differ by
y(t-f), since the binary tails have the same uniform distribution.
Thus f=t, so F=T. As above, the even comparison at 4 and the odd
comparison at 3 give opposite inequalities between h(3) and h(5),
at least one strict. This completes all simultaneous-triangular cases.

This proof uses only standard finite-dimensional order and elementary
Fourier invariance of an irrational circle rotation. Its binary-limit
argument explicitly allows countably many dyadic jumps; continuity at
every real mantissa is not asserted.

## Conclusion and scope

The support reduction yields either the triangular case or exact
carries with irreducible or scalar S. All singular exact cases and the
remaining invertible case have been excluded. This proves the stated
coefficient obstruction.

The result is a barrier to a sufficient certificate class. Its direction
is infeasibility, so it supplies no sign-blind proof of cycle exclusion
for 3x-1 or 5x+1. The exact control loops and their distinct dynamic rules
are retained with the research construction. The triangular proof uses
the actual 3x+1 odd multiplier and L5358's integer trajectory; changing
the rule requires checking those inputs again.
