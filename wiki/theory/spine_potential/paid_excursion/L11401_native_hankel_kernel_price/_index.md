---
name: theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price
title: "L11401: Native Hankel kernel source price"
desc: "A normal binary or bounded-digit Hankel window forces a costly integer spanning direction at its unchanged positive original."
tags: []
sources: []
id: L11401
statement: |
  Let p>q>=2 be coprime integers, d=p-q, rho=p/q, E>=1 an integer,
   and M>=1, J>=1. Suppose qZ_(n+1)=pZ_n+d e_n holds in positive
   integers from Z_0 through N=M+J-1, with integers 0<=e_n<=E.
   Set A=(e_(i+j))_(i<M,j<J). For c in ker_Z A put
   S_i=sum_(j<J)c_j Z_(i+j). Then q^M divides S_0, and
   (Z_0+E)sum_(j<J)|c_j|rho^j<=q^M implies S_i=0 for 0<=i<=M.
   If additionally J>=M+2 and det(e_(i+j))_(i,j<=M)!=0, every
   finite integer set spanning ker_Q A contains c with
   (Z_0+E)sum_(j<J)|c_j|rho^j>q^M.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11401: Native Hankel kernel source price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price/_proof|_proof]]: A normal binary or bounded-digit Hankel window forces a costly integer spanning direction at its unchanged positive original.

***

This is an author-recorded finite lower price, tier 0. Integer
 divisibility, the positive envelope and the entire terminal state are
 retained. It gives no upper bound on a spanning set.
 The [proof](_proof.md) separates divisibility from the normal-index
 nonzero-evaluation argument.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
