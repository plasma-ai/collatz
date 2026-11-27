---
name: theory/g1_tower/L11702_bounded_binary_basis_phase/_proof
desc: |
  Integer size reduction and planar nearest-plane rounding give an explicit
  source margin in terms of one remaining modular shape parameter.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11702_bounded_binary_basis_phase/_proof

***

Use all definitions of
[[theory/g1_tower/L11700_binary_triangular_profile/_proof|L11700]] and
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_proof|L11697]].
In particular c_i=i(i-1)/2+B_i, B_i=sum_(k<=i)floor(sqrt k),
Delta_i=c_(i+1)-c_i, and alpha=log2 3. No arbitrary-carry transfer is used.

## A bounded basis, including a useful ternary direction

The full upper triangular binary basis has diagonal d_j=2^beta_j and
d_j w_j<=R for every j>=1. Here R>1. Indeed

    beta_n=4r^2+37r-B_(r+1)>0,
    log2 R=(10-6alpha)r^2+(73-34alpha)r-B_(r+1).

The bound floor(sqrt k)<=(k+1)/2 gives
B_(r+1)<=(r+1)(r+4)/4. Together with alpha<8/5 this makes both
displayed quantities positive for r>=1.

Starting with the last row, size-reduce each earlier row by integer
multiples of the later rows. At column k subtract a nearest integer
multiple of the kth row. Earlier columns remain unchanged, so the final
upper triangular basis v_j satisfies

    (v_j)_j=d_j,  |(v_j)_k|<=d_k/2 for k>j.

Using floor(x+1/2) for the nearest integer fixes the half-open interval
-d_k/2<=(v_j)_k<d_k/2 and hence a definite size-reduced basis.

All operations are unimodular over Z; no rational directions are used.
Consequently

    W(v_j)<=d_j w_j+(1/2)sum_(k>j)d_k w_k
            <=[1+(n-j)/2]R <=(n+1)R/2.                (1)

Reduce an existing binary head-one vector in the same way. Its head is
unchanged and its remaining coordinates have the same half-diagonal
bounds, giving W(a)<=1+nR/2.

The integer functional ell maps Lambda_0 onto Z/(3^G), as proved in
L11697. Since v_1,...,v_n is a whole integer basis, at least one of its
ell-values is prime to three. This pays a useful direction at the scale
R. It does not pay one at the smaller homogeneous mean-height scale.

## The exact planar correction price

Choose distinct basis vectors v,w, with ell(v) prime to three, and put
U=W(v), V=W(w), M=3^G. The integer congruence lattice

    L={(x,y):x ell(v)+y ell(w)=0 modulo M}

has index M in Z^2. Its image under diag(U,V) has determinant D=MUV.
The inhomogeneous target 3^(G-1)-ell(a) is attainable because ell(v)
is a unit modulo M.

For completeness, use a planar reduced basis b_1,b_2 with b_1 shortest,
length lambda, and |<b_1,b_2>|<=lambda^2/2. Such a basis is obtained
by nearest-integer subtraction and swapping whenever the second vector
becomes shorter. A shortest vector is primitive and extends to a basis;
reducing the second member then proves the same assertions directly.
Its squared Gram--Schmidt lengths are lambda^2 and D^2/lambda^2.
Also ||b_2||>=lambda, hence

    D^2=lambda^2||b_2||^2-<b_1,b_2>^2
         >=3 lambda^4/4,
    lambda^2<=2D/sqrt(3).                             (2)

Nearest-plane rounding in any affine translate gives Euclidean distance
at most sqrt(lambda^2+D^2/lambda^2)/2. The weighted l1 cost is at most
sqrt(2) times this distance. With

    eta=max(0,log2(sqrt(D)/lambda)),

the correction therefore costs at most 2 sqrt(D) 2^eta. In particular
there are integers x,y meeting the exact target with

    W(a+xv+yw)<=1+nR/2+2 sqrt(MUV)2^eta
                  <=(2n+3)R sqrt(M)2^eta.             (3)

The coefficient head stays one. The complete ternary contact and primitive
division of L11697 give 3|A, 3 not dividing B, and certified precision E
at the original source. Both residuals, all denominators and the entire
common content are included. Thus the original margin is at least

    T-log2 R-alpha G/2-eta-log2(2n+3).                 (4)

No determinant-only covering assertion has been used: eta is the
remaining shape parameter.

## An explicit positive margin before the shape loss

Write H_j=j(m+n-j)+c_(m-j)+17m, H=max H_j and h=H-H_n.
For x=n-j,

    H_n-H_(n-x)=x(x+1)/2+B_r-B_(r+x).

Since B_(r+x)-B_r<=x sqrt(3r), completing the square gives
0<=h<=3r/2. The exact values are

    G=c_r+17r+16+h,
    T-log2 R=c_(r+1)+18(r+1)-alpha.

Using c_(r+1)=c_r+r+floor(sqrt(r+1)) yields

    T-log2 R-alpha G/2
      =(1-alpha/2)c_r+(19-17alpha/2)r
         +floor(sqrt(r+1))+18-9alpha-alpha h/2
      >=(2-alpha)r^2/4+(37/2-9alpha)r
         +floor(sqrt(r+1))+18-9alpha.                 (5)

Here c_r>=r(r-1)/2 and h<=3r/2. All displayed lower-order coefficients
are positive, using alpha<8/5. Therefore eta=o(r^2) cofinally gives
margin at least [(2-alpha)/4-o(1)]r^2.

For one fixed ordinary positive u_0 the primitive guard makes Au_0+B
nonzero, so every such form obeys

    E-log2 max(|A|,|B|)<=log2(u_0+1).

An unbounded cofinal margin contradicts that fixed-source inequality.
Finite prefix realizers, even very large ones, do not supply the limit.
The pair-selection assertion is open, and a separate acquisition theorem
would be required for arbitrary actual H1 complete rows. Replacing the
ternary logarithm in the conditional leading margin by log2 5 reverses
its sign; no quinary or negative-toll exclusion follows.
