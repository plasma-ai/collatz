---
name: theory/g1_tower/L3993_cofinal_negacyclic_replacement/_proof
desc: "Exact signed inverse, paid four-dimensional border and cofinal unit selection by root multiplicity."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# theory/g1_tower/L3993_cofinal_negacyclic_replacement/_proof

***

Use the complete TM source, exact m_k and normalization of
[[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|L3991's coefficientwise replacement theorem]].
All valuations in this proof are at three unless marked otherwise.
Write t_j=(-1)^(popcount(j)), W_j=(5+t_j)/2 and

    u=3^6/2^10, v=3^16/2^20, w=uv,
    D=-17*3^13/(7*2^23), t=3^14/2^24,
    theta=-17*3^10/(7*2^18),
    m_k=1+D u^k+t v^k W_(k-1)(1+theta u^k).

The scalar t and signed sequence t_j are distinguished by the subscript.
The full source obeys h_k(X)=m_k+3^(32k+21)/2^(40k+37)h_(k-1)(X),
with h_0(X)=5(35+27X)/448. In particular the condition
mu(d,b)<10b-3 pays every omitted coefficient, not merely a value.

## Exact signed negacyclic blocks


Let B=2^m, d=2B, b=2B+1, and define the B by B matrix

    F_B[i,j]=t_((i+j) mod B) (-1)^floor((i+j)/B).

### Unit determinant and inverse polynomial

**Proved for every dyadic B.** Put

    P_B(Z)=product_(j<m)(1-Z^(2^j)),
    Q_B(Z)=2^-m product_(j<m)(1+Z^(2^j))^(j+1)
                         modulo (Z^B+1), deg Q_B<B.

Then P_B Q_B=1 modulo Z^B+1. This follows by multiplying the finite geometric
inverse of each `1-Z^(2^j)`: its numerator is
`product_(k=j)^(m-1)(1+Z^(2^k))` and its denominator is two.

Negacyclic multiplication by P_B, followed by a signed permutation, has
matrix F_B. For each j its determinant factor has absolute value `2^(2^j)`;
equivalently decompose the signed cyclic shift into its 2^j cycles and use
`Z^B=-1`. Thus

    |det F_B|=2^(B-1),
    F_B^-1[i,j]=coefficient of Z^((-i-j) mod B) in Q_B,
                  with the corresponding negacyclic sign.           (NF)

In particular F_B^-1 is integral at three. The signed permutation and (NF)
can also be checked by multiplying the two polynomials modulo Z^B+1.

Reduction modulo Z^B+1 does not increase coefficient l1 norm, giving

    ||Q_B||_1 <= 2^(m(m-1)/2).                   (NH)

This is a bound for the residual inverse coefficients, not for an original
source polynomial.

This proves the rank formula in the aligned singular family: H_W has rank
B+1 and kernel `{(z,z): sum z_i=0}`. Indeed its signed part is
`-[1,-1]^t[1,-1] tensor F_B`, and its constant part is `(5/2)J`.
For d=3B,b=4B+1 the signed part is the restriction of the same construction
with period 2B; it has rank 2B, and H_W has rank 2B+1 and kernel
`{(z,0,z): sum z_i=0}`. These are statements about these two aligned families,
not about every shifted TM Hankel matrix.

### Invert both signed modes before bordering

Let E_z be the 2B by B matrix whose first block is diag(z^i) and whose
second block is `-z^B diag(z^i)`, for 0<=i<B. The complete four-mode matrix is

    M=N+G C G^t,
    N=-(t v^b/2) E_v F_B E_v^t
      -(t theta w^b/2) E_w F_B E_w^t,
    G[i,:]=(1,u^i,v^i,w^i),
    C=diag(1,D u^b,5t v^b/2,5t theta w^b/2).    (NB)

This is an exact equality. The 2B by 2B concatenation `[E_v E_w]` is
invertible, since `u^B!=1`. Inverting its two by two block factor therefore
inverts N exactly.

Put S=diag(3^(22i)), N_w=3^(-22b-24) S^-1 N S^-1 and tau=u^B. For
i=alpha B+r, j=beta B+s, alpha,beta in {0,1}, the result is

    (N_w^-1)[i,j]
      = 2^(30(i+j)) (F_B^-1)[r,s] [a tau^2 u^(r+s)+c tau^(alpha+beta)] /(1-tau)^2,
    a=-2^(25+20b) 3^(6b+10),
    c=7*2^(43+30b)/17.                          (NI)

**Proved:** every entry in (NI) is integral at three. This retains both
nomes and their actual weights; it is not the false assertion that the full
matrix M has an integral weighted inverse.

### Four by four border with a paid inverse bound

For z=1,u,v,w write z=3^e/2^f, where (e,f) is respectively
(0,0),(6,10),(16,20),(22,30). Define the integral 2B by 4 matrix

    U[i,z]=3^((22-e)(d-1-i)) / 2^(fi),

and let C' have diagonal entries
`C_z 3^(-22b-24-2(22-e)(d-1))`. Its inverse is integral at three. Then

    A=3^(-22b-24) S^-1 M S^-1=N_w+U C' U^t,
    K=C'^-1+U^t N_w^-1 U.                       (KB)

K is a four by four integral matrix. Whenever it is nonsingular,

    A^-1=N_w^-1-N_w^-1 U K^-1 U^t N_w^-1,
    mu(d,b) <= max(0,-min_ij v3(K^-1[i,j])).    (KI)

These follow by direct multiplication of the displayed inverse; no theorem
about generic determinant heights is substituted for the actual inverse.

The exact first tests in `evidence/util/negacyclic_inverse.py` give:

| B | largest Smith valuation of K | actual mu(2B,2B+1) |
|---|---:|---:|
| 4 | 91 | 0 |
| 8 | 140 | 0 |
| 16 | 235 | 0 |
| 32 | 427 | 0 |
| 64 | 816 | 4 |

Small cases also agree with the original weighted Smith construction. The
bound (KI) proves mu<10b-3 directly for the listed B>=8. In particular the first
retained loss-four counterexample is reproduced rather than excluded by an
integrality premise.


## Conditional border comparison and exact witnesses


### Confluent limiting border

For B>=4 let e_i denote coordinate vectors of length B, and define R_B to
be the four by four symmetric matrix with first three vectors
`e_(B-1),e_(B-2),e_(B-3)` and last vector 1, paired using F_B^-1, except that
its bottom-right entry is `1^t F_B^-1 1-1/5`. Let

    e_B=-min v3(R_B^-1)

when it exists.

**Proved conditional theorem.** For dyadic B>=8, if e_B<6, then

    mu(2B,2B+1) <= 12B+44+e_B < 20B+7=10b-3.  (BC)

Here is the comparison, including every division. Up to diagonal units, the
four columns entering K are reversed geometric vectors

    r(x)=(x^(B-1),...,x,1), x=w,v,u,1.

In (NI) their two-block contractions contain the factors
`f(x)=x^B+tau`. The first three f-values have valuation 6B; the last is a
unit. Divide them out of K on both sides, and divide by the unit
`c/(1-tau)^2`. The dominant resulting matrix is
`r(x)^t F_B^-1 r(y)`. Its last diagonal correction is exactly
`-(1-tau)^2/[5(1+tau)^2]`.

Apply the Newton divided-difference transformation to the first three rows
at x=w,v,u, and to their columns. Its entries have valuation at least -22:
`v3(w-v)=16`, `v3(w-u)=v3(v-u)=6`. Each resulting geometric vector is its
corresponding endpoint coordinate vector modulo 3^6, since all three points
are divisible by 3^6. More explicitly its coefficient at displacement n
after the i-th divided difference is the complete homogeneous polynomial
`h_(n-i)(x_1,...,x_(i+1))`.

The omitted signed-mode term before this transformation has valuation at
least `12B+16`, and the first three diagonal terms have valuation at least
`24B+4`. After the two possible losses of 22, these still have valuation
at least six for B>=4. The difference of the fourth diagonal term from
-1/5 has valuation 6B; that coordinate is unchanged by the divided
differences and incurs no such loss. Thus the actual normalized border J_B satisfies

    J_B = R_B + 3^6 E_B, E_B integral.          (BR)

If e_B<6, inverse perturbation by a matrix congruent to the identity modulo
three preserves the minimum inverse-entry valuation. Therefore J_B has
inverse loss e_B. Reversing the divided differences costs at most 44, and
reversing the f-divisions costs at most 12B. Formula (KI) gives (BC).
This proves the conditional inverse theorem; its cofinal antecedent is discharged below.

From (NH), clearing the three-unit denominator `5*2^m` bounds the ordinary
height of R_B's determinant by `O(m^2)` in logarithmic scale, when the
determinant is nonzero. Thus e_B=O(m^2) on its nonzero cases. This alone does
not make e_B<6 or justify replacing J_B by R_B in the cases where (BR) is
insufficient.

### Exact dyadic recurrence; counterexamples to universal e_B<6

The inverse polynomials have a simpler recursion than the unreduced product:

    Q_(2B)(Z)
      = [Q_B(Z^2)-Q_B(1)(1+Z^(2B))/2]/(1-Z).   (QR)

The numerator vanishes at one and the displayed polynomial has degree less
than 2B. Multiplication by P_(2B)=(1-Z)P_B(Z^2) proves (QR): the product is
one modulo Z^(2B)+1, and the displayed polynomial has the required degree. If
`Q_B=sum a_j Z^j`, `S_B=sum a_j`, then

    a'_(2k)=a'_(2k+1)=sum_(j<=k)a_j-S_B/2,
    S_(2B)=B S_B-2 Q_B'(1).                    (QC)

For the Taylor coefficients c_j at one, the exact recurrence is

    c'_k = (c_0/2) binom(2B,k+1) - sum_(j=ceil((k+1)/2))^(k+1)
                 c_j binom(j,k+1-j) 2^(2j-k-1).       (QJ)

A finite jet of initial order L+1 therefore computes through L doublings,
without building a matrix or polynomial of degree 2^L. This is an exact
recurrence, with explicitly diminishing jet order, not a finite closed list
of moments whose next derivative is silently ignored.

For B>=8, the entries of R_B are read from the first seven a_j, S_B and
Q_B'(1):

    R_B[i,j]=a_(2+i+j), 0<=i,j<3,
    R_B[i,3]=S_B-2 sum_(j=0)^(i+1)a_j,
    R_B[3,3]=4a_0-(B+2)S_B+2Q_B'(1)-1/5.      (RD)

**False:** e_B<6 for every dyadic B. Exact calculations modulo 3^12 give

| m, B=2^m | Smith valuations of R_B | e_B |
|---|---|---:|
| 46 | 0,0,5,11 | 11 |
| 50 | 0,0,3,6 | 6 |

Every invariant is below precision 12, so these are exact finite certificates,
even though the sum of invariants can exceed 12. The two matrices are
retained in `evidence/assets/border_witnesses.json`. This invalidates the universal shortcut, not
cofinal selection, (BC), the replacement criterion, or L527. At B=64 the exact rational border has
determinant -18887175/2, valuation five, and inverse loss four, matching the
retained difficulty. B=128 has loss one; no constant extrapolation is made.

### Tested repair: keep the geometric jet

**Proved finite-precision repair.** For B>=8, the error estimates in the border comparison permit
computing J_B modulo 3^12 directly. At this precision w and v vanish, while
u^2 vanishes, so its first three divided-difference vectors are

    e_(B-1), e_(B-2), e_(B-3)+u e_(B-4).

Pair these using F_B^-1 and retain the same last vector and -1/5 correction.
This gives the actual J_B modulo 3^12. If its Smith computation completes
with largest invariant e<12, then

    mu(2B,2B+1) <= 12B+44+e < 20B+7,

for every B>=8. No assumption e_B<6 is now used.

`evidence/util/product_border.py` first checks the direct product formula through m=20;
`evidence/util/jet_border.py` checks (QJ) against those results and evaluates the actual
geometric border for every 3<=m<=200. All 198 certificates complete and
satisfy the displayed sufficient inequality, including m=46 and 50. Their
largest observed loss is eleven. This is **finite coverage of an exact
conditional theorem**, not a universal bound or an infinite selection.


## Cofinal unit selection


Write Q_m=Q_(2^m), x_m=[Z^0]Q_m, and S_m=Q_m(1). All coefficients
are dyadic rationals, so reduction modulo three is defined. The exact
recurrence (QR) gives

    a'_(2j)=a'_(2j+1)=sum_(i<=j)a_i-S_m/2,
    S_m=2(x_m-x_(m+1)).                         (P1)

For m>=3, let x=x_m,y=x_(m-1),z=x_(m-2),r=x_(m+1),s=x_(m+2).
The low coefficients, and the sum/derivative expression in the border comparison,
give the exact limiting border

    A=x+y, delta=y+z, h=-2(x+r), k=2(r+s)-1/5,
    R_B = [[A,A,A+delta,h],
           [A,A+delta,A+delta,h-2A],
           [A+delta,A+delta,A+2delta,h-4A],
           [h,h-2A,h-4A,k]].                   (P2)

Indeed a_2=a_3=x+y, a_4=a_5=x+2y+z, and
a_6=x+3y+2z. Also
S_(m+1)=B S_m-2Q_m'(1), so the bottom-right entry is
4x-2S_m-S_(m+1)-1/5=k. Subtract the first row from rows two
and three, and the corresponding columns. The upper 3 by 3 block
has rows (A,0,delta), (0,delta,0), (delta,0,0). Expansion gives

    det R_B=-delta[delta^2 k-delta(4A^2-8Ah)+16A^3].       (P3)

This is a polynomial identity; delta need not be nonzero to use it.

### Reciprocity and parity

For P_m=product_(j<m)(1-Z^(2^j)),

    Z^(B-1)P_m(Z^-1)=(-1)^m P_m(Z).

Invert this identity in the quotient by Z^B+1, where Z is a unit,
and use P_m Q_m=1. It gives

    Q_m(Z)=(-1)^(m+1) Z Q_m(Z^-1) mod (Z^B+1).

Together with a_0=a_1 from (P1), this proves

    x_m=0 for even m>=2;
    S_m=2x_m for odd m>=1.                    (P4)

For the second identity, the coefficients a_j for 2<=j<B pair
with a_(B+1-j) with opposite signs when m is odd. This calculation
is valid over the rationals and after reduction modulo three.

At even m>=4, (P2)-(P4) simplify to

    det R_(2^m)=x_(m-1)^3
                 [14x_(m+1)-12x_(m-1)+1/5].    (P5)

Thus, over F_3, this determinant is nonzero exactly when

    x_(m-1)!=0 and x_(m+1)!=2.                 (P6)

### Odd-level constants cannot become stationary modulo three

**Proved.** The sequence c_j=x_(2j+1) modulo three is not eventually
constant. Suppose it were eventually c. By (P1),(P4), for all
sufficiently large even m the successive sums are S_m=s=-2c,
S_(m+1)=-s, S_(m+2)=s. Work in F_3[Z] and fix one such even m,
B=2^m. Two applications of (QR) give

    D(Z) Q_(4B)(Z)=Q_B(Z^4)-(s/2)Z^2(1+Z^(4B)),
    D(Z)=(1-Z)(1-Z^2).                        (P7)

The particular polynomial

    H_B(Z)=(s/4)(1+Z)(1+Z^B)

satisfies exactly the same inhomogeneous identity, since
(1+Z^4)-D(Z)(1+Z)=2Z^2. Hence E_B=Q_B-H_B satisfies

    E_B(Z^(4^r))=P_(2r)(Z) E_(4^r B)(Z),
    P_(2r)(Z)=product_(j<2r)(1-Z^(2^j))         (P8)

for every r>=1. E_B is nonzero: if s!=0 its coefficient of
Z^(B+1) is -s/4, whereas deg Q_B<B; if s=0 it equals Q_B,
which is invertible modulo Z^B+1. Every factor on the right of
(P8) has a simple zero at Z=1, since 2 is nonzero in F_3.
The substitution Z -> Z^(4^r) preserves the multiplicity of that
root. Therefore ord_(Z=1)E_B>=2r for every r, contradicting the
finite degree of the fixed nonzero polynomial E_B. This proves
the assertion, including the possible stationary value c=0.

### Cofinal unit borders and the complete source

**Proved.** Infinitely many even m>=4 have det R_(2^m) nonzero
modulo three. Otherwise (P6) would give, on the entire tail,

    c_(j-1)!=0 => c_j=2.

If a nonzero c occurs on that tail, all following c's are 2;
if none occurs, they are all 0. Both conclusions contradict
the nonstationarity argument. This is an infinite selection proof, not an
extrapolation of the finite census and not a fixed bound on losses
at other levels. In particular it preserves the loss-eleven case.

On this cofinal selection, J_B=R_B mod 3 by the exact comparison
already proved in the border comparison. Therefore J_B has integral inverse,
and restoring the paid normalizations gives

    mu(2B,2B+1)<=12B+44<20B+7=10b-3, B>=8.    (P9)

L3991 consequently gives, for every selected B, the complete
original-polynomial coefficient minimum

    k3(D_(2B,2B+1))=-53d(b+d-1)+v3(det M),

uniquely at its constant coefficient. Its ordinary-height bound
also applies to this nonzero M and is quadratic in d at b=d+1.
All earlier deposits and the original head 5(35+27X)/448 remain.
The uniform all-window inverse estimate and arbitrary-H1 acquisition
remain separate. [[theory/g1_tower/L3994_aligned_critical_full_content_loss/_index|L3994 gives the exact binary precision and proves that these selected pencils lose after full primitive division]].
No L527 conclusion or strict-weakening classification follows.



## Scope, integrality and controls

All polynomials retain the original X and prefix 1110. A hypothetical
positive integer M must realize the entire word; different finite
realizers do not satisfy that condition. Only a nonzero integer value
obeys the ceiling v2(P(M))<=log2||P||_1+deg(P)log2 M. The actual
seed-seven form 9(s-7)/4096 is still zero at seven. For multiplier a
and sign eta, y=(a-2)x+eta transports the odd multiplication and
even deposit; negation changes the positive-root guard and multiplier
five changes the bases and valuations. The signed cycle through five
and multiplier-five cycle through one have bounded depths and do not
meet this exact growing grammar. The negacyclic theorem does not
exclude those cycles.
