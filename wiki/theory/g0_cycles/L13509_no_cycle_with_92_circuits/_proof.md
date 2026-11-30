---
name: theory/g0_cycles/L13509_no_cycle_with_92_circuits/_proof
desc: |
  Proof that, on two published statements, no positive cycle of the
  shortcut map has exactly 92 circuits: four elementary facts, a lemma
  on two consecutive runs proved by an exhaustive finite test, a ceiling
  on the number of odd elements from five uses of the lemma, and the
  comparison with a published floor.
tags: []
sources: []
created: 2026-11-30T18:57:34Z
updated: 2026-11-30T19:14:07Z
---

# theory/g0_cycles/L13509_no_cycle_with_92_circuits/_proof

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|..]]

This page proves the three clauses of
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509]].
Sections 1 to 3 use no other claim and no published result. Section 4
adds two published statements, taken as printed.

## 1. Conventions and four facts

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers. A **maximal odd run** of an orbit is a maximal block of
consecutive odd terms, and a **circuit** is such a run with the even
terms after it. The **bit height** is `h(x) = log2(x + 1)`. Four facts,
with their proofs:

- **(F1)** For odd z, the maximal odd run beginning at z has exactly
  `d = v2(z + 1)` terms. With `z + 1 = 2^d a`, a odd, induction on s
  gives `T^s(z) + 1 = 3^s 2^(d-s) a` for `0 <= s <= d`, odd before
  `s = d` and even at `s = d`. Call d the **depth** of z.
- **(F2)** In `y = x + 1` an odd step is `y -> 3y/2` and an even step
  `y -> (y + 1)/2 <= y`. So an odd step adds `log2(3/2)` to the bit
  height and an even step does not increase it.
- **(F3)** `2^d <= z + 1`, so the depth of z is at most `h(z)`.
- **(F4)** If `z, z'` start consecutive maximal odd runs of one orbit,
  then by (F1) to (F3), `h(z') <= h(z) + log2(3/2) d <= (log2 3) h(z)`.

## 2. Two runs (clause (a))

**Lemma.** Let `(h, b)` be one of the five pairs `(100, 124)`,
`(173, 197)`, `(289, 313)`, `(473, 497)`, `(764, 788)`. For every odd
positive integer z with `z + 1 <= 2^h`, the maximal odd run beginning at
z and the next maximal odd run of its orbit have at most b odd terms
together.

*Proof.* Write `z + 1 = 2^d u` with u odd, so `1 <= d <= h` and
`u <= 2^(h-d)`. By (F1) the run has d terms and its exit is
`3^d u - 1`. Let `g = v2(3^d u - 1)`; then `g >= 1`, the next run
starts at `z' = (3^d u - 1)/2^g`, and `2^g <= 3^d u - 1 < 2^(h+d)`, so
`g < h + d`. Let e be the depth of `z'`, so that `2^e` divides
`z' + 1 = (3^d u + 2^g - 1)/2^g`. Suppose `d + e > b`. Then
`e >= b + 1 - d >= 1`, and `2^(g + b + 1 - d)` divides
`3^d u + 2^g - 1`: u lies in the residue class of

    (1 - 2^g) 3^(-d)    modulo 2^(g + b + 1 - d).

The members of this class are odd, so its least nonnegative member is
positive, and u is at least that member. So the lemma holds for
`(h, b)` once, for every `1 <= d <= h` and `1 <= g <= h + d`, the least
nonnegative member of the class exceeds `2^(h-d)`. This is a finite
statement, and the [evidence](evidence/_index.md) checks it for every
pair `(d, g)`: 15050, 44980, 125426, 335830 and 875926 pairs for the
five `(h, b)`, with no exception. It also compares the test with direct
iteration over every odd z with `z + 1 <= 2^14`. ∎

The exhaustive test is the proof of the lemma. No shorter argument is
given.

## 3. The ceiling (clause (b))

Let a positive cycle have exactly 92 circuits in one least period, and
let `x_min` be its least element, with `x_min + 1 <= 2^100`.

