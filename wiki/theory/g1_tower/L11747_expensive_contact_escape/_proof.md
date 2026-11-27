---
name: theory/g1_tower/L11747_expensive_contact_escape/_proof
desc: A sparse full-contact countermodel has R-1 cheap vectors and balanced minimum grades but every evaluated escape costs order kT.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11747_expensive_contact_escape/_proof

***

## Complete contact and the primitive escape

With the notation of the statement,

    Q_U G-R_U=-D X^(2n),
    Q_V G-R_V=-D X^(2n-1),
    det(U,V)=D X^T.

At w=A/B, H V(w)=J U(w). Gauss's lemma for the primitive polynomial D
makes W integral. Its second component is H X^(n-1)-J. Since gcd(H,J)=1,
W has complete coefficient content one and ||W||_1>=H>=B^n. Indeed any
prime divisor of J divides A or B, and neither divides H. Also

    det(U,W)=H X^T.

The first component of W has degree at most n-1; its second has degree n-1.
Thus U leads in the Q position at grade n and W leads in R at grade n.
They have distinct shifted leading positions. The full rational contact
module has basis (1,G),(0,X^T); its determinant is X^T up to a rational
unit. The coefficient determinant of U,W relative to this basis is the
nonzero constant H, so they form a basis of the FULL module. Their minimum
grades are both n, not just grades of a selected submodule.

## Many independent cheap vectors

The stated shifted pairs have grade at most h. Since U,V are polynomially
independent, their separate shifts are Q-linearly independent. All have the
same norm bound A+B+2 and specialize to a nonzero horizontal direction,
because their R components are multiples of D. Every cross is divisible by
D X^T, and the cross of U,V itself equals D X^T (e>=1). The common
residual is exactly D. The full grade-h dimension is 2h+2-2n=2e+2.
Thus precisely one dimension can be missing from this cheap space.

## A lower bound for every transverse pair

Take ANY integral contact (Q,R) of grade at most h with R(w)!=0 and put
S=(QG-R)/X^T. Since G(w)=0,

    R(w)=-w^T S(w).

Put d=deg R and s=deg S. Here S is nonzero, s<=h-n+2, and d<=h-1<T.
Both B^d R(w) and B^s S(w) are integers. Clearing denominators gives

    B^(T+s-d) [B^d R(w)]=-A^T [B^s S(w)].

Coprimality implies B^(T+s-d) divides the nonzero integer B^s S(w).
Because 0<w<1, its absolute value is at most B^s ||S||_1. Therefore

    ||S||_1>=B^(T-d)>=B^(T-h+1).

The coefficients of S are just the high coefficients of QG, since deg R<T.
Consequently ||S||_1<=||G||_1||Q||_1=2(A+B)||Q||_1. This proves the
universal lower bound, including after arbitrary complete content reduction.
It is stronger than observing that one chosen quotient algorithm is expensive.

## Prescribed-clock scale and covolume

Set n=(T+1)/2, e=2k+20 and A=2^(2k+25), B=a^(2k+18), a=3 or5.
For k>=3 the hypotheses hold. The cheap space has 4k+41=R_k-1 dimensions
and log norms O(k). Since T-h+1~T/2 and log B=Theta(k), every transverse
pair has logarithmic l1 norm Omega(kT). The full Euclidean norm has the
same obstruction up to O(log T)=O(k) bits.

The contact matrix is full row rank by the module calculation. Every row has
at most four nonzero coefficients of modulus at most B and hence norm at most
2B. Its integer-kernel covolume is at most (2B)^(T-h). Low convolution
has norm at most 2(A+B). Restoring the complete pair graph adds at most
(R_k/2)log2(1+4(A+B)^2) to log covolume. Dividing by R_k=Theta(k)
gives mean log covolume O(T). The exact W above also has log norm O(kT).

This model has a large alphabet involving A,B. It refutes a generic inference
from balanced module grades, mean covolume and many short vectors to a cheap
evaluated escape. It does not refute such an estimate for the bounded
one-flip trace-sign source. The finite evidence checks all 53 and 57 cheap
vectors at T=63,255, primitive W, the full contact and the fixed-clock cross.
