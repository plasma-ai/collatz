---
name: theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel/_proof
title: "L11425: Proof"
desc: "The weighted original-source kernel has nonzero relations at every row height and at unbounded equal width; its exact primitive height remains unpaid."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11425: Proof

***

Use the definitions in [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424]].

## Varying multiplier transport

Fix h,K>=1 and a nonzero integer vector c=(c_0,...,c_K). Set

    c_j(i)=c_j 3^(O_i+O_j-O_(i+j)),
    S_i=sum_(j=0)^K c_j(i) X_(i+j).

Every c_j(i) lies in Z[1/3]. Direct substitution of every literal block gives

    16 S_(i+1)=p_i S_i+R_i,
    R_i=sum_(j=0)^K c_j 3^(O_(i+1)+O_j-O_(i+j+1)) b_(i+j).

The row R_i=0 is equivalent to the integer row

    sum_(j=0)^K A_(i,j)c_j=0,
    A_(i,j)=b_(i+j) 3^(O_(i+K+1)+O_j-O_(i+j+1)).

All exponents in A are nonnegative. Each row may be divided by its full
integer gcd without changing the equation. The last row uses b_(h+K-1)
and O_(h+K), so X_(h+K) is the paid terminal state.

If every row i<h vanishes, iteration gives

    16^h S_h=3^O_h S_0,        S_0=sum_j c_j X_j in Z.

Since S_h belongs to Z[1/3], it is 2-adically integral; 3 is a unit at 2.
Therefore 16^h divides S_0 as an ordinary integer. No assertion that S_h
is an ordinary integer is needed, and no denominator has been discarded.

For positive m, T(x)+1 <= (3/2)(x+1). Hence, for M=||c||_infinity,

    |S_0| < (K+1) M (m+1) (81/16)^K.

Thus the following is a valid finite contradiction certificate:

    A c=0, S_0!=0,
    (K+1) M (m+1) (81/16)^K < 16^h.                 (VC)

The source is the same m throughout, and no endpoint or admission cost is
removed. The varying coefficients repair the failed common-scalar transfer;
their price is still an obligation.

## Finite existence at every row height

On a hypothetical survivor, fix any h>=1. There exists some finite K and
some integer c killing all h original rows with S_0(c)!=0.

Proof: for a finite width let d_j=3^O_j c_j. Over Q the vanishing rows are

    sum_j d_j g_(i+j)=0,        i<h,

and the source value is sum_j d_j Y_j. Suppose at every finite width every
such relation had source value zero. Then, at each K, there are h rational
numbers alpha_i solving

    Y_j=sum_(i<h) alpha_i g_(i+j),             0<=j<=K.

These are nested nonempty affine subspaces of Q^h. Their dimensions can
decrease only finitely many times, and a nonempty affine subspace contained
in another one of the same dimension equals it. Thus they stabilize and
one alpha solves the equations for every j>=0. Substituting g_n=16Y_(n+1)-Y_n
gives a constant-coefficient recurrence for Y, whose polynomial is

    1-(16t-1) sum_(i<h) alpha_i t^i.

This polynomial is not zero: at t=1/16 its value is one. Y would be
rational, contrary to [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|the survivor nonrationality theorem]]. At the resulting finite width a rational
relation with nonzero source value exists; converting d_j to c_j and
clearing its finite denominators gives an integer relation. This construction
does not bound K or the coefficients.



## 1. Nonrationality supplies unbounded normal indices

Let Y_n=X_n/3^O_n be the literal original-source sequence defined here,
and H_r=(Y_(i+j))_(0<=i,j<r). On a hypothetical positive coefficient
survivor, Y(z) is nonrational by [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|the normalized survivor nonrationality theorem]].

Here is the general rational-sequence version of the elementary argument
in L11395; it does not require a binary alphabet. Since Y_0=m!=0,
det H_1!=0. If det H_r!=0, solve

    Y_(i+r)=sum_(j<r) a_j Y_(i+j),       0<=i<r,

and put d_i=Y_(i+r)-sum a_j Y_(i+j). If every d_i vanished, Y would
satisfy a constant-coefficient recurrence and its generating function would
be rational. Thus there is a first s>=r with d_s!=0.

In H_(s+1), replace each column j, in descending order j=s,...,r,
by that column minus sum_(t<r) a_t column(j-r+t). The top right block is
zero. The lower right block has size k=s+1-r; its entries before the
reverse diagonal vanish, and its reverse diagonal is d_s. Consequently

    det H_(s+1)=(-1)^(k(k-1)/2) det H_r d_s^k !=0.

Every normal index has a larger one. There are therefore unbounded h with
det H_(h+1)!=0. No bounded-gap or positive-density assertion follows.
Integrality of the orbit is used in the normalized survivor nonrationality theorem;
the present linear algebra alone is valid for arbitrary rational sequences.