The least element starts a circuit. It is odd, since half of an even
element is smaller. Its predecessor p in the cycle is even: an odd p
would give `x_min = (3p + 1)/2 > p`. So `x_min` begins a maximal odd
run. Let the circuit starts be `z_0 = x_min, z_1, ..., z_91` in the
order of the cycle, with depths `d_i`. The number of odd elements is
`K = d_0 + ... + d_91`.

Since `3^200 < 2^317`, `log2 3 < 317/200` and `log2(3/2) < 117/200`.
By the Lemma with `h = 100`, `d_0 + d_1 <= 124`. By (F2),
`h(z_2) <= h(z_0) + log2(3/2) (d_0 + d_1) < 100 + (117/200) 124 < 173`,
so `z_2 + 1 < 2^173`, and the Lemma applies again with `h = 173`. Each
cutoff below is the one before plus `(117/200) b`, rounded up:

| Circuits | Start: `z + 1 <=` | Odd elements at most | Next start: `z + 1 <=` |
| --- | --- | --- | --- |
| 0 and 1 | `2^100` | 124 | `2^173` |
| 2 and 3 | `2^173` | 197 | `2^289` |
| 4 and 5 | `2^289` | 313 | `2^473` |
| 6 and 7 | `2^473` | 497 | `2^764` |
| 8 and 9 | `2^764` | 788 | `2^1225` |

So the first ten circuits have at most
`124 + 197 + 313 + 497 + 788 = 1919` odd elements, and
`h(z_10) <= 1225`. For `10 <= i <= 91`, (F3) and (F4) give
`d_i <= h(z_i) <= 1225 (317/200)^(i-10)`. Hence

    K <= 1919 + 1225 sum_(j=0)^(81) (317/200)^j < 52890793184393570555,

an exact rational comparison. The right side is below
`5.29 * 10^19`. ∎

## 4. The two published statements and the conclusion (clause (c))

Both sources count the local minima of a cycle, which are its circuit
starts, and both speak of nontrivial cycles. The cycle through 1 has
one circuit, so a cycle with 92 circuits is nontrivial.

- **(P1)**
  [[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons and de Weger, Theorem 3]],
  in its range `91 <= m <= 515619` (version 1.44): the least element of
  a nontrivial cycle with m circuits satisfies
  `x_min < 5.1825 * 10^7 m^2 (log2 3)^m`.
- **(P2)**
  [[../library/hercher_2023_no_mcycles_91/_index|Hercher, Corollary 24]],
  Table 1, first row (arXiv version 3): a nontrivial cycle with at most
  98 circuits has at least `7.76 * 10^19` odd elements.

Let a positive cycle have exactly 92 circuits. It is nontrivial. By
(P1) and `log2 3 < 317/200`,

    x_min + 1 < 5.1825 * 10^7 * 92^2 * (317/200)^92 + 1 < 2^100,

an exact rational comparison. So clause (b) applies, and
`K < 5.29 * 10^19`. By (P2), `K >= 7.76 * 10^19`. The two contradict.
So, on (P1) and (P2), no positive cycle has exactly 92 circuits. ∎

## 5. What the proof uses and what it does not give

- **It uses integrality through (F1) and the Lemma.** The Lemma is a
  statement about odd integers u in a residue class, and it is where a
  rational cycle would escape.
- **The ceiling is not the published one.** The published ceiling at
  `m = 92`, `K < 1.4784 m (log2 3)^m`, is above `3.4 * 10^20`, and it
  does not contradict (P2). The ceiling of clause (b) comes from the
  five finite checks.
- **The chain of section 3 does not reach 93 circuits.** It uses the
  Lemma five times. With one circuit more, its last sum alone is above
  `8.3 * 10^19`, which is more than the floor of (P2). A further use of
  the Lemma, at a cutoff near `2^1240`, would replace one factor
  `(log2 3)^2` of that sum by about `log2 3`; the Lemma is stated and
  tested here for the five cutoffs of the table only.
- **The two published statements are taken as printed.** (P2) rests on
  a computation that its paper reports and the corpus has not rerun.
  The library's card records that the journal's version of record
  differs from the arXiv text in the intermediate rows of Table 1; that
  version is not held, and its first row was not read.
