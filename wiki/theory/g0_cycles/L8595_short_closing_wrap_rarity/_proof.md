---
name: theory/g0_cycles/L8595_short_closing_wrap_rarity/_proof
desc: "Full polynomial content and one binary deflation pay short closing wraps."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8595_short_closing_wrap_rarity/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

## Statement

At the author standing of L8581 and L8587, there is an absolute epsilon>0
such that B-S is paid, with a summable all-height bound, for original
members whose presentation and anchor labels lie in

    [f,K-1] union [0,l],  L=(K-1-f)+l,
    L+1 <= epsilon*J,

and whose active support meets both sides. Here J is the maximum active
height. The interval is a short wrap around the single closing step.
Supports contained in one nonclosing interval were already treated in
[[theory/g0_cycles/L8593_growing_nonclosing_support/_index|the growing nonclosing bound]]. Irrelevant inactive labels may be dropped only when they affect
neither the coefficients nor the anchor legality.

The proof below uses absolute O(L+1) constants and chooses epsilon after
those constants. It does not give a numerical epsilon or an effective
onset. No complete bounded-family coverage statement follows.

## The full polynomial representation has small local coefficients

Set Q=2^k and X=x_f. From the conditioned upper and lower local words,
every state on the upper side has the form P_i X+C_i, and every state on
the lower side has the form (P_i X+C_i+Q E_i)/Q. All these coefficients
are dyadic, with numerators and denominators of bit length O(L+1).

If H is the largest presentation height, the upper dyadic weights are
constants with bit length O(L+1), while the lower weights have the form
Q times a dyadic constant with that same bound. This follows from
|h_(K-1)-h_0-k|<=2 and the nonclosing height-change bound. For a genuine
three-height triangle, its primitive divisor

    G=2^gcd(m,d)-1

has bit length O(L+1): two of the three heights belong to the same side,
so one of m,d is bounded by that side's height width. The bounded
perturbation's additional divisor is at most three. A two-height triangle
is an actual primitive pair and is represented directly by its constant
coefficients; do not keep its artificial large raw divisor.

Consequently, after multiplying by a positive integer A0, one has the
EXACT identity for the actual original member

    Q*A0*T = R(Q)*X+C(Q),       R,C in Z[Q].                 (P1)

All coefficients of R,C, and A0 itself, have bit length O(L+1). In
particular log2 N(A0)=O(L+1). For a genuine triangle put d=2; otherwise
put d=1. Both polynomial degrees are at most d. All constants in these
statements are absolute, since there are at most four labels and p,q
range over a fixed finite set.

On the actual height recipe, L8587 and the explicit genuine leading
coefficient give the stronger ordinary bound

    |T| >= Q^(d-1)*2^(J-O(L+1)).                            (P2)

Indeed the genuine leading coefficient is at least Q*2^(-O(L+1)); the
pair-based case is precisely the ordinary lower bound of L8587.
Condition on the local WORDS and types, not on the realized heights.
Propose the height/order recipe and include its realization in the event.

## Primitive polynomial gcd: retain its value, not its roots

Exclude a zero member. Also exclude R(Q)=0 at the actual Q: then the
original integer-coefficient form is a dyadic formal constant. Since it
also lies in D^-1 Z with D odd, it is an integer, hence not strict.

Let H0 be a primitive integer polynomial gcd of R and C, and write

    R=H0*U,  C=H0*V,  gcd_Q[Q](U,V)=1,  h=deg H0<=d.

The quotients are integer polynomials by the elementary Gauss lemma.
For degree at most two, their coefficient bit lengths and H0's are still
O(L+1). This can be seen without an external height theorem: a linear
primitive factor aQ+b has a dividing the leading coefficient and b
dividing the constant coefficient; long division bounds the remaining
linear factor. Constant and degree-two factors are immediate. Factors
Q are handled separately when the constant term vanishes.

Put Y=U(Q)X+V(Q). Equation (P1) gives

    N(T)=N(H0(Q))*N(Y)/N(A0),

because N(Q)=1. H0(Q) is a nonzero integer, so its norm is at least one.
Thus strictness implies N(Y)<N(A0), even if H0(Q) has very large ternary
valuation. No root-motion or root-count argument is needed here. Also

    |Y| >= Q^(d-h)*2^(J-O(L+1)).                            (P3)

This is an implication into an auxiliary event, not a replacement of
the original family or a new primitive division of its coefficients.

