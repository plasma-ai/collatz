---
name: theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_proof
desc: "Cyclic clock weights, literal barycentric rows, full denominator cancellation, inverse recovery and the equal-half obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_proof

***

Write S_i=sum_j 2^H_(i,j)x_(i+jt), so y_i=S_i/W_i. All powers
with negative exponents are exact positive dyadic rationals. The
source row 2^e_i x_(i+1)=3x_i+d and the clock definitions give

    H_(i+1,j)=H_(i,j)+e_(i+jt)-e_i,
    S_(i+1)=(3S_i+d W_i)/2^e_i,
    W_(i+1)=2^(-e_i) sum_j 2^H_(i,j) 2^e_(i+jt).

Consequently

    y_(i+1)=(3y_i+d) W_i/(2^e_i W_(i+1)).

If W_i=O 2^s_i with one odd O, the denominator multiplier is
2^f_i for f_i=e_i+s_(i+1)-s_i. It is at least 2, since

    2^f_i = [sum_j 2^H_(i,j) 2^e_(i+jt)] / W_i

is a positive weighted average of numbers at least 2. Thus every
f_i is a positive integer. Conversely, if these particular y_i
satisfy literal single odd-step rows with positive integer exponents,
the displayed multiplier must be a power of two: 3y_i+d is nonzero
on a positive source at positive forcing. Therefore W_(i+1)/W_i is
dyadic and O_(i+1)=O_i. The necessity is for these barycentres and
these rows, not for other seed operations or regroupings.

Let h_i=H_(i,1). Advancing i by t cyclically permutes the r terms
and multiplies all their weights by 2^(-h_i). Hence

    S_(i+t)=2^(-h_i)S_i,  W_(i+t)=2^(-h_i)W_i,
    y_(i+t)=y_i,        s_(i+t)=s_i-h_i.

It follows that sum_(a=0)^(t-1) f_(i+a)=R. Moreover
h_(i+1)-h_i=e_(i+t)-e_i gives f_(i+t)=f_i. The positive word
f=(f_0,...,f_(t-1)) and its literal rational closed orbit have now
been constructed, without presuming a target carry.

Put D_h=2^R-3^t. Substitution of the t affine rows gives
y_0=d C(f)/D_h, and the corresponding formula at every rotation.
For an integer source, the barycentre expression has denominator
dividing O times a power of two. The fixed-point expression has odd
denominator dividing D_h. Their intersection therefore has denominator
dividing gcd(O,D_h), including each prime power. If this gcd is one,
all y_i are integers. Every row then makes y_i odd, and its next
state is odd too, so the exponent f_i is the exact 2-adic valuation.
Positivity follows from the barycentre formula. At unit forcing a
source of reduced odd conductor q instead gives denominators dividing
qO times powers of two, proving q(f)|gcd(D_h,qO). In particular,
gcd(O,D_h)=1 and q=1 pay the entire ordinary target admission.

The inverse is explicit after retaining the source word and phase.
For the prefix p_(i,j) of length jt starting at i define

    B=sum_(j=0)^(r-1) 3^(jt)/2^(jR),
    V_i=sum_(j=0)^(r-1) C(p_(i,j))/2^(jR),

with C(empty)=0. Substitution of each source prefix into S_i gives
S_i=B x_i+d V_i. Since B>0,

    x_i=(W_i y_i-d V_i)/B.

The recovered anchor and retained word reconstruct every original
literal source edge. No inverse on undecorated target words or on
arbitrary integers is asserted. This inverse does not supply source
coverage.

The target's actual primitive odd period divides t. If it were a
fixed point, all its literal exponents would be one integer e and
R/t=e. No integer lies strictly between log_2(3) and 2. In that
range the positive integral target is therefore nonconstant, and
its period is strictly below the original primitive K=rt. No repeated
presentation has been counted as a smaller source or target.

Finally take r=2. At a cut of half clock R, H_(i,1)=0 and W_i=2,
whose odd part is 1. At any other cut the odd part of W_i is
1+2^abs(H_(i,1)), which is greater than 1. Constancy would therefore
force every t-window to have clock R, giving e_(i+t)=e_i at every
position. This contradicts source primitivity. The two-block criterion
cannot cover the primitive equal-half branch.

**Controls and scope.** The argument uses a full literal rational
source, then an integer source and the complete odd denominator
intersection to obtain integrality. A symbolic word alone does not
make the barycentre integral. For word (1,1,1,1,1,5) at forcing 59,
r=2, the constant odd mass is 5 and D_h=5; the folded anchor is
1121/5. Omitting the coprimality or actual denominator check is false.
The standard 3x-1, negative unit and 5x+1 cycle controls have coprime
original counts and provide no proper r. The construction does not
exclude them. Its direct three-block positive example and the
failures of mass constancy on the long rational controls are retained
in the [[research/g0_cycles/nonaffine_words/native_traces/folds|trace account]].