## 2. At these indices K=h already supplies a nonzero source direction

For such h, let the h by (h+1) raw integer matrix be

    Araw_(i,j)=b_(i+j) 3^(O_(i+h+1)+O_j-O_(i+j+1)).

Let C be the square matrix whose first row is (X_0,...,X_h), followed
by these h rows. Row i+1, before its clearing and the column scalings,
is (g_i,...,g_(i+h)), where g_n=16Y_(n+1)-Y_n. This lower bidiagonal
row transformation has determinant 16^h. Column j is scaled by 3^O_j;
carry row i by 3^O_(i+h+1). Hence the exact identity is

    det C = 16^h 3^(sum_(k=0)^(2h) O_k) det H_(h+1).       (NW1)

It is nonzero. Thus Araw has rank h, and its integer kernel is generated
by one primitive vector c up to sign. Its source value S_0=sum c_j X_j
is nonzero, since otherwise Cc=0. The full varying transport still gives
16^h|S_0, with the original endpoint X_(2h), at shortcut time 8h.

This proves unbounded finite nonzero-source certificates at exactly K=h.
The dimension count itself already permits K=h (h+1 unknowns and h rows);
normality is what ensures their source value is nonzero. There is no strict lower-width requirement K>h.

## 3. The remaining diagonal supplier is a primitive cofactor height

Divide each raw row by its full positive gcd r_i to obtain A. Set

    v_j=(-1)^j det(A with column j removed),
    D=gcd(|v_0|,...,|v_h|),  c=v/D,
    M_h=max |v_j|/D.

At a normal index D>0, and c is the unique primitive kernel generator
up to sign. Consequently M_h is the minimum infinity norm of ANY
nonzero integer vector in this one-dimensional kernel, not merely a
selected-basis height. Its source value is nonzero. This exact minimality
statement is restricted to K=h; it is not a lower bound for wider kernels.

The complete consumer becomes

    16^h <= |S_0| < (h+1) M_h (m+1) (81/16)^h.             (NW2)

Thus a sufficient remaining assertion, on every unchanged hypothetical
survivor, is

    liminf over its normal h of (log M_h)/h < log(256/81),  (NW-rate)

where log(256/81)=1.1507282898... . This would contradict NW2 and exclude this survivor. The conditional
implication for L529 is stated in the research owner. It is OPEN.
It is a sufficient diagonal specialization of VC-rate, not proved
equivalent to the best rectangular supplier. Rectangular K>h can be much
cheaper and remains available if the diagonal estimate is too strong.

For an entirely integral version of NW1, define

    B_(i,j)=X_(i+j) 3^(O_(i+h)-O_(i+j)),  0<=i,j<=h.

Then

    S_0 D product_i r_i
      =16^h 3^(sum_(k=0)^(h-1)O_k) det B,                 (NW3)

with a consistent cofactor sign. This retains all odd-primary clearing
and the complete source. A source quotient or determinant numerator is
not a free coefficient bound.

## 4. Height attack: clearing, Hadamard, and its exact unpaid factor

For row i put

    Delta_i=max_(j:b_(i+j)!=0)(O_j-O_(i+j+1))
              -min_(j:b_(i+j)!=0)(O_j-O_(i+j+1)).

Every nonzero carry is a 3-unit and at most 65. Removing the row's full
gcd therefore leaves |A_(i,j)|<=65*3^Delta_i. Hadamard gives

    M_h <= h^(h/2) 65^h 3^(sum_i Delta_i) / D.             (NW4)

This is a proved upper bound, but no proved rate bound. Even the optimistic
substitution Delta_i=0 and D>=1 leaves (1/2)log h+log 65 in log M_h/h.
That calculation says the ESTIMATE fails to pay NW-rate; it is not a lower
bound for the actual height and does not refute NW-rate.

The best immediate repair is to retain D rather than discard it. NW3 and
the complete original matrices make D an actual arithmetic quantity.
The [[research/spine_potential/paid_excursion/weighted_kernels/finite_controls|finite controls]] show both substantial cancellation and substantial remaining height. Neither the primary clearing in the rows nor a small
overlap spread supplies a proved lower estimate for D sufficient for NW4.
Counting determinants or computing them at more finite horizons does not
supply that missing fixed-source asymptotic estimate.

A very specific stronger finite guess, Delta_i=0 implies
M_h<(256/81)^h, is FALSE. The retained constant-count control has
h=2, primitive c=(19,0,-23), and M_h=23>(256/81)^2. This only refutes the
guess with constant one at every finite horizon. It does not refute a
bound with a source-dependent prefactor, an asymptotic subsequence bound,
or a bound using that control's smaller actual multiplier 27/16.
