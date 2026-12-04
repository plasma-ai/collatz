---
name: theory/models_computation/sparse_transport/L8079_prescribed_past_residue_coset/_proof
title: "Prescribed past residues with exact carry and coefficient costs \u2014 proof"
desc: "Complete author proof with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Prescribed past residues with exact carry and coefficient costs — proof

**Dependency roles.** [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 supplies the native pair recurrence and unchanged-source height]]. [[theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing/_index|L8075 supplies forward divisibility and the source-height consumer]].

## Past functional and a complete coset

Write D=N-1, H=sum |c_m|, Z_t=sum c_m Y_(t+m), and
b_j=sum c_m epsilon_(j+m). Forward window contacts mean
b_t=...=b_(t+w-1)=0. Iterating the actual recurrence gives B^w|Z_t.
Iteration from position zero also gives

    B^t Z_t = Md sum_(j<t) A^(t-1-j) B^j b_j mod A^t.       (1)

B is invertible modulo A^t, so (1) computes phi from past digits only.
Let k_1,...,k_r be a full integral basis of K. If r=0 the nonzero fiber
is empty. Otherwise let g be the minimum ternary valuation of phi(k_i),
truncated at h+1. The fiber is empty exactly when g>h. If g<=h, reorder
so k_1 attains g, and put

    p=3^(h+1-g), u_i=phi(k_i)/3^g mod p.

The integer u_1 is a unit modulo p. A full basis of the homogeneous
congruence lattice K_0 is

    p k_1, k_i-(u_i u_1^(-1) mod p)k_1, 2<=i<=r.           (2)

Indeed, coefficient vectors satisfying the congruence are obtained by
solving uniquely for their first coefficient modulo p. Consequently
the complete desired fiber is

    a+K_0, a=(3^(h-g)u_1^(-1) mod p)k_1.                  (3)

There is no rational-nullspace scaling or omitted integer sublattice.

## Cover and source cost

For any basis e_i of K_0, let e_i* be its exact Gram--Schmidt rows.
Nearest-plane rounding of a in this basis leaves orthogonal residual
coefficients of magnitude at most one half. Hence a representative has

    H <= ceil sqrt((N/4) sum_i ||e_i*||_2^2).              (4)

Every representative of (3) has v3(Z_t)=h, so Z_t is nonzero and

    B^w 3^h <= |Z_t| <= H rho^(t+D)(Y_0+d).              (5)

The upper bound follows from Y_i+d<=rho^i(Y_0+d), valid for binary
digits on the same positive path. In complete-original coordinates
Y_0+d<7M(n+1); the original n and its atom are unchanged. Thus a
sufficient exclusion is

    B^(w+t+D)3^h > H A^(t+D)(Y_0+d).                     (6)

For a covering bound use D=N-1. None of (2)--(6) estimates (4)
uniformly as width and depth grow.

## Reverse carries and the periodic cost

Divide the prescribed congruence in (1) by the fixed d=3^19.
Starting with k_0=0, successive elimination from its last term gives

    A k_(r+1)=b_(t-1-r)+B k_r, 0<=r<t-1,
    b_0+B k_(t-1)=B^t M^(-1)3^20 mod 3^21.              (7)

These integer equations are equivalent to (3). To see equivalence,
the right side of (1), after removing Md, must be congruent to
B^t M^(-1)3^(40t-20) modulo 3^(40t-19). Each of the first t-1
divisions by A is exact; the last congruence is exactly the terminal
condition in (7). Reversing these steps recovers (1) with residue 3^h.

For maximum digit E, |b_j|<=EH. Recursing (7) with theta=B/A<1 gives

    |k_r| <= (EH/M)(1-theta^r).                          (8)

The binary case has E=1. If H<A, the first carry is zero by integrality,
and induction makes all the reverse carries zero. Larger H permits
nonzero carries but supplies no bound on the cost of achieving (7).

Suppose the digit segment is p-periodic, p>=2, on all indicated
indices, and w=p-1. The b_j are p-periodic; the forward contacts
annihilate all residue classes except j=t-1 modulo p. Put b=b_(t-1).
The past sum in (1) is b times a ternary unit: its nearest term is
B^(t-1)b, and the other possibly nonzero terms carry positive powers
of A. Therefore the prescribed residue forces

    v3(b)=h-19=40t-20, H>=|b|>=3^(40t-20).               (9)

In particular 3^h/H<=3^19. Increasing past depth at this fixed width
does not produce a free growing gain. Empty fibers, including those
where all p boundary classes vanish, satisfy no existence assertion.

The enlarged alphabet with the same A,B,M,d preserves (1)--(4) and
(7), but (8) pays E and the source cap in (5) becomes Y_0+dE. It is
a control, not a binary positive-integer orbit of the original problem.
