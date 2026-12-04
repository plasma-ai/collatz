---
name: theory/models_computation/L9672_record_cap_finite_decoder/_proof
desc: "Every strict backward record has an explicit height cap and a finite exact integrality decoder."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9672_record_cap_finite_decoder/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9672_record_cap_finite_decoder/_index|L9672]].

## Source convention

Indices are cyclic. For a forward prefix of j exponents starting at i,
write E_(i,j) for their sum, E_(i,0)=0. The original, unreduced numerator is

    N_i = sum_(j=0)^(K-1) 3^(K-1-j) 2^E_(i,j).

Thus D and every N_i are odd, D is prime to six, and the displayed source
equations hold exactly. No numerator or denominator is reduced here.

## Minimum and cap

A backward window of length j gives

    2^H x_i = 3^j x_(i-j) + C,   C>0.

If x_i is a minimum, 2^H<=3^j would imply x_i>x_(i-j), a contradiction.
Hence every minimum is a record. At a record i, apply its condition to
the suffix complementary to a forward prefix of length j. For 1<=j<K,

    3^(K-j) 2^E_(i,j) < 2^A.

Consequently each summand of N_i is below 2^A/3. The j=0 summand has
this property because D>0. Summation proves N_i<K*2^A/3 and x_i<U.

## Finite decoder and its exact zero branch

Since K>=2, U>K/3>=2/3, so theta<=2U. Let Nstar=A+ceil(log2 K).
If r<theta, positivity and the preceding bounds give

    |N_i-D r| < 2K*2^A/3 < 2^Nstar.

The difference is divisible by 2^Nstar by definition of r. It is therefore
zero. Conversely, if x_i is an integer then 0<x_i<theta<2^Nstar,
so its representative is x_i. Integrality at one rotation implies D divides
every rotation numerator: the exact numerator recurrence and gcd(D,2)=1
propagate that divisibility. All rotations are then odd integers.

This is a finite decoder, not an exclusion of its integral branch.
For every smaller precision the representatives of an ordinary coordinate
are at most that coordinate, and therefore stay below theta.
The one-letter ordinary positive case is separately terminal: the equation
(2^e-3)x=1 forces e=2 and x=1. It is not needed in the K>=2 proof.

For implementation by actual forward windows, the endpoint parity
condition after exponent sum E supplies E+1 binary digits. The first
window reaching E+1>=Nstar has at most K+ceil(log2 K) letters: one
period supplies A exponents and each additional letter contributes at
least one. Minimality gives E<=Nstar-2+max_i e_i. These are finite
window bounds for a decoder, not strictness on its integral branch.

## Two false strengthenings

The complete word (1,1,3,1,2,2) has

    K=6, A=10, D=295,
    (N_0,...,N_5)=(1249,2021,3179,1229,1991,1567).

Its records are 0 and 3, and only 3 is the minimum. The preceding
three-letter word at record 0 is (1,2,2), whose constant cycle value is
23/5. But x_0=1249/295<23/5. Thus the usual backward lower bound,
derived by assuming x_(i-j)>=x_i, is not valid at an arbitrary record.
The upper cap proved above is valid at both records.

The source is one complete positive rational cycle. The argument uses
ordinary integrality only in the decoder's retained branch; it does not
infer a contradiction from rational decoding. The positive-offset minimum
argument does not apply to 3x-1. The analogous cap and decoder for positive
5x+1 sources retain that map's native integer cycles.
