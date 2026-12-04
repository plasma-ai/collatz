---
name: theory/models_computation/annular_gluing/L12840_localized_native_kernel/_proof
title: "Localized native kernel and multiscale tail bound: proof"
desc: "Exact author argument with the finite evidence and application limits kept separate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Localized native kernel and multiscale tail bound: proof

***

For a binary word w of length L let

    Z_w = -sum_(s<L) e_s 8^s 9^(-s-1) mod 8^L,

where Z_w is the least nonnegative representative. A prefix of length h has
one residue modulo 8^h: its successive digit is forced by y mod 8 in {0,7}.
Induction therefore gives 2^h distinct prefix residues. Every prefix extends
as a formal binary word, so the length-L residues project onto exactly those
2^h values. This describes finite integer cylinders, not an infinite positive
integer source. The constant words have residues 0 and 8^L-1.

Put M=8^L, H=4^L and

    K_H(theta) = |sum_(j=0)^(H-1) exp(2 pi i j theta)|^2/H^2.

K_H is nonnegative and K_H(0)=1. For an integer 1<=Y<M-1 define E_L(Y) by
summing K_H((Z_w-Y)/M) over the nonconstant words. If Y survives L native
steps, its residue is Y itself and is not one of the two removed atoms.
Thus E_L(Y)>=1. An upper bound below one excludes that finite path.

Let d be circular distance from Z_w to Y, and D=M/(2H)=2^(L-1). For d>0,
the finite geometric sum and sin(pi d/M)>=2d/M give

    K_H((Z_w-Y)/M) <= min(1,D^2/d^2).

Use the value 1 at d=0 and call the sum of these bounds A_L(Y).
An empty minimum distance is infinity. Assume the least remaining distance
delta_L(Y)>=8^k, where 0<=k<=L.

Any half-open circular interval of length 8^h contains at most 2^h native
residues: each residue modulo 8^h appears once in the interval, and only 2^h
such classes are allowed. Since 8^h divides M, wrapping does not change this
argument. The distance annulus [8^j,8^(j+1)) is contained in two intervals of
length 8^(j+1), so has at most 2^(j+2) native residues. Every distance is at
most M/2. Hence

    E_L(Y) <= A_L(Y)
      <= sum_(j=k)^(L-1) 2^(j+2) D^2 / 8^(2j)
      <= (128/31) D^2 32^(-k)
       = (32/31) 2^(2L-5k).

For k=L the first sum is empty and the same inequality holds. If
5k>=2L+1, the last bound is at most 16/31<1, proving finite exclusion.

The evidence reconstructs all residues through L=12, verifies the projected
cardinalities and annular counts, and checks the exact rational majorants.
At L=12, Y=7 has delta=5545016>=8^7 and A_L(Y)<=1/1984. The actual surviving
source Y=5545023 has distance zero and is correctly outside the hypothesis.
The estimates are tested bounds, not an assertion that every positive source
has the required separation at arbitrarily large horizons.
