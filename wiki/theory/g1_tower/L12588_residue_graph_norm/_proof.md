---
name: theory/g1_tower/L12588_residue_graph_norm/_proof
title: "A paid residue graph for complete integer fibers \u2014 proof"
desc: |
  The full correction cost is comparable to the original weighted norm, with polynomial loss at bounded reduced kernel rank.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# A paid residue graph for complete integer fibers — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

Fix a native lattice Lambda of rank r at order m.
Choose a head cutoff
Delta, without assuming any generic rank formula. The joint map Psi records
all low Delta coefficients of P1 and P2 and either

* the complete point image `3^(m-1)(P0,-P1,P2)(rho)`, or
* the original fixed-C scalar `I=3^(m-1)A(rho,-C)`.

The second option is essential when the sufficient positive cone is empty.
All nonzero scalar multiples are allowed. The first option selects the
nonzero nonnegative cone. No prescribed primitive source or head is imposed.
The low P0 coefficients are fixed by native contact and these two heads.

Integral HNF with a unimodular transformation splits the ENTIRE lattice into
lifts L_l of an image basis and a basis Z_1,...,Z_s of ker Psi. Thus every
A is uniquely `L(c)+sum b_i Z_i`, for integral c,b. All three polynomials of
Z_i have their low Delta coefficients zero. Saturation is retained.

Use the weighted Euclidean inner product on the original coefficients;
write n=3m, padding the two missing cap coefficients by zero; for a general lattice use its weighted ambient dimension n. Define

    r(c)=L(c)+sum alpha_i(c) Z_i,  r(c) perpendicular to span Z,
    W_i=||Z_i||_w,
    B(A)=||r(c)||_w+sum_i W_i |b_i-alpha_i(c)|.                  (GC)

Here alpha is rational and linear. This is the actual paid integer
correction, including all convolution tails and every coefficient of L and
Z. The integer b need not be a nearest rounding of alpha. The triangle
inequality gives `||A||_w<=B(A)`.

The linear embedding

    A -> (weighted r(c), (W_i(b_i-alpha_i(c)))_i)

has l1 norm exactly B(A). Clearing its ONE common denominator gives an
integer lattice on which reduction changes heads, images and corrections
together. It does not discard a tail or substitute a point-image norm.
A finite basis/pair search in this graph gives upper witnesses only.

**Polynomial comparison theorem.** Put

    V_Z=det_w(Z),  Theta=(product_i W_i)/V_Z,

with Theta=1 if s=0. For every A, selected or not,

    ||A||_w <= B(A) <= (sqrt(n)+s Theta)||A||_w.                (NC)

To prove it, write k=A-r in span Z. Cofactors, or the exterior-product
formula for the dual basis, give

    |b_i-alpha_i| <= ||k||_2 product_(j!=i)||Z_j||_2 / V_Z.

Multiplication by W_i bounds each term by Theta||k||_2. Orthogonal
projection gives both ||k||_2 and ||r||_2 at most ||A||_2, while
||r||_w<=sqrt(n)||r||_2 and ||A||_2<=||A||_w. Summation proves (NC).
It also proves the same comparison for each selected or cone minimum;
absence is infinity on both sides.

For a reduced kernel basis it suffices to check the exact inequalities
`mu_ij^2<=1/2` and `d_(i+1)>=d_i/2` for its squared Gram--Schmidt lengths.
Then `||Z_i||_2^2<=2^(i-1)d_i`, hence

    Theta <= n^(s/2) 2^(s(s-1)/4).                             (OD)

The retained finite kernel bases satisfy these inequalities. For fixed s, the
factor in (NC) is polynomial in m. Exposing more heads can ensure bounded
s, even s=0, but the head quotient then has dimension r-s. **This has not
reduced the hard selection problem to bounded dimension.**

The exact volume identity is

    det(graph Lambda)=Theta det_w(Lambda).                    (GV)

Indeed, orthogonally projecting the lift block makes the native volume
`det(proj L)V_Z`. In the graph the kernel directions have lengths W_i,
and the shear by alpha changes no volume, giving `det(proj L)product W_i`.
For fixed s, (OD) adds only O_s(log m/r) to the log geometric mean.
This volume identity does not control a selected successive minimum.

The second-moment certificate of L12582 can overpay even in rank one: with
L=(1,1), Z=(H,0), H>=2, its cost is `1+sqrt(H-1)` while the actual minimum
is 2. In (GC), r=(0,1), alpha=-1/H, b=0 gives **B=2 for every H>=2**.
Thus this particular unbounded overpayment obstruction has been repaired.
The new theorem compares cost functionals, not the output of LLL with their
minimum.
The proof uses only an integral splitting and a weighted Euclidean metric, so it applies to the general lattice in the statement. In the native application every coefficient, cap and contact tail is retained. The source-zero option permits all nonzero original source values.