The coprime pair U,V has a nonzero integer Bezout certificate of bit
length O(L+1), given by its Sylvester determinant when at least one
degree is positive. If both are constants, use their integer gcd; if
one is zero, the other is a constant. In particular, for every integer Q,

    min(v3(U(Q)),v3(V(Q))) <= C1*(L+1)                     (P4)

with the usual convention for a zero value. For the nonconstant cases,
evaluate the integer polynomial Bezout identity. The determinant has
size at most four, so its bit-length bound is immediate. This pays the
JOINT content, not each carrier individually.

## Binary reset, with exactly one possible Q deflation

Let s=K-f and F=sum_(i=f)^(K-2)e_i. The exact upper pullback is

    X=a+Q*b*x0,  a=a_num/3^s,  b=2^F/3^s,

where a is the zero pullback, |a|<64, and a_num and 3^s have bit length
O(L+1). Set beta=U(0)*a+V(0).

If beta!=0, its binary valuation is O(L+1). Moreover Y-beta is Q times
a rational number of odd denominator. Since k>0.02J for large J,
choosing epsilon sufficiently small makes v2(Y)=v2(beta). This gives a
deterministic small binary valuation. Strictness and (P3) then force a
ternary valuation of order J. If v3(U(Q)) exceeds the right side of
(P4), v3(V(Q)) is small and that event is impossible. Otherwise the
small carrier U(Q) reduces it to one high ternary residue of X. The
last cJ physical steps before f supply the fresh ternary decoder.

If beta=0, coprimality implies U(0)!=0. Define integer polynomials

    U2=2^F*U,
    V2=(a_num*U+3^s*V)/Q.

The numerator of V2 has zero constant term, so this is polynomial
division by Q, and

    Z=U2(Q)*x0+V2(Q)=3^s*Y/Q.                              (P5)

This removes only a prime-unit scalar and preserves N(Y)=N(Z). The
polynomials U2,V2 are coprime over Q: a common nonconstant factor would
divide U,V, and Q does not divide U. Their coefficients again have bit
length O(L+1). Therefore

    v2(U2(Q))=F+v2(U(0))=O(L+1),
    min(v3(U2(Q)),v3(V2(Q)))=O(L+1).                      (P6)

The first identity uses k larger than the local coefficient bit lengths;
the second is the same exact resultant argument as (P4).

If V2=0, the whole ORIGINAL form is homogeneous in x0 in the MIXED local
expansion: expand the lower states forward from x0 and the upper states
backward from x0 through the closing step. Both expansions have
coefficients in Z[1/6]. Since the original combined coefficients are
integers, the surviving scalar belongs to Z[1/6]. It is nonzero and has
norm at least one, so N(T)>=N(x0)=x0>=1. This is the aligned alternative,
excluded deterministically, with no division by a large local denominator.
One must not identify this mixed local scalar with the slope of the
full standard nonclosing expansion: the two expansions differ by the
cycle closure relation.

Otherwise h<=d-1: h=d would leave U,V constant, and beta=0 would force
V2=0. Equation (P3), or directly (P1), consequently gives

    |Z| >= 2^(J-O(L+1)).                                  (P7)

Strictness implies N(Z)<N(A0). If U2 has large ternary carrier, (P6)
makes the realized ternary valuation small, so strictness forces a high
binary residue. Otherwise both carriers are O(L+1), and strictness forces
one high binary or ternary residue. Add those two tail bounds; do not
multiply them. The state x0 has a fresh binary prefix and ternary suffix
after discarding the conditioned lower and upper words, respectively.
The closing step costs one ternary step, not k steps.

## Entropy and summation

Choose epsilon after the absolute constants in (P1)--(P7), small enough
that every content, threshold and discarded-word loss is a small fixed
fraction of J. Fixed physical windows of length cJ then retain c'J
complete blocks outside the conditioned local words. Their conditional
permutation payment, averaged over the remaining independent type bits,
is at most C*(5/8)^(c'J). This holds uniformly in the conditioned words,
the proposed height recipe, and the actual closing exponent. Conditioning
on the sum of types or on realized normalizers is unnecessary.

There are polynomially many recipes at height J. For this wrap subclass
one can also see the required position bound directly: an active upper
label gives J>=k-L-O(1), and k>=0.08K for large K, so K=O(J). The usual
height occupation bound remains available. Sum polynomial(J)*exp(-c'J)
from b0 to infinity. This proves the stated short-wrap subclass at author
standing, conditional on the held source and ordinary-size inputs.

The finite tests and remaining scope are recorded below. This is not a
complete B-S proof: several separated active clusters may have no single
short ordinary or closing-wrap interval containing their support.

## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size and the integer constant alternatives]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.
