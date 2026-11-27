---
name: research/g0_cycles/half_coordinate_integrality
title: Exact integrality in the two half coordinates
desc: >-
  The normalized half sum and difference split the original reduced
  denominator exactly. Inverse binary congruences accept rational words;
  a height-bounded residue test recovers ordinary integrality but leaves
  uniform positive-word strictness open.
tags: []
sources: []
created: 2026-10-25T02:00:00Z
updated: 2026-10-25T02:03:45Z
---

# Exact integrality in the two half coordinates

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/half_coordinate_integrality/evidence/_index|evidence/]]: Exact denominator splits, inverse congruences, height-bounded residues, primitive rational fixtures, finite integer shadows and signed controls.

***

This author-recorded argument tests whether simultaneous inverse constraints
on normalized half coordinates supply an arithmetic certificate for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|positive integer cycle exclusion]].
The exact denominator decomposition below identifies the missing ordinary
integer input. The binary congruences alone do not supply it. A bounded
residue repair is exact, but its uniform strictness remains unproved.
No cycle-exclusion conclusion or independent verification is asserted.

The existing
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|cycle-lattice argument retains the full conductor as a single cyclic obstruction]]:
the edge matrix has determinant Delta, coprime power-of-two and
power-of-three maximal minors, and cyclic cokernel of order Delta. The
forcing vector's class has order equal to the original reduced denominator.
The calculation here shows how that obligation divides between two
coprime half factors. It does not add an independent closure condition.
It complements
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|the scoped literal half fold]],
whose integer descent requires constant absolute discrepancy and its stated
coprimality condition.

## Exact denominator decomposition

Let w=(e_0,...,e_(2t-1)) have positive integer letters and total 2a,
with Delta=2^(2a)-3^(2t)>0. All indices of the word are cyclic. Put

    D=2^a-3^t, M=2^a+3^t, Delta=DM,
    E_(i,j)=sum_(0<=k<j)e_(i+k),
    rho_i=sum_(0<=j<2t)3^(2t-1-j)*2^E_(i,j),
    x_i=rho_i/Delta,
    h_i=sum_(0<=j<t)e_(i+j)-a,
    l_i=max(-h_i,0), r_i=max(h_i,0),
    S_i=2^l_i*x_i+2^r_i*x_(i+t),
    U_i=2^l_i*x_i-2^r_i*x_(i+t).

Write den(x) for the positive reduced denominator of a rational number.
The identity 2^e_i*rho_(i+1)=3rho_i+Delta shows that every rotation
has the same reduced denominator q, since 2 and 3 are units modulo Delta.
The half factors are positive and coprime: their common divisor is odd,
and divides both 2*3^t and 2^(a+1), so is one.

Since h_(i+1)=h_i+e_(i+t)-e_i and h_(i+t)=-h_i, the normalized equations are

    alpha_i=e_i+min(h_(i+1),0)-min(h_i,0),
    Q_i=2^l_i+2^r_i=1+2^|h_i|,
    C_i=2^l_i-2^r_i,
    2^alpha_i*S_(i+1)=3S_i+Q_i,
    2^alpha_i*U_(i+1)=3U_i+C_i,
    S_(i+t)=S_i, U_(i+t)=-U_i, sum_(i<t)alpha_i=a.

Each alpha_i is a positive integer. If both discrepancies are
nonnegative, it is e_i; if both are nonpositive, it is e_(i+t).
At a crossing from negative to nonnegative it is e_i-h_i>0;
at a crossing from nonnegative to negative it is e_(i+t)+h_i>0.
The half sum of the alphas is a by telescoping the two min terms.

The periodic and antiperiodic returns give den(S_i)|D and den(U_i)|M.
Their definitions also give den(S_i)|q and den(U_i)|q. The inverse
equations are

    x_i=(S_i+U_i)/2^(l_i+1),
    x_(i+t)=(S_i-U_i)/2^(r_i+1).

As q is odd, these imply q|lcm(den(S_i),den(U_i)). The two coordinate
denominators are coprime, and their product also divides q. Consequently,
at every cut,

    den(S_i)=gcd(q,D),
    den(U_i)=gcd(q,M),
    q=den(S_i)*den(U_i).                                  (1)

These are equalities of reduced denominators. In particular, for
coordinates obtained from this same fixed word,

    every x_i is an ordinary integer
      iff S_i and U_i are ordinary integers at one cut.    (2)

Once (2) holds, reducing the literal source equations modulo two gives
oddness of all original phases, hence exact valuations. Positivity follows
from Delta>0 and the positive word. Independently chosen integers S and U
do not satisfy this statement: they must be the actual coordinates of the
same original rational cycle.

There is also a direct numerator identity. Let F_j=sum_(i<j)alpha_i and

    B_S=sum_(j<t)3^(t-1-j)*2^F_j*Q_j,
    B_U=sum_(j<t)3^(t-1-j)*2^F_j*C_j.

Then S_0=B_S/D and U_0=-B_U/M. Recombining the coordinates gives

    M*B_S-D*B_U=2^(l_0+1)*rho_0.                          (3)

Since D and M are coprime and odd, (3) implies
gcd(D,B_S)=gcd(D,rho_0) and gcd(M,B_U)=gcd(M,rho_0).
The two vanishings are an exact factorization of the full-conductor test,
not independent random data or additional arithmetic premises.

## Inverse congruences and rational controls

Every positive exponent word already has all x_i in the odd units of Z_2:
rho_i and Delta are odd. Thus every such rational word satisfies

    S_i+U_i = 2^(l_i+1) modulo 2^(l_i+2),
    S_i-U_i = 2^(r_i+1) modulo 2^(r_i+2).                 (4)

