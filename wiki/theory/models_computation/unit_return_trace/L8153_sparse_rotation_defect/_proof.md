---
name: theory/models_computation/unit_return_trace/L8153_sparse_rotation_defect/_proof
title: "A sparse signed defect from finitely many mechanical edits — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A sparse signed defect from finitely many mechanical edits — proof

***

For any adjacent exchange at positions j,j+1, with current letters a,b,
direct comparison of the numerator formula gives the change

    (2^b-2^a)*2^(sum_(i<j)a_i)*3^(r-j-2).

On the alphabet {1,2} every nonzero term is a signed monomial in 2,3,
hence a unit modulo D. This formula concerns exponent words and changes
the firing matrix; it is not a legal firing-order interchange in one
fixed network.

For the mechanical base compare rotation by -b^(-1) modulo r. The two
words differ only by exchanging their first and last letters. Choose
a cut not between this mechanical pair and not across any edited pair
in either copy. There are at most 2k+1 forbidden cuts, so one is available
under the stated inequality. At this cut the base difference is one
monomial. Each edit adds one monomial to each of the two copies. This
constructs S=C_rotated-C_word with at most 2k+1 signed monomials.
No integrality test was used to choose or calculate these terms.

If the original-unit profile were integral, D would divide every phase
numerator and therefore S. Also S cannot vanish: phase numerators and D
are odd, so the prescribed exponent is the exact dyadic valuation at
every rational phase. Equal phase values would force equal subsequent
values and exponents, hence a shorter period, contrary to primitivity.
This last argument requires the positive cyclic profile, supplied by D>0.

## Exact tests and the missing estimate

One edit of the eight-letter mechanical example gives
S=-2048+1728-1458, whose gcd with D=1631 is seven. The high example
with r=12401 gives three terms and gcd 23. Thus even bounded edit count
and high ordinary height do not force coprimality. They leave open the
strictly weaker local estimate gcd(D,S)<D.

For r=306,b=179,A=485, apply exchanges at positions
3,39,78,117,156,195,235,273. Every rational phase remains above 1025,
the word is primitive, and its minimum Hamming distance from a distinct
rotation is 34. There is no two-mismatch pair. Shift 253 with cuts
1,254 nevertheless gives 17 signed monomials, eight positive and nine
negative, with gcd(D,S)=1. The full direct swap path gives 305 positive
terms and the same exclusion. The evidence reconstructs both expressions,
their signs and gcds, every phase equation, and the actual height.
The first negative ternary tail is at depth 11, within the height bound 13.
This rational stress test keeps local balance but has no integral return.

## Why all defects alone only restate the lattice question

Let C_j be all rotation numerators and
h=gcd(D,C_1-C_0,...,C_(r-1)-C_0). The phase identity is

    2^a_j*C_(j+1)=3*C_j+D.

The gcd g=gcd(D,C_0) divides every C_j, because 2 and 3 are units
modulo D; hence g divides h. Conversely, at a site with a_j=1,
reduction modulo h gives 2*C_0=3*C_0. Thus h divides C_0 and h=g.
Every nonterminal positive integer cycle has such a site, since all
exponents at least two would strictly decrease every phase above one.
Therefore demanding a proper gcd of all unrestricted rotation defects
is equivalent to the original unit-lattice exclusion. Only an independent
bound using the explicit local form would advance that exclusion.
