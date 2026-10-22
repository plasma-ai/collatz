---
name: theory/g2_divergence/L800_image_quotient_residue_cover/_proof
desc: |
  Proof of L800 by the index of the actual column image, rounding in
  a certified congruence fundamental domain, and an integral pivot lift.
tags: []
sources: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L800_image_quotient_residue_cover/_proof

***

The elementary content-index identity is

```text
[Z^r:L]=g,             [L:B Z^r]=|Delta|/g.             (1)
```

For completeness, choose any integral basis matrix C of the full-rank
lattice L and write A=CN. The columns of N generate Z^r. Expressing
each standard basis vector as an integer combination of those columns
gives an integer right inverse of N. Cauchy--Binet then expresses 1 as
an integer combination of its maximal minors, whose gcd is therefore 1.
Every maximal minor of A is det(C) times the corresponding minor of N.
Thus g=|det C|, proving (1). This proof does not require constructing C
in an application.

The surjection psi has a kernel of order |Delta|/(g d). Every element
of that finite kernel is killed by its order. Since gamma divides g,

```text
kappa = |Delta|/(gamma d)
      = (g/gamma) |ker psi|
```

is an integer and kills the kernel too. For any free vector x in
K={x in Z^J:sum_j psi(A_j)x_j=0 modulo d}, put z=sum_j x_j A_j.
It belongs to L and its class is in ker psi. Hence

```text
kappa z belongs to B Z^r.                              (2)
```

The stated pivot coefficients are therefore integral and multiplication
by A gives zero. This is the step that permits a common-content
improvement: the vector being lifted already belongs to L. Clearing
the character kernel in the larger group Z^r/B Z^r can cost more.

To produce an anchor representative of a residue t, first choose an
integer vector z supported at j_0 with psi(A_(j_0))z_(j_0)=t modulo d.
The unit hypothesis gives one, including the trivial group when d=1.
Write z=sum_i alpha_i b_i over Q. The m independent b_i form a
rational basis of the anchor coordinate space. Choose integers u_i
with |alpha_i-u_i|<=1/2 and put

```text
y=z-sum_i u_i b_i.
```

Then y is integral, has residue t, and
||y||_infinity<=R. Thus the entire cyclic group is covered, not merely
the observed free-column residues. Exact rational solving and rounding
make this a finite construction.

Embed the anchor basis in Z^J. For each other free column j adjoin
e_j-y_j, where y_j represents psi(A_j). All these vectors belong to K.
The anchor vectors span the anchor coordinate space over Q, while the
remaining vectors have distinct unit coordinates outside it. There
are exactly |J|=n-r independent vectors. They therefore span Q^J.
If the b_i generate K_0 over Z, the complete free family also generates
K over Z. That stronger conclusion is not needed: rounding in any full
rank sublattice of K_0 still preserves every residue and gives the same
bound.

Their infinity norms are bounded by U and their 1-norms by S. Each
coordinate of B^(-1)A_j is a maximal minor divided by Delta, so its
absolute value is at most D/|Delta|. The integral lift (2) therefore has

```text
free height  <= kappa U,
pivot height <= kappa S D/|Delta| = S D/(gamma d).       (3)
```

Projection of ker_Q A to the free coordinates is an isomorphism. The
factor kappa is nonzero, so the lifted family spans the whole rational
kernel. Neither an integral basis of that kernel nor individual modular
escape of the displayed vectors is assumed.

Finally let n=2r+1 and B_0=2^(r/2). Under the numerical hypotheses,
U<=B_0 and S<=1+mB_0<=(r+2)B_0. Equations (3) give height at most
(r+2)2^((7/2)r). For r>=2, r+2<=2^r, by induction starting at r=2.
This proves the fixed rate c=9/2. The argument supplies no claim that
these numerical hypotheses hold at arbitrary jump levels.
