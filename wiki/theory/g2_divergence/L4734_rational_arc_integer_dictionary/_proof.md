---
name: theory/g2_divergence/L4734_rational_arc_integer_dictionary/_proof
title: Rational arc confinement and its integer dictionary — argument
desc: A symmetric rational-power arc is exactly a positive integer two-branch recurrence; the GE and two additional alphabets select explicit cosets.
tags: []
sources: []
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:12:52Z
---

# Rational arc confinement and its integer dictionary — argument

***

Use the positive shortcut map T(x)=(3x+1)/2 at odd integers and x/2 at
even integers. A block records the literal parity at each shortcut step.
For general p,q the claim first concerns a separate integer recurrence.

## From a confined arc to ordinary integers

Let M_j be the unique nearest integer and e_j=eta*r^j-M_j. Since p>=3,
uniqueness holds. The integer

    delta_j=q*M_(j+1)-p*M_j=p*e_j-q*e_(j+1)

has absolute value at most (p+q)/p<2, so belongs to {-1,0,1}.
If delta=1, then e_j>0 and e_(j+1)<=0: either contrary sign would make
the displayed value strictly below one, or at most one only at a zero
boundary. The case delta=-1 reverses the signs. When delta=0,
e_(j+1)=r*e_j.

An error e_j=0 forces delta_j=0 because |q*e_(j+1)|<=q/p<1. All later
errors then vanish. The recurrence q*M_(j+1)=p*M_j implies q^k divides
M_j for every k, hence M_j=0 and eta=0, a contradiction. Likewise an
endpoint e_j=1/p forces delta_j=1 and e_(j+1)=0; the negative endpoint
is symmetric. Thus no zero or endpoint error occurs.

Set epsilon_j=[e_j<0]. The sign cases give

    delta_j=epsilon_(j+1)-epsilon_j,
    y_j=q*M_j-epsilon_j,
    q*y_(j+1)=p*y_j+(p-q)*epsilon_j.

The y_j are positive for large j, since eta*r^j tends to infinity. They
are positive at every j: a zero integer state forces epsilon=0 and stays
zero, while any negative integer state stays negative under either
branch. Reducing the recurrence modulo q gives y_j=-epsilon_j modulo q.
Reducing modulo R, using gcd(q,R)=1, gives constant y modulo R.

## From an integer path to a confined arc

Let y_j be a positive integral path and epsilon_j its digits. Since
p is a unit modulo q and R=p-q, its legal residues give integers
M_j=(y_j+epsilon_j)/q. Then

    q*M_(j+1)-p*M_j=delta_j=epsilon_(j+1)-epsilon_j.

The limit eta=lim r^(-j)*M_j exists, by its geometrically summable
increments, and is at least y_0/q>0. Its errors are

    e_j=eta*r^j-M_j=(1/p)*sum_(i>=j) delta_i*r^(j-i).

Nonzero delta_i alternate. They occur infinitely often: an eventually
constant epsilon=0 forces y to be divisible by every power of q,
whereas epsilon=1 forces that divisibility for y+1. The resulting fixed
points 0 and -1 are incompatible with positivity. The alternating series
therefore has nonzero absolute value strictly below 1/p, with positive
sign when epsilon_j=0 and negative sign when epsilon_j=1. M_j is the
nearest integer. These constructions are inverse to each other.

## Literal block dictionaries

If two words of equal length have affine maps (p*x+c0)/q and
(p*x+c0+g)/q, and the head lattice is x=g*v+b, put

    d=((p-q)*b+c0)/g,
    y=(p-q)*v+d=((p-q)*x+c0)/g.

Then q*v_next=p*v+d+epsilon and the preceding y recurrence follows.
The exact parameters are:

| Alphabet, epsilon=0 then 1 | p | q | g | b | c0 | d | y residue |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1110110,1101110 | 243 | 128 | 36 | 31 | 251 | 106 | 106 mod 115 |
| 110,101 | 9 | 8 | 2 | 1 | 5 | 3 | unrestricted |
| 11110111000,11110110100 | 2187 | 2048 | 128 | 111 | 2363 | 139 | 0 mod 139 |

For GE, the common first two parity bits give x=3 modulo 4; each block endpoint is 4 modulo 9. After discarding at most one
block, both conditions hold and x=31 modulo 36. For E1 the heads are odd. For E2 the common first
seven bits 1111011 give x=111 modulo 128. These justify the head lattices.

Conversely, an integer y path in the displayed residue gives integer
v=(y-d)/(p-q) and integer x=g*v+b at every step. Discard a finite prefix
until x is positive. Integral values of the word's affine map force its
unique parity residue modulo q, because p is odd and hence invertible
modulo q. Therefore each indicated word is literal. This proves the
existence equivalences, with arbitrary finite original prefixes allowed.
For GE the equivalent nearest-integer residues are M=17 modulo 115 in
state epsilon=0 and M=79 modulo 115 in state epsilon=1. The residue 106
belongs to y, not to M.

## Scope and controls

Empty bare arc A(243,128) implies GE exclusion; the specified residue
slice is equivalent. No implication with Mahler's specifically posed
3/2 problem is supplied. No paper nonexistence theorem is consumed.
For q=2 and odd p, every positive integer y admits its forced branch,
so arc confinement alone is not an exclusion principle.

The same GE words under native 5x+1 have p=3125, q=128, g=100, b=29,
c0=1087 and y=2997*v+880. Native prices and residues change. Positive
3x-1 cycles through 1,5,17 remain literal; their negative 3x+1 E1/E2
counterparts correspond to y=0, outside the positive claim. Ordinary
integrality is exactly the y recurrence and the literal parity residue,
not a property of a real or 2-adic coding alone.
