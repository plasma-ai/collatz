---
name: theory/g1_tower/L3720_affine_carry_cycle_corrections/_proof
title: Balanced affine relations and complete carry-cycle corrections
desc: Five-state balanced relations yield normalized cycle Grams and a positive paid gain; residue separation limits one repeated family and a complete-gradient repair escapes it.
tags: []
sources: []
created: 2026-10-27T15:45:00Z
updated: 2026-10-27T15:45:00Z
---

# Balanced affine relations and complete carry-cycle corrections

## The first higher balanced affine correlations

Assume x_0,...,x_4 are consecutive positive integer states, the first
four steps are odd, and the block is nonconstant. With b=a-2 and
y_j=b x_j+c>0, one has y_j=y_0(a/2)^j. A balanced integer relation
between equal numbers of its graph monomials is a polynomial P with

    P(1)=P'(1)=P(a/2)=0.

The first condition retains cardinality, the second time, and the third
the actual exponent. The toll cancels only after the first condition.
For degree at most four, Gauss's lemma gives

    P(z)=(2z-a)(z-1)^2(Az+B),        A,B integers.         (4)

In particular A=B=1 gives coefficients

    (-a, a+2, a-2, -(a+2), 2).                           (5)

The positive and negative masses are both 2a+2. For a=3 the five-state
relation is (-3,5,1,-5,2), of order eight; for a=5 it is
(-5,7,3,-7,2), of order twelve. These are the minimum nonzero orders
for their respective five-state blocks. A finite proof of minimality:
if the order is at most R, (4)'s end coefficients imply |2A|<=R and
|aB|<=R. Enumerating these integer pairs for (a,R)=(3,8),(5,12)
gives the indicated minimum, attained only by (A,B)=(1,1),(-1,-1).
This argument makes no minimum-order assertion for longer blocks.

Consequently the five-term original graph has the same moments as five
independent circle characters below order eight for a=3, and below
order twelve for a=5. At the first differing moment the respective
excesses in integral |F|^(2r) are

    2 (8!/(5!1!2!)) (8!/(3!5!)) = 18816,
    2 (12!/(7!3!2!)) (12!/(5!7!)) = 12545280.             (6)

Indeed every nontrivial coincident pair at that order has the sole
relation (5), with no common entries to remove. These are genuine
time-coupled integer equalities, invisible to the fourth moment. They
depend on a, but hold for both toll signs and do not by themselves
distinguish positive ternary dynamics from the signed map.

## A normalized correction that uses the relation

For the ternary example (15,23,35,53,80), take the monomial indices

    (0,0), (1,8), (2,16), (3,24),
    (4,51), (5,78), (4,60), (2,30).                     (7)

Successive differences around this closed walk are actual source
differences: three copies of x_1-x_0, two of x_4-x_3, one of x_2-x_3
and two of x_1-x_3, with their time differences. Relation (5) closes
the walk. Every nonzero index in (7) lies in the original bidisk.

For the quinary example (5,13,33,83,208), the analogous twelve indices
are

    (0,0), (1,8), (2,16), (3,24), (4,32), (5,40),
    (6,165), (7,290), (6,240), (5,190), (4,140), (2,70).

For each five-state graph, direct comparison with its ten forward
differences shows that the complete Gram of these monomials is

    G=lambda I+Adj(C_L),     lambda=N+1,

where L=8 or 12 and C_L is the cycle graph. The diagonal includes the
multiplier norm. All other off-diagonal entries are zero. Any affine
rescaling of that nonconstant homogeneous block preserves these equality
tests. At longer cuts the entire source Gram must be recomputed; it
need not remain a pure cycle.

For any even L>=4, solving the cycle Gram with the origin coefficient fixed to one gives
an admissible polynomial h and E=1/(G^(-1))_(0,0). For lambda>2, put

    z=(lambda-sqrt(lambda^2-4))/2,     D=sqrt(lambda^2-4).

The whole-line inverse kernel is (-z)^|k|/D. Summing its translates
modulo even L gives

    E_cycle=D(1-z^L)/(1+z^L).                            (8)

