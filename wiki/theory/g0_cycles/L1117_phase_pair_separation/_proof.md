---
name: theory/g0_cycles/L1117_phase_pair_separation/_proof
desc: "Common parity prefixes force integer phase differences to be large dyadic multiples, with explicit certificates and small counterexamples to the converse."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1117_phase_pair_separation/_proof

***

For the signed shortcut map, the affine formula for a word v of
length n and weight k is

\[
T^n(x)=\frac{m^k x+\rho(v)}{2^n},\qquad
\rho(v)=f\sum_{j:v_j=1}m^{\sum_{t>j}v_t}2^j.
\]

The periodic phase is \(x_i=\rho_i/D\). Its denominator is odd,
so its parities are defined modulo two and agree with the rotated
word. The rotation identity verifies this at every step. Primitive
rotations have distinct phases: equal phases would have equal entire
future parity sequences, contradicting primitivity.

Suppose rotations i,j agree for ell steps. On that shared prefix,
whose weight is s, their images differ by
\(m^s(x_i-x_j)/2^{\ell}\). If the orbit is integral, this is an
integer and m is odd. Thus \(x_i-x_j\) is a nonzero integer multiple
of \(2^{\ell}\), proving

\[
|\rho_i-\rho_j|\ge |D|2^{\ell}.
\]

For the maximal common prefix, the next parities differ. The quotient
has odd two-adic valuation zero, so in fact
\(v_2(\rho_i-\rho_j)=\ell\). This latter identity also holds for
nonintegral periodic rational phases; the real lower bound is the
extra integer condition. No density or independent-bit premise enters.

## Exact certificates in the seven-word test

Here \(D=1738366812781\). The following pairs use zero-based phases;
each displayed positive integer is strictly below D.

| Actual start defining w | i | j | ell | abs(rho_i-rho_j)/2^ell |
| ---: | ---: | ---: | ---: | ---: |
| 75870 | 14 | 36 | 9 | 263978088565 |
| 76664 | 14 | 17 | 8 | 142651329569 |
| 76746 | 7 | 23 | 6 | 667080506533 |
| 77112 | 16 | 35 | 6 | 293843083553 |
| 77193 | 27 | 41 | 7 | 539705972215 |
| 77621 | 10 | 11 | 10 | 49639359085 |
| 80595 | 37 | 38 | 10 | 113525281915 |

Their full sets of qualifying phase pairs have sizes 8,10,6,14,10,7,8.
The words themselves, not success logs, are reconstructed by the
evidence from the stated starts. These are sufficient finite
certificates, not a proof that every word has such a pair.

## Exact limits and controls

Among the retained seven primitive (8,5) necklaces, five have a pair.
The words 11110100 and 10111100 have minima 15/13 and 17/13. These
minima are checked over all 28 unordered phase pairs. Both words have
nonzero strict fixed-modulus auxiliary certificates retained with
L1113, so they are nonintegral. Thus the pair condition is not necessary
for nonintegrality, even in this small positive primitive cell.
All 99 retained primitive (13,8) necklaces pass the pair condition.

The minimum normalized differences on the literal controls are:

| Map and primitive cycle start | Minimum |
| --- | ---: |
| 3x-1 through 5 | 1 |
| 3x-1 through 17 | 1 |
| 5x+1 through 13 | 5 |
| 5x+1 through 17 | 1 |
| 3x+1 through -17 | 1 |
| 3x+1 through 1 | 1 |

None is excluded. Oddness of the multiplier and of unit forcing
provides the parity-prefix identities for every control. The argument
does not claim a universal real inequality that would contradict them.
