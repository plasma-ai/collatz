---
name: theory/g0_cycles/L2944_guarded_binary_donor_supplier/_refutation
desc: "A complete primitive K17,A27 counterexample at forcing71515, with every source phase and every donor choice checked."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2944_guarded_binary_donor_supplier/_refutation

***

Take

    e=(1,1,1,2,2,2,2,2,1,2,1,2,1,2,1,2,2).

Its length 17 is prime and it is nonconstant, so the word is primitive.
Direct cyclic numerator evaluation gives

    A=27, Delta=5077565, rho_0=550309427,
    G=71, c=71515.

The source integer phases X_i=rho_i/G are

    7750837,11662013,17528777,26328923,19764571,14841307,
    11148859,8379523,6302521,9489539,7135033,10738307,
    8071609,12143171,9125257,13723643,10310611.

Each is positive and odd, and each row is exactly
3X_i+71515=2^e_i X_(i+1), cyclically. Its normalized minimum is
6302521/71515>88>33. The word has ten twos and five cyclic 21
transitions, giving binom(10,5)=252 possible donor vectors.

The evidence evaluates rho_f modulo 71 for every five-element subset
of the ten source-two positions. Exactly one residue is zero: the
canonical vector d=a. This exhaustive finite calculation is part of
the refutation; testing only selected subsets would not suffice.
The checker also verifies each source row and the full family size.

The doubled presentation e^2 has K=34,A=54,
Delta=1337216809815415 and G=18698410261. It has the same forcing
and minimum, and only its canonical member among binom(20,10)=184756
donors. This is an additional complete test, not a primitive witness
and not a theorem about all repetitions.

If source-two target letters may instead be any positive composition
with total 20, the same source has 1240 admitted targets among 92378
words, identity included. Thus the counterexample refutes the exact
donor restriction in the statement; it does not refute every legal
source-one-preserving construction. All of these unit-normalized cycles
are rational. No ordinary positive 3x+1 countercycle is produced.

**Verification record.** Author-recorded exact finite refutation. The
portable evidence recomputes the whole source and complete donor family;
no independent review or Lean warrant is asserted.
