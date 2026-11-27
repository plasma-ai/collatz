---
name: theory/g2_divergence/L4957_p5_modular_matching_identities/_proof
title: "Proof: modular matching identities"
desc: |
  L4957: Rectangle polynomials, exact digit refinements, zero retention,
  and a signed quadratic form with the actual subtraction borrow.
tags: []
sources: []
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:10:00Z
---

# Proof: modular matching identities

***

Use the conventions of [[theory/g2_divergence/L4957_p5_modular_matching_identities/_index|the statement]].
Write alpha=a/4 and pi=p/4. Both are ordinary integers because every
endpoint has depth two or three. Distinct bands have disjoint vertices
within each coordinate role.

## The matching polynomial

Fix m and a translation residue r. If u=alpha mod m and v=pi mod m,
then u-v=r mod m determines either residue from the other. Thus the
fibre is a disjoint union of complete bipartite rectangles, indexed by
(b,u,v). A rectangle with f future and p past vertices has, through
degree three, the matching polynomial

```text
1+fp z+(f)_2(p)_2 z^2/2+(f)_3(p)_3 z^3/6.
```

Multiplying the polynomials for disjoint rectangles and taking six times
the cubic coefficient counts ordered three-edge matchings. For one
rectangle the first three factorial cumulants are

```text
n=fp,
kappa2=(f)_2(p)_2-n^2=-fp(f+p-1),
kappa3=(f)_3(p)_3-3n(f)_2(p)_2+2n^3
      =2fp(f^2+p^2+3fp-3f-3p+2).
```

Cumulants add when these finite polynomials are multiplied. Consequently
the fibre count is N^3+3N K2+K3, with the sums in the statement. This
is polynomial algebra; no probabilistic independence assumption is made.

## The selected and terminal counts

Distinct zero edges have distinct future vertices and distinct past
vertices. They therefore give (S_B)_3 matchings at every modulus.
Congruence modulo pm implies congruence modulo m, proving monotonicity.

For an edge in band b, |tau|<2^(b-2), so the difference of two edge
translations has absolute value less than 2^(B-1). At m>=2^(B-1),
congruence is equality of the literal integer translations. At equality,
two edges sharing a future vertex also share their past vertex and band,
and hence are identical; the same holds with the roles exchanged.
Thus an ordered triple of distinct equal-translation edges is already a
matching. No terminal triple is lost, and mu_B(m)=C3_B.

## Signed digit refinements

For a coarse matching triple write tau_i=r+m q_i with 0<=r<m.
Let sigma_i=(-1)^(q_i). The pointwise identity

```text
4 [q_1=q_2=q_3 mod 2]
  =1+sigma_1 sigma_2+sigma_1 sigma_3+sigma_2 sigma_3
```

and permutation symmetry of ordered matchings prove the binary recurrence.
For ternary digits the pointwise identity is

```text
9 [q_1=q_2=q_3 mod 3]
  =1+sum_(i<j)(3[q_i=q_j mod 3]-1)
     +(3[q_1+q_2+q_3=0 mod 3]-1).
```

Its verification has three cases: all digits equal, exactly two equal,
or all distinct. The right side is respectively 9,0,0. Each pair sum
has the same total over ordered matchings, giving the coefficients 1,3,1
and the ternary recurrence in the statement.

To retain the actual carry, write alpha=u+m A and pi=v+m P with
0<=u,v<m. Then

```text
floor((alpha-pi)/m)=A-P-[u<v].
```

This holds also for negative translations. For the binary refinement the
edge sign is (-1)^(A+P+[u<v]); the borrow cannot be dropped from terms
in different rectangles.

## Exact quadratic representation

For a fixed modulus m, index the past residue groups by g=(b,v). Let p_g
be their sizes and y_g their sums of (-1)^floor(pi/m). For each future
group (b,u), let f_(b,u) be its size and Delta_(b,u) its sum of
(-1)^floor(alpha/m).

In a residue fibre r, the rectangle i attached to g has u=v+r mod m.
Put f_i=f_(b,u), p_i=p_g, d_i=(-1)^[u<v] Delta_(b,u),
h_i=f_i+p_i-1, and N_r=sum_i f_i p_i. Define a symmetric matrix H
on the past groups by adding, over all residues r,

```text
H_ii += (d_i^2-f_i) [N_r-2(f_i+p_i-2)],
H_ij += d_i d_j [N_r-h_i-h_j]       (i != j).
```

Then the exact binary signed term is

```text
W2=y^T H y-sum_g H_gg p_g.                              (Q)
```

To prove it, first choose the two signed edges. In one rectangle the
signed sum over their distinct future vertices is d_i^2-f_i, and the
sum over distinct past vertices is y_i^2-p_i. There remain
N_r-2f_i-2p_i+4 choices of the third edge. In different rectangles,
the signed sum is d_i y_i d_j y_j and the number of available third
edges is N_r-h_i-h_j. Summing over ordered first and second edges
gives (Q); off-diagonal matrix entries occur twice. The diagonal
subtraction excludes repeated ordinary past vertices and does not remove
selected zero triples.

## Scope and controls

Six abstract edges can have normalized translations 0,0,0,4,4,4,
all vertices distinct within each role. At m=4 they give mu=120,
mu(8)=12 and W2=-24, while their selected zero count contributes six
ordered triples. Thus W2 is not a zero count plus a nonnegative remainder.

Conversely any N distinct zero edges give mu(m)=(N)_3 at every m,
W2=(N)_3 and P3=Q3=2(N)_3. The ternary third-order term is essential:
discarding it would falsely replace persistent count (N)_3 by
7(N)_3/9. These bookkeeping examples are not asserted to satisfy the
complete growing P5 windows.

The identities hold for finite ordinary sets in the signed and quinary
controls as well. The actual 3x-1 fixed anchor z=4 is one vertex, not
many vertices obtained by repeated visits. The native 5x+1 lattice is
z=3x+1=1 mod 3. None of these combinatorial identities supplies the
unproved, ternary-specific uniform arithmetic estimate. ∎
