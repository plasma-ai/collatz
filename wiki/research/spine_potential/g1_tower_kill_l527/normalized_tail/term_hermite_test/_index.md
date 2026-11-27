---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test
desc: |
  A finite Hermite-basis test of root escape and height in a nonperiodic
  permutation-term lattice, preserving the exact tape and normalization.
tags: []
sources: []
created: 2026-10-26T13:30:00Z
updated: 2026-10-26T14:44:52Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/evidence/_index|evidence/]]: Exact reconstruction of the binary tape, term lattice and normalized
forward and reversed Hermite rows at orders three through seven.

***

This finite test asks whether triangular integer bases themselves supply
small representatives with a nonzero value or first derivative at every
integer. It concerns the following permutation-term family, distinct
from the three-phase aligned family and its dyadic padding. No cofinal
height estimate or integer-orbit exclusion is asserted.

Start with beta_0=1. At stage m append the first bit in {0,1} making
`det(beta_(1+i+j))_(i,j<m)` nonzero modulo three, then the first bit
making `det(2 beta_(2+i+j)-1)_(i,j<m)` nonzero modulo three. The
finite stages used below are reconstructed by the evidence. Set b_0=0,
`b_j=1-beta_j` for j>=1, and `d_j=4j+5+b_j`. Define

    S_0=T_0=E_0=0,
    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+1+d_(j+1),
    E_(j+1)=3^d_j E_j+2^T_j,
    L_j(X)=3^S_j X+E_j,
    Z_j=j(j-1)/2.

For n=3,...,7 take every permutation pi of {0,...,n-1} and the
integer polynomial

    P_pi=2^(sum_i Z_(i+pi(i))-n Z_(n-1)) product_i L_(i+pi(i)).

The exponent is nonnegative by discrete convexity. Duplicate multisets
of indices give identical generators and are removed. At the single
compatible odd dyadic bank rho, `v2(L_j(rho))=T_j`. Thus every term
has value valuation at least `V=n T_(n-1)`. Let J be the minimum,
over these permutations and a deleted factor, of

    sum_i Z_(i+pi(i))-n Z_(n-1)
      +sum_i T_(i+pi(i))-T_(r+pi(r)).

Every term's first derivative has valuation at least J. The evidence
computes this finite minimum directly and checks the balanced-cofactor
formula against it; it does not extrapolate a periodic Fourier formula.

Compute a Hermite basis in increasing coefficient order and a second
basis after reversing the columns. Divide each row by its full integer
content and remove its largest monomial factor. This preserves a value
or first-derivative conclusion at an odd integer bank after subtracting
the content's dyadic valuation; removing X uses that the bank is odd.
The residue tests are performed after these operations. A nonzero
constant reduction modulo three excludes every integer root. More
generally, a reduction with no repeated root in F_3 gives a nonzero
value or first derivative at every integer. A factor whose reduction
loses degree is not thereby proved squarefree over Q.

For all five tested orders, both bases have rank n+1. Every normalized
row passes the first-jet residue test. Nevertheless every increasing-order
row has negative `V-v2(content)-ceil(log2 norm)`; every reversed-order
row has negative `J-v2(content)-ceil(log2 norm)`. The evidence uses
integer bit length as a safe upper bound for the norm logarithm and
checks the negative margins against the exact power-of-two thresholds.
For n=6 some reversed rows have a positive value margin, so the test
does not claim that all such margins are negative.

The failure is specific: these two explicit triangular choices do not
produce a useful first-jet height margin at the tested orders. The
existence of better representatives in the same residue classes,
or a different growing family, remains open. All divisibility tests
use the one compatible bank; no finite tape is declared to have an
infinite positive-integer realizer. The test is a diagnostic of a
proposed construction, not a barrier theorem for L527 or for arbitrary
short-coset methods.
