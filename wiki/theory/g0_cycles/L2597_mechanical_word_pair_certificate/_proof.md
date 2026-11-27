---
name: theory/g0_cycles/L2597_mechanical_word_pair_certificate/_proof
desc: An adjacent transposition between mechanical rotations changes one numerator monomial and gives a strict pair certificate.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g0_cycles/L2597_mechanical_word_pair_certificate/_proof

***

At position i, e_i=2 exactly when the residue i*B modulo K is at
least K-B. Rotation by s adds one to this residue. Its exponent
differs only at the two residues K-B-1 and K-1. They occur at
t=K-s-1 and t+1=K-s, respectively, since s*B=1 modulo K.
Here 0<=t<=K-2. The original pair is (1,2); the rotated pair is
(2,1).

The numerator formula at a phase is

    n_0=sum_(j=0)^(K-1) 3^(K-1-j)*2^S_j.

An adjacent swap from (1,2) to (2,1) changes only the prefix sum
S_(t+1), increasing it by one; all other prefix sums agree.
The numerator for the rotated word is n_s. Consequently

    n_s-n_0=3^(K-t-2)*(2^(S_t+2)-2^(S_t+1))
           =3^(K-t-2)*2^(S_t+1).

The numerator difference is nonzero and has core one. D is prime
to six, so the common divisor of D and all raw numerators, which
divides this difference, is one. The common reduced denominator is D.

Since E=K+B>=3, reduction modulo eight gives
D=-3^K=5 or 7 modulo eight. With D>0 this rules out D=1.
Thus the pair difference has core 1/D<1. A nonzero integer difference
has core at least one, excluding an integer realization. Rotation
does not change the source or this conclusion.

The multiplier and sign are essential. The negative-unit controls
have D<0 for their positive realizations. The multiplier-five controls
use D=2^E-5^K, and their exponent-one/exponent-three transposition
need not give a numerator smooth over {2,5}. The trivial unit word
(2) has K=1 and D=1 and is outside the hypotheses. Offset-q
integer clearings multiply the pair difference by q and need not
retain its strictness.
