---
name: theory/g1_tower/L10782_critical_repunit_recurrence/_proof
desc: |
  The repunit coefficient has an exact square coordinate, nonuniform residue image, and logarithmic precision under exponent-period lifts.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10782_critical_repunit_recurrence/_proof

***

The three-adic coefficient sequence is

    a_e = s(2^e+(-1)^e)/2^(2e+1).

Direct substitution gives 8a_(e+2)=2a_(e+1)+a_e. A sharper local
description gives a specific mechanism to test, rather than judging
all carry selectors from a longest-run statistic.

Put U=-2, z_e=U^(-e) and delta_e=s(-1)^e. Then

    delta_e*a_e = (z_e+z_e^2)/2,
    1+8 delta_e*a_e = (1+2z_e)^2.                         (S)

These are rational identities. Since U=1 mod 3, z_e=1 mod 3.
For e!=1, elementary lifting gives

    v3(1+2z_e) = 1+v3(e-1).                             (V)

To see this, multiply by U^e: U^e+2=U(U^(e-1)-1), and
v3(U^r-1)=1+v3(r) for nonzero integer r. At e=1 the expression
vanishes exactly. In particular if v is the forced coefficient modulo
3^n and n>2+2v3(e-1), then

    v3(1+8 delta_e*v)=2+2v3(e-1).

The square condition is necessary arithmetic structure of the
coefficient. It imposes neither the bank congruence nor the full decoder.

### Exact fixed-precision distribution

At fixed parity, a full exponent period modulo 3^n has length
3^(n-1). The powers of U, and hence z_e, run through 1+3Z modulo 3^n.
Writing y=(1+2z)/3, their images are exactly

    delta_e*a_e = (9y^2-1)/8 mod 3^n.                   (I)

For n>=2 the number of distinct images is the number of square residues
modulo 3^(n-2), including zero. The density among all 3^n residues tends
to 1/24: the square-residue count modulo 3^r is

    1 + sum_{0<=j<=floor((r-1)/2)} 3^(r-2j-1).

Thus uniformity of the whole coefficient residue is false. This does
not by itself imply a large bias in its high digits or produce a long
zero run. A full period is exponentially longer than the exponent range
compatible with native precision; its distribution cannot be silently
transferred to that short range.

### First test: lift along the exponent period

Consider the explicit repair e'=e+2*3^j. It preserves parity. Let
r=v3(e-1) and j>r. Factoring the difference in (S) gives exactly

    v3(a_e'-a_e) = 2+j+r.                              (L)

Indeed, z_e'-z_e has valuation 1+j, and 1+z_e'+z_e has
valuation 1+r, since its difference from 1+2z_e has larger valuation.
At e=1 the exact formula is instead 2+2j.

This provides a precise Hensel-type lift, but it has the wrong size
for the target. A native clock obeys

    A^u 2^(2e) <= (Q+1)^u,  A>=2,
    du > 2e log_3(2),
    n=du-k > 2e log_3(2)-1-log_3(e).                    (P)

The second inequality follows from (Q+1)/A<Q. Thus required precision
is linear in e. In (L), the number of inherited digits is at most
2j+1, while e'>=2*3^j. At the critical exponent it is 2j+2 with
the same exponential growth of e'. The lift therefore preserves only
O(log e') digits and does not establish the linear precision required
at the new clock. The missing digits cannot be supplied by declaring the
old coefficient small. They would be a new arithmetic-selection input.

A small exact illustration is e=2, e'=56, j=3: the residues agree
through 3^5, with common residue 190, and differ modulo 3^6. This is
a modular-lift example, not a claimed native clock admission.

Trying to amplify the critical square by choosing an even larger
3-power in 1+8 delta*v also fails as a free parameter. Once n exceeds
that valuation, (V) forces its half-valuation to be 1+v3(e-1), at
most logarithmic in the positive integer e. The critical point cannot
be tuned independently of the exponent. No exclusion of general
nonsquare changing discriminants follows.

## Five-map comparison

Changing s changes a_e by its sign; (S)--(L) apply to both three signs.
For natural five the repunit exponent is e=2r and the sign is
s1=(-1)^(r+1). The corresponding coefficient is

    b_r=(4^r+(-1)^r)/(2*16^r),
    64 b_(r+2)=12 b_(r+1)+b_r.

With z=(-4)^(-r), (-1)^r b_r=(z+z^2)/2 again. Now z=1 mod 5
and 1+2z=3 mod 5, so the derivative is a unit, with no critical
amplification. The normalized coefficient (-1)^r b_r over a fixed-parity
period maps bijectively onto 1 mod 5,
and r'=r+2*5^j gives v5(b_r'-b_r)=1+j. It has the same
logarithmic-precision versus real-exponent mismatch. The existing
Q=5,e=2,u=3 control has b_1=4 mod 25, its correct coefficient.

For the bijectivity assertion, the powers of (-4)^2=16 run through
1+5Z modulo 5^n. The difference of (z+z^2)/2 at two such arguments
is (z-z')(1+z+z')/2; the second factor is a five-adic unit. The map
is therefore injective, and hence bijective, on this finite residue class.
