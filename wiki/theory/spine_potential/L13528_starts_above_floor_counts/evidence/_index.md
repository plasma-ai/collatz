---
name: theory/spine_potential/L13528_starts_above_floor_counts/evidence
desc: |
  Exact checks for the counts of odd starts above a floor: the constants
  in ball arithmetic and in integers, the entropy bound for words with
  many odd parities, the bound per target and clock on every odd start
  of 10 to 16 bits, the largest counts per target and per orbit on four
  whole shells, and the block inequalities on large starts. The
  exponents of the claim are asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-01T14:53:05Z
updated: 2026-12-01T15:10:33Z
---

# theory/spine_potential/L13528_starts_above_floor_counts/evidence

[[theory/spine_potential/L13528_starts_above_floor_counts/_index|..]]

[[theory/spine_potential/L13528_starts_above_floor_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13528_starts_above_floor_counts/evidence/main.py

Exit status 0 means every check passed. The constants are computed in
ball arithmetic at 200 bits; everything else is exact, in integers. The
run takes about half a minute. With `--quick` the bound per target is
checked to 14 bits, the maxima at 18 bits only, and the blocks on ten
starts of 512 bits.

1. **The constants.** `I = 1 - H_2(3/5) = 0.0290494055...`, with
   `2^55 3^24 > 5^40` for `I > 1/40`; `c = 1 - (3/5) log2 3`, with
   `3^5 < 2^8` for `c > 1/25`; the two constants of the enclosure,
   `e^(1/3) < 3/2` and `1 + 1/(3 ln 2) < 2`; the least block length
   194 at which `3q/5 <= (31/2)(c q - 2)`; and the constants 6300 and
   6700 of clauses (d) and (e).
2. **The entropy bound.** For every word length `q <= 1000` divisible
   by 5, the words with at least `3q/5` ones number at most
   `2^(q H_2(3/5))`, as an inequality between integers. On the whole
   shells of 8 to 14 bits, the integers whose first `h - 2` parities
   have more than `3(h - 2)/5` odd ones number exactly twice the words
   of that kind.
3. **Clause (a).** On every odd start of 10 to 16 bits, at the floors
   `2^(H // 4)`, `2^(H // 2)` and `2^(3H // 4)`: for every target and
   every clock `p <= M`, at most `2 + 2^(H-1) p / M` starts. On the
   shells of 10 to 12 bits, the two sides of the enclosure,
   `3^p x <= 2^s y_p` and `2^s y_p (3M)^p <= 3^p x (3M + 1)^p`.
4. **The maxima on whole shells**, at the floor `2^(H // 2)`. A is the
   largest number of starts that reach one odd w within 3H odd steps
   with every odd term through arrival at least M. C is the largest
   number of starts that meet one orbit at an odd term before any of
   their odd terms is below M; a start meets an orbit in this way
   exactly when its last odd term above the floor lies on the orbit, so
   C is the largest total, over orbits, of the starts whose last high
   term the orbit carries. The run finds
   `(A, w) = (1419, 7381), (4106, 3797), (8106, 3797), (7899, 3349)`
   and `C = 2008, 6156, 12464, 16064`, on the orbits whose first such
   term is 2693, 1193, 1193 and 4997, at 18, 20, 21 and 22 bits. These
   are the figures of the reading recorded on the card, found again by
   another program. Every start of these shells has an odd term below
   the floor among its first 16H, so clause (d) counts no start there.
5. **The blocks of clause (d).** On 70 pseudo-random odd starts of
   512, 1024 and 2048 bits, at the floor `2^(H // 2)`: on each block
   with at most `3q/5` odd parities and no odd term below the floor,
   the new head has dropped by more than `q/25 - 2` bits and the odd
   steps used are at most `31/2` times the drop; the first odd term
   below the floor comes after at most `(31/2) H` odd steps and is the
   one that plain iteration finds, at the same clock.

**What the run cannot show.** Clauses (b) to (e) are asymptotic.
Clause (c) rests on section 1 of the proof of L13523 and is not
tested. The bounds of (d) and (e) exceed the number of starts at every
size a program reaches, so check 4 measures the counts and does not
test the bounds; the function `maxima` of the program, called at 24 and
26 bits, takes about three minutes and is not part of the run.