Residues of rationals with odd denominator use its inverse modulo the
indicated power of two. Also S_i>|U_i| for every positive rational source.
Neither (4) nor this positivity distinguishes ordinary integer coordinates
from rational coordinates with odd denominator.

A primitive sum-only counterfeit makes the missing condition explicit:

    w=(1,2,2,2,4,1,1,1,1,1), D=13, M=499,
    S=(163,249,189,143,108),
    U=(1257,139,-769,-951,-838)/499,
    B_S=2119, B_U=-1257,
    q=499, den(S)=1, den(U)=499, min x=5005/499>10.

It satisfies the normalized periodic and antiperiodic equations, positivity
and all inverse congruences in (4). It fails ordinary integrality of U,
precisely the plus-factor test M|B_U. It is not a counterexample to a
construction whose premise includes ordinary integer U.

Arbitrarily long finite integer shadows do not supply closure either.
For any positive r, choose a positive odd integer N congruent to x_0
modulo 2^(2ar+1). After a prefix of exponent sum E, the difference from
the corresponding rational phase is 3^j*(N-x_0)/2^E. Inductively its
2-adic valuation exceeds the next prescribed exponent, so the next
r repetitions of w have exactly the prescribed valuations. They do not
close: the r-fold affine word has the same unique fixed point x_0,
which is not an ordinary integer. For the displayed witness one
repetition starts at 23723 and ends at 21383. The evidence also constructs
four- and seventeen-repetition shadows. This is a finite-orbit statement,
not an integer periodic realization retaining the same half sums.

The converse temptation also fails. Integral U does not force the original
word to be repeated. Two primitive positive words have the opposite split:

    (t,a)=(10,16): D=6487, M=124585,
    q=den(S)=6487, den(U)=1,
    B_S=873447, B_U=-124585, min x=54185/6487>3;

    (t,a)=(23,37): D=43295774645, M=231582132299,
    q=den(S)=43295774645, den(U)=1,
    B_S=3162214784199, B_U=-1621074926093,
    min x=255759507371/43295774645>5.

Their complete words are fixed executable inputs in `evidence/main.py`;
no search is needed to reconstruct either witness. Neither has an ordinary
integer full lift.

## A height-bounded residue repair

The preceding failure does not obstruct every use of binary residues.
An ordinary integer in a bounded interval can be isolated by sufficiently
precise residue information. Suppose the actual S_0 is an ordinary positive
integer, |U_0|<S_0, and U_0=-B_U/M. Choose B with

    2^B>2*M*S_0,

and let r_B be the centered integer representative of U_0 modulo 2^B. Then

    |r_B|<S_0 iff U_0 is an ordinary integer.              (5)

If the left side holds, M*r_B+B_U is divisible by 2^B and has absolute
value M*|r_B-U_0|<2*M*S_0<2^B. It is zero, so r_B=U_0.
Conversely, an integral U_0 is inside the centered residue interval and
is its own representative. This uses an ordinary integer representative
and an archimedean bound, beyond the congruence assertions in (4).

For the counterfeit, B=18 and r_B=47283, outside (-163,163), so this
repair rejects its missing integer lift. But (5) is equivalent to M|B_U.
On an integral source the residue lies inside the interval. An exclusion
requires proving that it lies outside for every nontrivial primitive
positive word with integral S. No such uniform residue bound is supplied.
Increasing the bit precision alone does not supply that estimate.

This is the same missing strictness, in a different coordinate chart, as
the distinction exposed by
[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|the qualified fixed-modulus completeness result]].
That result supplies certificates for nonintegral words under its stated
conditions; it does not establish their nonintegrality. Neither result
precludes a new construction proving the required strictness.

## Finite scope, controls and remaining gap

The complete positive-word cell (K,A)=(10,16) has 5005 words. The exact
denominator counts are:

| (den(S), den(U)) | Words | Primitive words |
| --- | --- | --- |
| (1, 499) | 410 | 410 |
| (13, 1) | 35 | 0 |
| (13, 499) | 4560 | 4560 |

No word has both denominators one, and all 410 integral-S words fail the
bounded-U test. The larger primitive fixtures show why the repeatedness
of the 35 words cannot be extrapolated. The cell contains ten one-block
and 225 two-block presentations. Their nonintegrality is a finite check,
not a universal proof for one- or two-block cycles.

Seven literal controls are checked in doubled presentations: the 3x-1
cycles through 5 and 17, the negative 3x+1 cycles through -1, -5 and -17,
and the 5x+1 cycles through 13 and 17. Each has q=den(S)=den(U)=1.
The positive controls have U=0 and pass the bounded test. The negative
controls are outside its positivity premise, while their exact integer
denominator split is accepted. No comparison-map cycle is excluded.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/half_coordinate_integrality/evidence/main.py
```

The deterministic evidence uses exact integers and fractions. It checks
the normalized equations, denominator identities, recombination and inverse
congruences throughout the finite cell, the bounded-lift subdomain, three
primitive rational fixtures, three finite integer shadows and seven literal
controls. It takes seconds and reads no cached success output. The universal
statements (1)-(5) are supported by the proofs above, not by the enumeration.

For an exclusion in the primitive even-even class, one must force M not to
divide B_U once S is integral, or use full integral S,U to construct a
smaller nontrivial integer cycle. The former is precisely integer exclusion
on that class; the latter needs a new target-selection operation. No
reduction of all remaining period and exponent cells to this class is
proved here, and no strictly weaker keystone is claimed.

The attempted extra inverse information is redundant on the rational
domain. The height repair distinguishes the counterfeit but recovers
the same full ordinary-integer predicate. A larger bit window or more
linear congruences, by themselves, do not prove the missing strictness.
A construction using full integer S,U remains possible and is not refuted
by these rational fixtures. No concrete uniform selector follows from
these completed tests, and no uniform-to-per-block Diophantine reduction
is obtained.
