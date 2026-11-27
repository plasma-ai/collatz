---
name: theory/g1_tower/L3729_private_prime_word_realizers/_proof
desc: Distinct affine block roots allow separate prime congruences, compatible with the entire parity residue, and private valuations force independence.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3729_private_prime_word_realizers/_proof

Keep the finite word fixed and regard its source nu as indeterminate.
At a block start t_i its marked affine state is

    b_i(nu)=(A_i nu+B_i)/2^(t_i),   A_i != 0.

The root-separation argument in
[[theory/g1_tower/L3724_residual_block_moments/_proof|L3724]] proves
A_i B_j-A_j B_i != 0 for distinct blocks. It applies to both signs
of c: after scaling w=(a-2)x/c, the two branch fixed points are
0 and -1. Leaving the block at 0 makes all subsequent formal states
positive. Leaving the block at -1 makes the next state -1/2; subsequent
states stay dyadic and greater than -1, so cannot reach the non-dyadic
odd preimage -(a-2)/a of zero. Thus neither root can reappear at a
later block start.

For each i choose a distinct prime p_i avoiding 2a(a-2), every A_j,
and every nonzero determinant A_i B_j-A_j B_i. Only finitely many
primes are excluded, so this can be done. Impose

    n = -B_i/A_i mod p_i

for each i, together with the word's unique parity residue modulo 2^N.
The moduli are pairwise coprime. Chinese remaindering gives an infinite
arithmetic progression of sources. Take an arbitrarily large positive
member. Every affine state has positive slope, so all finitely many
states and marks are positive for sufficiently large members.

The prescribed prime divides b_i because its denominator is a power
of two. If it also divided b_j, the determinant A_i B_j-A_j B_i
would vanish modulo p_i, contrary to its choice. This proves the
private-prime assertion.

In an integer multiplicative relation among 2,a,b_1,...,b_B,
valuation at p_i forces the exponent of b_i to vanish. The remaining
relation 2^v a^w=1 has v=0 by the 2-adic valuation and w=0 because
a>1 is odd. This proves independence. The progression changes with
the word; the argument supplies no fixed n for a sequence of longer words.
