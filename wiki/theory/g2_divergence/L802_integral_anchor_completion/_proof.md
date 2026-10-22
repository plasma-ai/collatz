---
name: theory/g2_divergence/L802_integral_anchor_completion/_proof
desc: |
  Proof of L802 by an integral preimage and rational rounding along
  the anchor kernel. The image hypothesis supplies integrality first.
tags: []
sources: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L802_integral_anchor_completion/_proof

***

Fix j outside I union J_0. The image hypothesis gives an integer kernel
vector z_j supported on I union J_0 union {j}, with j-coordinate kappa.
Indeed choose an integer combination of the anchor and pivot columns
equal to -kappa A_j and adjoin that coordinate.

There is also the rational kernel vector s_j with j-coordinate kappa,
zero anchor coordinates, and pivot part -kappa B^(-1)A_j. It satisfies

```text
||s_j||_infinity <= kappa rho.
```

The difference z_j-s_j is supported on I union J_0 and is in its
rational kernel. Thus it equals sum_i alpha_i q_i with rational alpha_i.
Choose integers u_i with |alpha_i-u_i|<=1/2 and set

```text
q'_j = z_j - sum_i u_i q_i
     = s_j + sum_i (alpha_i-u_i)q_i.
```

The first expression proves that q'_j is an integer kernel vector.
The second proves its height is at most kappa rho+(1/2)sum_i H_i.
Its only nonzero free coordinate outside J_0 is kappa at j. The q_i
span the m-dimensional anchor kernel. Projecting any relation between
the combined family onto the outside-anchor coordinates first kills
all coefficients of the q'_j, and then independence kills those of
the q_i. There are m+(n-r-m)=n-r vectors, so they span the whole
rational kernel.

This rounding subtracts integer combinations of the q_i. It does not
require them to generate the integral anchor kernel: the initial
integral representative z_j comes from image generation, and arbitrary
rational coordinates in a full rational span can be rounded.

For the content formulation, a full-rank integer column image has
index equal to the gcd of its maximal minors. To see this, choose an
integer basis C of the image and write its generating matrix as CN.
The columns of N generate Z^r, so N has an integer right inverse.
Cauchy--Binet makes the gcd of the maximal minors of N equal to one,
and the index and gcd for CN both equal |det C|. Apply this to L_0
and L=A Z^n. Since L_0 is a subgroup of L, equality of their indices
in Z^r is equivalent to L_0=L. More generally L/L_0 has order g_0/g.
If gamma divides g, then g_0/gamma=(g/gamma)|L/L_0| is an integer
and kills the quotient, so it is a permissible kappa. This supplies
a certificate even when the quotient is not cyclic and no free column
has unit character. Any smaller positive kappa killing L/L_0 also
suffices. Computing the entire finite group is not required if the
stated column memberships are certified directly.

Cramer's rule bounds every entry of B^(-1)A_j by D/|det B|.
This ratio is at least one because B itself is a maximal minor.
It therefore bounds rho including its leading 1. For the fixed-rate
consequence, m<=r+1 and the height is at most

```text
(1+m/2)2^(4r) <= ((r+3)/2)2^(4r) <= 2^((9/2)r), r>=4.
```

The last inequality starts with 7/2<4 at r=4 and is preserved on
incrementing r, because (r+4)/(r+3)<sqrt(2). This is a sufficient
interface, not a theorem asserting small anchors for arbitrary sign
windows.
