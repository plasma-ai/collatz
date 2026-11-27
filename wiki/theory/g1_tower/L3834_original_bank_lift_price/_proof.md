---
name: theory/g1_tower/L3834_original_bank_lift_price/_proof
desc: Evaluation ideals, exact affine pullback and the common-divisor transition under a signed transfer.
tags: []
sources: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:30:00Z
---

# theory/g1_tower/L3834_original_bank_lift_price/_proof

This proves
[[theory/g1_tower/L3834_original_bank_lift_price/_index|L3834]].

Write V=-UR+kI. The set of evaluations is

    {U(M-R)+kI: U,k integers}=g Z.                       (1)

For the transported residue, the exact prefix identity gives

    2^n(B-R_B)=q^o(M-R) modulo I.

Both smooth factors are units modulo I. Taking gcd with I proves
gcd(I,B-R_B)=g. The local form has the exact rational pullback

    uB+v=(u q^o M+uC+v2^n)/2^n.                         (2)

Its numerator at R equals 2^n(uR_B+v) modulo I, so membership agrees.
The denominator is retained in (2); invertibility modulo I does not
make it a free ordinary integer coefficient.

By (1), a prescribed value swA belongs to the evaluation ideal precisely
when g divides swA. Since g is prime to 2q, this is equivalent to

    g/gcd(g,A) dividing out_q(s).                        (3)

The positive integer on the left itself attains the minimum multiplier.
This is existence of some lattice form with that value, not a bound on
its individual coefficients U,V. When A is small but g is exponentially
large, the outside multiplier in (3) is correspondingly large.

For the separate transfer identity, g0 divides both y and z and is prime
to 2q. Hence

    gcd(g0,gc)=gcd(g0,y+ct,z)=gcd(g0,ct)
               =gcd(g0,c C_t).                          (4)

Thus g0 divides gc iff g0 divides c C_t, which is equivalent to the
stated divisibility of c. This includes c=0. The sign of t makes no
difference to (4).

For a complete local exit recurrence, the polynomial

    2^k B_next-q^(o+d_next)B-q^d_next A

is identically zero after substituting its two prefix formulas. It also
vanishes at the transported residues. Treating this zero identity as an
additional independent nonzero evaluated form would evade (1) only by
discarding its constant term. A genuinely nonzero smooth multiple of A
must satisfy (3). No positivity or infinite-orbit theorem is used in this
algebraic conclusion; the positive-integer restriction enters only in
applications that select or estimate the actual complete rows.
