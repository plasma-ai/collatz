---
name: theory/models_computation/L9605_terminal_word_completion/_proof
title: "Proof of L9605"
desc: "The last odd letter makes the numerator a unit; the exact order of two gives the exponent class and its least admissible representative."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-29T02:34:52Z
---

# Proof of L9605

***

The last odd letter contributes a power of two to S modulo a, and all
earlier odd contributions are divisible by a. Thus a does not divide dS.
For a=3 or 5, two has order a-1 modulo a, and

    v_a(2^(a-1)-1)=1.

Binomial expansion inductively gives
v_a(2^((a-1)a^j)-1)=j+1. Hence two has order (a-1)a^(k-1)
modulo a^k, the number of unit residues. This proves the unique exponent
class. It can be found by lifting an exponent modulo a: at each level
exactly one of the a candidates obtained by adding multiples of the old
period is correct modulo the next power.

An endpoint c=2^(t-L) is a positive integer exactly when t>=L.
The word equation a^k y+dS=2^t then gives

    y=(2^t-dS)/a^k>1  iff  2^t>a^k+dS.

The least admissible t therefore gives the smallest seed above one among
these power-endpoint completions at the specified cut.
An integral start and endpoint force every intermediate denominator to
cancel: an odd numerator over a power of two cannot lose that denominator
under the remaining odd multipliers. The prescribed parities follow because
a and d are odd. Positive inputs stay positive for the positive offsets,
and also for 3x-1 since (3x-1)/2>=1 on positive odd x.
The power-of-two endpoint reaches 1 by repeated even steps.

For a fixed U, its seed and endpoint increase with t, and every prefix is
an affine function with positive slope. Replacing any such power-endpoint
seed by the smallest one can only decrease its phases. The fixed point of UR depends
only on its two words, not on the seed used to describe U. Thus if a
power-endpoint seed lies below that fixed point, the least such seed also does.

At unit offset U=110 gives y=3,c=4; U=101 gives y=113,c=128.
The eight-letter word 11011010 instead has least t=158, and both its seed
and endpoint have 151 binary digits. Unbounded word coverage cannot be
substituted for a height-limited source selector. The same theorem explicitly
holds for both control maps, so it cannot alone distinguish the unit case.
