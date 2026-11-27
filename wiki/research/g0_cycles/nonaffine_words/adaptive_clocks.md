---
name: research/g0_cycles/nonaffine_words/adaptive_clocks
desc: "A source-dependent integer construction changes actual primitive periods, with an exact small-error limitation."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# research/g0_cycles/nonaffine_words/adaptive_clocks

This is a finite conditional supplier for the
[[research/g0_cycles/nonaffine_words/_index|ordinary descent sketch]], not
a coverage theorem. It changes both counts using actual source values
and checks every inverse row and emitted literal edge.

For an integer 3x+d source with gcd(d,6)=1, fix a/q with q a power of
three. At each source phase x and height 0<=h<=H, choose the nearest odd
integer y in the residue class q*2^h*y=a*x mod d, with ties resolved
towards the smaller value. Also allow shifts by 2|d|j, |j|<=R.
Set c=(q*2^h*y-a*x)/d, an integer. Its inverse is
x=(q*2^h*y-d*c)/a. Each candidate y itself must be periodic, positive,
and lie on a cycle with primitive period at most the source's original
period and maximum below its maximum. A transient into a target is not
accepted as a periodic image.

Intersect the periodic target cycles available at every source phase.
For a common target, a finite dynamic program couples phases in cyclic
order, with each source edge emitting zero or one target edge, and the
total clock equal to exactly one primitive target lap. This rejects
constant broadcast padded by many complete laps. The final check uses
every source inverse and every actual target edge; both cycles retain
forcing d. The source-only search and independent checks are in the
[[research/g0_cycles/nonaffine_words/evidence/_index|retained evidence]].

## Literal control successes

With a=7,q=9,H=8,R=2, the minus-17 source maps to the literal cycle
(5,7), of original period 7 to 2. The 5x+1 controls through 13 and 17
map to (1,3), of period 3 to 2. At forcing 5, both primitive (17,27)
sources through 347 and 187 map to (23,37,29), exponent word (1,2,2),
of actual primitive period 3. The emitted clock sums to 3, not 51.
This bypasses the least forcing-5 same-count cell by changing counts.
No exclusion of the changed-forcing cycles follows.

The least minus-5 and least multiplier-five cycles have no smaller
positive output in the prescribed search; negative controls fail its
positivity condition. At forcing 13 through 131, increasing R to 16
gives seven common periodic targets at all phases but no ordered one-lap
coupling. Common targets alone are not the required integer map.

## Full cancellation on the rational source

Scale the source word (1^12,2,3,7) by d=2428309=13*186793.
If gcd(a,d)=1 and every source phase is coprime to d, the residue equation
forces every y coprime to d. Thus a=7 cannot remove the factor p=186793,
regardless of H or R.

There is no p-retaining target with smaller period than 15 and maximum
below the scaled source maximum M=2188171493. Indeed,
3M+d=6566942788<2^33 implies each target exponent is at most 32. The
prime p has ord_p(2)=46698 and 2^24=3^15 modulo p. For target counts
(k,a') with k<15, conductor divisibility forces
46698 to divide |15a'-24k|<=456k<46698. Hence 15a'=24k. The only
possible smaller periods are 5 and 10, with conductors 13 and 6487,
neither divisible by p. The prime and order tests are reproduced exactly.
This does not forbid same-period maximum descent.

Changing a to 186793 and q to 3^12 repairs this concrete obstruction.
At H=10,R=16 the one-lap construction reaches exponent word (1,2,1,2,2)
and scaled integer phases

    59586967, 90594605, 68553031, 104043701, 78639853.

Their common factor with d is exactly 186793. The normalized target
denominator is 13, maximum 557/13, and primitive period 5. Every source
phase is reconstructed by its integer state row. This is actual full
conductor cancellation outside the bounded-pair operation. Selecting a
factor of a changed forcing is not an ordinary unit-source coverage proof.

## Quantitative ordinary obstruction

The nearest odd representative is within |d| of its ideal image; the
allowed shifts give error at most |d|(1+2R). For positive d write
y=alpha*2^(-h)*x+d*epsilon, with alpha=a/q in (0,1] and
|epsilon|<=B=1+2R.
[[theory/g0_cycles/L2785_small_error_clock_rigidity/_index|L2785 proves that erasing an edge requires y/d<=7B+alpha]],
and that a target edge between values at least d(3B+1) must use
f=e+h_next-h. Every nontrivial ordinary target has minimum at least 39.
For R<=2, no edge can be erased, and a one-lap coupling preserves both
counts. The successful changed-forcing controls have sufficiently small
normalized target values to escape this bound.

The tested large-error construction remains available, as does same-count
maximum descent. To prove an ordinary period decrease, it must cross
the quantitative carry-error threshold and still force a complete positive
integer target with literal clocks. Neither integer candidate rows nor
agreement of cycle sets proves that global selector.
