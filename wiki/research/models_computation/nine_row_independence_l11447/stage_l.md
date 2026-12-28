---
name: research/models_computation/nine_row_independence_l11447/stage_l
title: Rotation averages on exceptional grids
desc: "Uniform large-prime bounds and restrictions on the remaining exceptional grids."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Rotation averages on exceptional grids

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Proposed computer-assisted restrictions for [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. This note assumes the reductions and bounds in C–K. It has local arithmetic checks and no independent mathematical review or Lean verification.

## Result

Take the binary-tape matrix of I, prime p > 3, and multiplicative order R of 8/9 modulo p greater than 2n. Use exactly the large cutoff of K §1. A failure of independence for nine selected rows must be exceptional. K gives R ≡ 4 mod 8, and J leaves (m,f) in {(4,1),(4,3),(12,1)}.

Write z_i = a_i/D for the nine increasing rational grid points of J. A gap means the positive difference of two points. Call its reduced denominator N small-prime supported if every prime dividing N is at most 23. Define

    d = lcm(8, m, all small-prime supported gap denominators).

Then d divides D. **All three remaining cases require the following.**

* At least six of the 36 pairs have small-prime supported denominators. In particular there is a triple with all three denominators of this kind.
* At least three distinct primes from {3,5,7,11,13,17,19,23} divide d.
* **d > 10,080.** In particular this bound holds for D and its part made of prime powers up to the prime 23. Exponents can be arbitrarily large.
* A gap must be on the appropriate list in gapsL.txt. This condition applies in addition to K's 21-denominator condition. The two witnesses may be different.

The integer 10,080 is a verification limit. There is no assertion of sharpness or of an example just above it. The statements concern the auxiliary grid denominator, not the matrix dimension n. No parameter pair has yet been eliminated entirely.

## 1. What may be averaged

Use the character side σ supplied by G §2. We use k ≡ s mod 8 with s = 1 for the positive side or 3 for the negative side. Require gcd(k,m) = 1. These rotations are available even if k is a nonunit modulo D. This is why it matters that we are in an exceptional orbit. We may choose k modulo any common multiple of the moduli involved and reduce it modulo D.

For x the distance of a rotated gap to the nearest integer use

    C(0) = 28,
    C(x) = min(15, E(x)) for x > 0,

with E from J §2 and K §1, evaluated at index floor(80000x) in millionths. At positive x in the first cell the cap is 15. For every allowed k, singularity requires

    Σ_{i<j} C(‖k(z_i−z_j)‖) ≥ 28.                                      (1)

If some pair collides, its cost alone gives the inequality. Otherwise the signed window proof of K applies unchanged. Its use of units was to ensure nonzero gaps. The proof needs periodic carriers, the given log increments and the positive gap condition. A carrier need not have full order D.

Consequently one distribution on allowed k that gives **each** pair a mean below 7/9 contradicts (1). We must use the same distribution for all pairs of the configuration. All rotation choices below meet this requirement.

## 2. Uniform shifts and removal of large primes

For a uniformly shifted t-point lattice, write its points as (i+y)/t for i = 0,…,t−1, with arbitrary fixed y reduced by reflection to [0,1/2]. The following upper bounds include rounding up to millionths.

| t | Hypothesis | Upper mean |
|---|---|---:|
| 25–154 | No collision | 0.773740 |
| 29–154 | No collision | 0.715131 |
| 62–154 | Collision allowed | 0.777115 |

For the first two lines extend the nonzero envelope by 15 at zero. Divide y into intervals [j/1000,(j+1)/1000]. Bound each term using the smaller endpoint distance to zero modulo one. For the third line add 13 to the sum on the interval containing zero. tailsL.py performs these comparisons. For t ≥ 155 the integral bound 0.595 from K and centered-arc discrepancy at most 1/t give an upper bound 0.595 + 15/t, or 0.595 + 28/t with a collision allowed.

Choose the residues of k at every prime ≥ 29 independently and uniformly among units at the necessary prime power. Fix all the other residues, including the entire choice at small primes. If a gap has such a prime factor P in its denominator, varying just this component gives the primitive residues on a translate of a t-point lattice with t the exact power of P in N. This follows by CRT and invertibility of the reduced numerator. Higher powers in the ambient modulus have equal lift counts. No actual residue gives a collision, since k is a unit at P. Enlarge to the full lattice with the 15 extension and pay at most P/(P−1) ≤ 29/28. By the second line and the large-t bound this gives **less than 0.741**. This works even after all other residues are fixed.

Thus only the small-prime supported gap denominators need explicit rotation control. The argument for a gap with more than one large prime needs just one of its large primes.

## 3. Why there must be six such pairs

Let r count the pairs whose N is small-prime supported. Suppose r ≤ 5. Fix the small-prime components of k and average over the large ones. By (1) the sum over the r remaining pairs must be at least

    28 − (36−r) · 0.741 ≤ 5.029.

Clipping each of the r terms to 5.029 preserves this lower bound for every small-prime rotation. Now average these components uniformly over units with the chosen side. As in K §4 the mean for a gap is ordinary primitive if 8 does not divide N. Otherwise it is restricted to a single character side. Using just one residue s modulo 8 gives the same mean as using ±s by sign symmetry.

The clipped mean is below 0.910 on every such orbit. Indeed, at φ(N)/2^ω(N) ≥ 40 the integral plus discrepancy is at most 0.595 + 2 · 5.029/40. Six distinct primes already give ratio at least 90. With five or fewer primes the exceptions have N < 40 · 32 · 2310/480 < 6200. The 572 exceptional means checked in clusterL.py have maximum upper bound 0.909254 at order 72. Here φ is Euler's totient and ω counts distinct prime factors.

For r ≤ 5, (36−r) · 0.741 + r · 0.910 < 28. This contradicts the clipped lower bound. Finally, having difference with a small-prime supported denominator is an equivalence relation, by closure of those rationals under addition and subtraction. Without a triple there could be at most four pairs among nine points.

## 4. Rotation distributions that work for unbounded powers

Set M = 4 for m = 4 and M = 12 for m = 12. We use the width 1/(2M) from J. For (4,3) the width can be reduced to 1/24, so the proof with width 1/8 applies as well. Here M is merely a width parameter, separate from the state count in earlier notes.

Suppose at most two of the eight listed odd primes divide d. For M = 4 choose any two listed primes i,j covering them, padding if needed. Set

    B = 64 · b(i) · b(j),     b(3)=9, b(5)=25, b(p)=p otherwise.

For M = 12, one prime is necessarily 3 because m divides d. Choose j from the other seven to cover any other prime and set B = 288j. The two choices of s give 56 and 14 distributions respectively.

Use the integer weights in law-B-M-s.txt, in order k = s, s+8,…,B−1 with the last term understood as the last such residue below B. Normalize by the sum. Every positive weight satisfies gcd(k,m)=1. Choose uniform lifts at small prime powers beyond B. If necessary use the lcm of B, D and the other required moduli. Independently choose the large-prime components as in §2.

For a small-prime supported gap h let t be the denominator of Bh in lowest terms. Write h = j/(Bt), gcd(j,t) = 1 and 1 ≤ j ≤ Bt/(2M). All primes of t divide B under the current assumption. Conditional on k ≡ a mod B the rotation values are uniform on

    (aj/B + i)/t mod 1,      i = 0,…,t−1.

Indeed adding B to k adds j/t to the phase and all these lifts are available. Denote the conditional mean by F_t(aj mod B). The weighted mean over a is the score tested by LiftCheck.cs.

* For t ≥ 62 the unrestricted shift bound of §2 suffices.
* For 25 ≤ t ≤ 61 the no-collision bound suffices unless the exact power of 2 in B divides j. This follows because every a is odd and a collision requires B to divide aj.
* For the remaining j one can identify residues modulo B up to sign since the entire folded mean is invariant under these identifications. The checker still goes through the original width and gcd tests before deduplicating.

All **2,020,848** tested representatives over the 70 laws had upper mean at most **0.777489**, below 7/9. The proof uses only the supplied weights and integer verification. The weights were found by starting near uniform and repeatedly decreasing the relative mass of residues with high cost on an offending gap. The numerical search is unnecessary for replay.

This rules out the supposition on d at all exponents, even when D has other prime factors.

### A second list of mandatory gaps

Apply just the laws B = 14400 for M = 4 and B = 1440 for M = 12, without assuming a restriction on d. Take uniform lifts at all other small primes, allowing nonunits there. The large-prime rule stays the same. A violating gap must now have some prime outside {2,3,5} in t and t ≤ 61. Removing the factors 2,3,5 from t leaves one of 7,11,13,17,19,23,49. Two different primes from this list have product at least 77. A prime ≥ 29 was already treated separately.

LiftCheck.cs records every fraction passing the width test with rounded mean at least 7/9 in this remaining range. For this list it keeps distinct fractions even when the folded score is identical. The file gapsL.txt has columns M, s, reduced numerator, reduced denominator, upper mean in millionths, t.

| M | s = 1 | s = 3 |
|---|---:|---:|
| 4 | 59 | 62 |
| 12 | 21 | 22 |

At least one gap from the relevant column and row is necessary. Its denominator divides D. For (4,3) also apply the narrower width and the fact that 3 does not divide D. These are candidate fractions, not realizations of a singular configuration.

## 5. Finite check on d

K's necessary gap has denominator from the 21-entry list, hence is small-prime supported and its denominator divides d. Enumerate multiples of 8 through 10,080 divisible by at least three listed odd primes and at least one K entry. There are 76 candidates. Allowing any extraneous large factors in this enumeration only enlarges the list.

For each d test M = 4 and, when 3 divides d, M = 12. For each side use a separate law on k modulo d. Every small-prime supported gap is j/d for 1 ≤ j ≤ d/(2M), so the direct check needs no t extension. As always choose independent large-prime units for the other gaps. All 278 vectors passed at a maximum rounded mean of **0.777438**. Thus d > 10,080.

FiniteL.cs reads little-endian signed 32-bit weights in finiteL.bin, ordered by increasing candidate d, then M = 4,12 as applicable, then s = 1,3. Each vector contains d/8 entries. The optional generation mode uses floating-point projections and overwrites the binary, so the replay uses only the read mode. The integer checks do not rely on floating-point optimality.

## 6. Reproduction and limits

Use the retained programs and inputs under this page's evidence folder. With Python 3.10+ and PowerShell 7, use a fresh process and leave Python assertions enabled.

    pwsh -NoProfile -File ./runL.ps1

The runner rebuilds capsL.bin using the K envelope, verifies both sets of weights, regenerates the gap list and runs the Python audit. In LiftCheck.cs the weight sum is at most 1,000,100,000. Each folded sum is below 61 · 28,000,000 + 1 and the weighted total with upward rounding fits signed 64-bit arithmetic. The width, sign, support and weight sum checks are part of replay. A fresh LiftCheck run prints M, B, s, representative count, maximum upper mean, t and j at a maximum. A fresh FiniteL run prints d, M, s and the maximum. All costs in those transcripts are in millionths.

The Python audit checks every reported maximum for the 70 infinite families by explicitly lifting residues, checks all 164 listed gaps, regenerates the finite candidate set and spot-checks the finite scores. It does not repeat the full searches independently. The contents of K are retained unchanged. The earlier mathematical reductions and the large cutoff have not been independently verified here.

For the next step, the three-point group from §3 and the gap witnesses in K and L need to be imposed simultaneously. No argument places all witnesses in the same group yet. The remaining denominator set is infinite. This work does not settle nine-row independence in general, L11447 or Collatz.