This is also an immediate finite rational Schur computation. Unfold the
two half-cycles into independent arms of length L/2. Their complete
Gram minimum is E_unfolded=lambda-2 r_(L/2), where

    r_0=0, r_(j+1)=1/(lambda-r_j),
    r_j=z(1-z^(2j))/(1-z^(2j+2)).

Thus the actual relation gives the strictly positive complete saving

    E_unfolded-E_cycle
      =2D(1+z^2)z^L/((1+z^L)(1-z^(L+2)))
      =2 lambda^(1-L)(1+O(lambda^(-2))).                (9)

The unfolding is a comparison of these specified finite spaces, not
a comparison with the global optimum on another marking. Equation (9)
already includes both norms and normalization; no uncharged complementary
term is hidden in it.

At source 65535,N=23, multiplying the spatial indices (7) by 4096
still gives exactly the pure cycle Gram. Its complete energy is
3939936/164737, approximately 23.9165214858. The saving (9) is
24/54371282113, about 4.4141e-10. At lambda=24 the corresponding
twelve-cycle saving is about 1.3397e-15. This is an a-dependent gain,
but its local size does not pay the full source energy.

## Repetition, its exact limitation, and a mixed repair

Reoptimizing the same seven nonconstant directions against the current
complete pair and multiplying the resulting factors preserves h(0,0)=1.
For source 65535,N=23 the first four complete energies are

    23.9165214857622, 23.9163982631217,
    23.9163980796995, 23.9163980794265.

The final product reaches time 42; all those rows enter the energy.
No asymptotic conclusion follows from these four values.

There is, however, an exact support restriction. If h=H(s,u^M) and
h(0,0)=1, split
F by its spatial residues modulo M. Different residues stay orthogonal
after multiplication. If U residues contain a single source row, then

    E_N(h)>=(1+U)||h||^2>=1+U.                           (10)

The first five-state correction above and every product of its factors
have M=4096. The complete N=23 prefix has one residue class of size five
and eighteen singleton classes, so this entire repeated family has
E>=19. This is a finite-source limitation of that subalgebra, not a
refutation of a cofinal source-dependent bound C(n).

A direct repair joins the cycle directions from every available
five-state odd window of the same prefix. For source 65535 these are
the thirteen starts 0,...,12; their 91 nonconstant directions have spatial
gcd one. Their joint complete Schur energy is 22.9888681034.

Then let r=P A_N h be the full original-bidisk gradient, deleting only
the origin. When r is nonzero, use

    h_new=h-eta r,   eta=||r||^2/<r,A_N r>,
    E_N(h_new)=E_N(h)-||r||^4/<r,A_N r>.                 (11)

The omitted-direction issue in [[theory/g1_tower/L3711_mixed_interface_corrections/_index|the full interface construction]] is absent:
every source pair contributes before P is applied. Formula (11) includes
all shallow rows and every terminal row, including new time-zero spatial
terms when present. Exact rational tests give:

| source | N | joined directions | joint energy | after full gradient |
|---|---:|---:|---:|---:|
| 65535 | 23 | 91 | 22.9888681 | 19.5337334 |
| 27 | 24 | 21 | 24.7625864 | 20.4884956 |
| signed 17 | 22 | 7 | 22.6495031 | 17.2957126 |
| quinary 21845 | 21 | 143 | 20.9033563 | 17.3378479 |

All four spatial gcds are one. The columns and the full gradient belong
to one actual source in each row; varying sources in this table is not
a cofinal argument for a fixed n. The usual periodic multipliers remain
available: signed periods three and eleven have bounds 8 and 24, and
quinary period seven has bound 16, at cuts at least their periods.

The necessary next estimate is nonperturbative control of the signed prefix balance in [source transport](source_transport.md), or of
successive complete deficits after joining these carry cycles with
their cross-window and return terms. The local gain (9) is proved and
too small to supply that estimate by itself. The mixed repair (11)
escapes the residue restriction and has actual complete first tests;
its useful cofinal rate is unknown. No all-level source estimate,
separate normalization, or terminal payment is inferred from a finite
improvement. The sole use of 27/32 remains the checkpoint attainment
argument in [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|the checkpoint step of the complete sketch]].
