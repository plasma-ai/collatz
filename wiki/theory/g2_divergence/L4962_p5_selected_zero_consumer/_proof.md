---
name: theory/g2_divergence/L4962_p5_selected_zero_consumer/_proof
title: "Proof: selected-zero matchings and signed blocks"
desc: |
  L4962: Partition inclusion-exclusion gives the exact weighted polynomial;
  word entropy and weighted iteration give the conditional coarse-cut bound.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# Proof: selected-zero matchings and signed blocks

***

Use the complete sets and ordinary-integer conventions of
[[theory/g2_divergence/L4962_p5_selected_zero_consumer/_index|the statement]].

## Selected edges and affine guards

Normalize alpha=a/4, pi=p/4 and tau=alpha-pi. They are integers.
Let Z_B(m) contain the original labelled edges with tau=0 mod m.
Then nu_B(m) counts ordered three-edge matchings of this graph.
Every three distinct intersection integers give a matching at every m,
so (S_B)_3<=nu_B(m). Refinement replaces the graph by a subgraph:
nu_B(qm)<=nu_B(m). Since |tau|<2^(B-2), the congruence at
m>=2^(B-2) is literal equality, giving nu_B(m)=(S_B)_3.

This selection does not alter either history equation. For one edge,

```text
2^L a_f=3^O a+E,           3^K p_0=2^J p-C,
G=2^J 3^O,
D=2^(J+L)a_f-2^J E-3^(O+K)p_0-3^O C=G(a-p).
```

Its additional guard is exactly 4mG dividing D. Both deposits, all
terminal depths and positive endpoints remain in the complete sets.

## Exact weighted rook polynomial

The selected graph is a disjoint union of complete bipartite rectangles
indexed by (b,u), with alpha=pi=u mod m. For a fixed integer q>=2
let f_i,p_j count the next q-adic digits floor(alpha/m),floor(pi/m)
modulo q. Define the following polynomials in t for one rectangle:

```text
w_ij=1+t*(q*[i=j]-1),
R_i=sum_j p_j*w_ij,             C_j=sum_i f_i*w_ij,
A=sum_i f_i*R_i,
R_s=sum_i f_i*R_i^s,            C_s=sum_j p_j*C_j^s,
S_s=sum_(i,j) f_i*p_j*w_ij^s,
T=sum_(i,j) f_i*p_j*w_ij*R_i*C_j,
U=sum_(i,j) f_i*p_j*w_ij^2*R_i,
V=sum_(i,j) f_i*p_j*w_ij^2*C_j,
K2=-R_2-C_2+S_2,
K3=2R_3+2C_3+6T-6U-6V+4S_3.
```

Here R_s,C_s are scalar power sums, distinct from the indexed R_i,C_j.
Sum A,K2,K3 over the rectangles. The matching polynomial is

```text
G_q(t)=A(t)^3+3*A(t)*K2(t)+K3(t).                       (1)
```

To prove (1), apply inclusion-exclusion on partitions of the three
future positions and independently of the three past positions.
The discrete partition has coefficient 1, each pair partition -1,
and the triple partition 2. Two discrete partitions give A^3.
A single pair partition gives -3A*R_2 or -3A*C_2; equal pair
partitions give 3A*S_2. A triple on one role gives 2R_3 or 2C_3;
the six unequal pair-pair choices give 6T. Triple-pair and pair-triple
choices give -6U and -6V, and two triples give 4S_3. Equal coordinates
belong to the same rectangle, which justifies summing these quantities.
Cross-role coincidences impose no exclusion.

For a matching, put c_i=q*[tau_i/m=0 mod q]-1. Since the two endpoints
share their coarse residue, tau_i/m is exactly the difference of their
integer quotients: there is no subtraction borrow. The corresponding
weight is product_i(1+t*c_i). Thus

```text
G_q(0)=nu_B(m),              G_q(1)=q^3*nu_B(qm).       (2)
```

For q=3 its coefficients are nu_B(m),3V1,3V2,V3, where
V_j is the sum of the product of the first j signed digits over ordered
matchings. The binary analogue uses c_i=(-1)^(tau_i/m). In particular
27nu_B(3m)=nu_B(m)+3V1+3V2+V3. Every selected zero triple contributes
q^3 to G_q(1), as required.

## Coarse cut and conditional estimate

The word bound proved in
[[theory/g2_divergence/L4958_p5_matching_path_consumer/_proof|L4958's entropy argument]]
gives M_B=sum_b |F_b||P_b|=O(2^(alpha B)) with alpha<17/30.
It uses at most one ordinary band integer per complete cylinder and
neither a lower bound nor a residue-independence hypothesis.

For any path in the statement, definition of e_j gives

```text
nu_B(m_(j+1))<=q_j^(-2)nu_B(m_j)+e_j.
```

Iterating and using nu_B(4)<=M_B^3 yields

```text
(S_B)_3 <= nu_B(m_T)
 <= (4/m_T)^2 M_B^3+E
 <= C 2^(-B/10)+E.                                    (3)
```

The last inequality follows from m_T>=2^ceil(9B/10) and
3alpha<17/10. The cut need not identify all translations with equality:
the first inequality in (3) already keeps the designated zeros.
An early empty path may be padded with empty refinements to that cut;
the exponential initial bound is asserted only after this padding.

If e_j<=A B^2, each later factor is at most 1/4, so E<=(4/3)A B^2.
When all q_j are 9 or 27 the factor is at most 1/81, improving this
constant to 81/80. Since (S_B-2)^3<=(S_B)_3 for S_B>=3,
S_B<=2+nu_B(m_T)^(1/3). The sublinear conclusions follow, including
the weaker sufficient condition E=o(B^3).

Finally
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 gives S_B>=B-O(1) along an infinite P5 orbit from one fixed source]],
contradicting those bounds. No such arithmetic bound on E or the e_j
has been proved here.

## Signed blocks and controls

For x_ell=nu_B(4*3^ell) and delta_ell=x_(ell+1)-x_ell/9,

```text
x_(ell+h)-3^(-2h)*x_ell
 =sum_(i=0)^(h-1) 3^(-2*(h-1-i))*delta_(ell+i).
```

The positive part may be taken after this signed sum. Negative
discrepancies within a block can compensate earlier positive ones.
By (2) the block toll is [G_(3^h)(1)-3^h G_(3^h)(0)]_+/3^(3h).

The identities hold also for artificial zero graphs and native signed
cycle vertices; they do not imply an arithmetic estimate. A repeated
cycle value is one integer, not many matching vertices. A quinary
application would require its own guarded supplier; ternary inverse
divisibility does not transplant to the five-adic inverse map. The
unrestricted H2 problem still requires a fixed-source bound uniform
in its band and time horizons, or a separate integer-specific bridge. ∎
