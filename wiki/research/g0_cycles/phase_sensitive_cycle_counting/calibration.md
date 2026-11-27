---
name: research/g0_cycles/phase_sensitive_cycle_counting/calibration
desc: "One- and two-block calibration preserves the qualified Rhin input and distinguishes cycle exclusion from a stronger class-collision estimate."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/calibration

***

The [phase-sensitive argument](./_index.md) must recover the known one-
and two-block cases without mistaking their exclusion for a uniform
collision theorem. A block is a nonempty odd run followed by a nonempty
even run. Write \(H=N-K\), \(D=2^N-3^K>0\).

## The class certificate

For the two-block word
\(w_z=1^a0^z1^b0^{H-z}\), \(a+b=K\), direct composition gives

\[
\rho_z=3^b(3^a-2^a)+2^{a+z}(3^b-2^b).             \tag{TB}
\]

If \(\alpha_i(z)\) counts the first \(i\) odd positions, two rotations
collide exactly when

\[
D\mid
3^{\alpha_i(z)}2^{N-i}\rho_z
-3^{\alpha_j(z')}2^{N-j}\rho_{z'}.                \tag{TC}
\]

For \(a=b\), the choices \(z,H-z\) give the same necklace, and
\(z=H/2\) gives an excluded square. For \(a\ne b\), a fixed ordered
odd-run pair supplies one necklace for each \(1\le z<H\).

Let \(F_\lambda\) be all indexed primitive words with a fixed cyclic
odd-run composition \(\lambda\), and let \(h_\lambda(r)\) be its
numerator multiplicities modulo \(D\). The proposed class criterion is

\[
\sum_r h_\lambda(r)(h_\lambda(r)-1)<N(N-1).        \tag{CCC}
\]

[[theory/g0_cycles/L1146_rotation_collision_geometry/_index|Rotation
multiplicity proves that CCC is sufficient]] to exclude an integer
necklace in the class. A uniform CCC is open. No strict logical
separation from L526 is proved.

For one block, \(D\mid\rho\) is equivalent to \(D\mid2^H-1\).
There is one necklace in each cell, so the collision certificate is
exactly its integer nonclosure. For two blocks, the phase calculation
on the finite remainder below gives 109 nonempty primitive classes,
all satisfying CCC. The largest ratios include

| Cell | Odd-run composition | Ordered collisions | \(N(N-1)\) |
| --- | --- | ---: | ---: |
| (8,5) | (1,4) | 16 | 56 |
| (10,6) | (2,4) | 22 | 90 |
| (8,5) | (2,3) | 12 | 56 |

## Qualified tail and finite remainder

The [integer-root calibration](../integer_root_arithmetic/calibration.md)
derives the necessary bound on an agreement containing \(a\) odd steps:

\[
a\ln3<K\ln(3/2)+\ln(720/\ln2)+\frac{133}{10}\ln K. \tag{RF}
\]

Its input is exactly
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]] \(\lvert\log_2 3-p/q\rvert>1/(360q^{143/10})\).
L328 has its recorded derivation warrant; the underlying published
Rhin proposition remains claims checked, proof unverified. That
qualification is inherited here. No unrefereed revision or uncorrected
small-block assertion is used as a premise.

A longest odd run gives \(a\ge K-1\) for one block and
\(a\ge\lceil K/2\rceil-1\) for two. Writing \(b=K-a\), a sufficient
integer comparison contradicting RF is

\[
2^{10K}69^{10}>72000^{10}3^{10b}K^{133}.
\]

The one-block comparison starts at \((K,b)=(100,1)\) and propagates
by the integer ratio test. The two-block comparisons start at
\((655,328)\) and \((656,329)\) and propagate separately by parity.
The linked calibration supplies the full derivation; the evidence
recomputes these exact comparisons, not rounded logarithmic thresholds.

Below those tails, the sharper numerator and separation inequality
leaves three one-block cells, \((2,1),(5,3),(8,5)\), and 25 two-block
cells. The three one-block words and 1596 ordered two-block words
have only the integral words \(10\) and \(1010\), respectively.
After removing repetitions, the 109 two-block classes above give
the collision calibration on that remainder.

RF is necessary for an integer cycle. It does **not** bound collisions
among nonintegral necklaces in a discarded cell. Therefore its tail
does not prove CCC for all two-block cells. The known small-block cycle
exclusions are recovered, subject to the source qualification, but
the stronger class-collision tail remains open.

For arbitrary block count, the elementary lower bound is only
\(a\ge\lceil K/m\rceil-1\). Extending this into a ladder of fixed-\(m\)
estimates supplies no uniform mechanism.

## Scope and controls

Small-forcing cycles can create many nonzero-residue collisions, but
the attempted bounded functional-graph search did not furnish a
counterexample to CCC. Such a search only covers cycles contained in
its state box; it cannot certify all cycles of a forcing value.
The denominator/coset formula in L1146 specifies the further structure
needed before drawing a class conclusion.

The [signed controls](forcing_and_carries.md) remain present.
For \(3x-1\), repeated-factor transport is unchanged while the conductor
sign and height window change. For \(5x+1\), both amplification and
logarithmic input change; L328 is not a theorem about \(\log_2 5\).
