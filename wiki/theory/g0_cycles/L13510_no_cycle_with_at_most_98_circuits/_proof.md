---
name: theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_proof
desc: |
  Proof that, on published statements, no positive cycle of the
  shortcut map has 92 to 98 circuits, and none has at most 98: four
  elementary facts, the lemma on two consecutive runs proved by an
  exhaustive finite test at eleven cutoffs, one chain of cutoffs that
  gives a ceiling on the odd elements for each circuit count, and the
  comparison with a published floor.
tags: []
sources: []
created: 2026-11-30T19:34:02Z
updated: 2026-11-30T19:34:02Z
---

# theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_proof

[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|..]]

This page proves the four clauses of
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510]].
Sections 1 to 3 use no other claim and no published result. Section 4
adds published statements, taken as printed. The argument is that of
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509]],
with a longer chain; the page is written to be read alone.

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

The **chain of cutoffs** is `h_0 = 104` and
`h_(i+1) = h_i + ceil(117 (h_i + 24) / 200)`:

    104, 179, 298, 487, 786, 1260, 2012, 3204, 5093, 8087, 12832, 20353.

**Lemma.** Let h be one of the first eleven cutoffs, 104 to 12832, and
`b = h + 24`. For every odd positive integer z with `z + 1 <= 2^h`, the
maximal odd run beginning at z and the next maximal odd run of its
orbit have at most b odd terms together.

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
positive, and u is at least that member. So the lemma holds at the
cutoff h once, for every `1 <= d <= h` and `1 <= g <= h + d`, the least
nonnegative member of the class exceeds `2^(h-d)`. This is a finite
statement, with `h^2 + h (h + 1)/2` pairs `(d, g)`. The
[evidence](evidence/_index.md) checks every pair at each of the eleven
cutoffs, 246996752 pairs at the largest, with no exception. It also
compares the test with direct iteration over every odd z with
`z + 1 <= 2^14`. ∎

The exhaustive test is the proof of the lemma. No shorter argument is
given.

## 3. The ceilings (clause (b))

Let `92 <= m <= 98`, and let a positive cycle have exactly m circuits
in one least period, with least element `x_min` and
`x_min + 1 <= 2^104`. Put `n = m - 87`, so `5 <= n <= 11`.

The least element starts a circuit. It is odd, since half of an even
element is smaller. Its predecessor p in the cycle is even: an odd p
would give `x_min = (3p + 1)/2 > p`. So `x_min` begins a maximal odd
run. Let the circuit starts be `z_0 = x_min, z_1, ..., z_(m-1)` in the
order of the cycle, with depths `d_i`. The number of odd elements is
`K = d_0 + ... + d_(m-1)`.

Since `3^200 < 2^317`, `log2 3 < 317/200` and `log2(3/2) < 117/200`.
We show by induction that `z_(2i) + 1 <= 2^(h_i)` for `0 <= i <= n`.
It holds at `i = 0`. If it holds at `i < n`, the Lemma at the cutoff
`h_i` gives `d_(2i) + d_(2i+1) <= h_i + 24`, and by (F2)

    h(z_(2i+2)) <= h(z_(2i)) + log2(3/2) (d_(2i) + d_(2i+1))
                <= h_i + (117/200) (h_i + 24) <= h_(i+1).

So the first 2n circuits have at most
`B_n = sum_(i<n) (h_i + 24)` odd elements, and `h(z_(2n)) <= h_n`. For
`2n <= i < m`, (F3) and (F4) give
`d_i <= h(z_i) <= h_n (317/200)^(i-2n)`. Hence

    K <= B_n + h_n sum_(j=0)^(m-2n-1) (317/200)^j.

The right side is an exact rational. For each m the table gives n, the
two terms, and the least integer above the right side:

| m | n | `B_n` | `h_n` | K is below |
| --- | --- | --- | --- | --- |
| 92 | 5 | 1974 | 1260 | 54401958703947672571 |
| 93 | 6 | 3258 | 2012 | 54807841826820247966 |
| 94 | 7 | 5294 | 3204 | 55065294420584403510 |
| 95 | 8 | 8522 | 5093 | 55224255265310390220 |
| 96 | 9 | 13639 | 8087 | 55324101346570833067 |
| 97 | 10 | 21750 | 12832 | 55384980800607036485 |
| 98 | 11 | 34606 | 20353 | 55423867098556596166 |

Every entry of the last column is below `5.55 * 10^19`. ∎

The Lemma is used at the cutoffs `h_0, ..., h_(n-1)` only. So m
circuits need the Lemma at the first `m - 87` cutoffs: 92 circuits at
104 to 786, and 98 circuits at all eleven.

## 4. The published statements and the conclusion (clauses (c) and (d))

All three sources count the local minima of a cycle, which are its
circuit starts, and speak of nontrivial cycles. The cycle through 1
has one circuit.

- **(P1)**
  [[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons and de Weger, Theorem 3]],
  in its range `91 <= m <= 515619` (version 1.44): the least element of
  a nontrivial cycle with m circuits satisfies
  `x_min < 5.1825 * 10^7 m^2 (log2 3)^m`.
- **(P2)**
  [[../library/hercher_2023_no_mcycles_91/_index|Hercher, Corollary 24]],
  Table 1, first row (arXiv version 3): a nontrivial cycle with at most
  98 circuits has at least `7.76 * 10^19` odd elements.
- **(P3)**
  [[../library/hercher_2023_no_mcycles_91/_index|Hercher, Theorem 23]]:
  there is no nontrivial cycle with at most 91 circuits.

**Clause (c).** Let `92 <= m <= 98` and let a positive cycle have
exactly m circuits. It is nontrivial. By (P1) and `log2 3 < 317/200`,

    x_min + 1 < 5.1825 * 10^7 m^2 (317/200)^m + 1 < 2^104,

an exact rational comparison at each m. So clause (b) applies, and
`K < 5.55 * 10^19`. By (P2), `K >= 7.76 * 10^19`. The two contradict.
So, on (P1) and (P2), no positive cycle has exactly m circuits. ∎

**Clause (d).** By (P3) a nontrivial positive cycle has at least 92
circuits, and by clause (c) it does not have 92 to 98. ∎

## 5. What the proof uses and what it does not give

- **It uses integrality through (F1) and the Lemma.** The Lemma is a
  statement about odd integers u in a residue class, and it is where a
  rational cycle would escape.
- **Every cutoff is needed.** With one use of the Lemma fewer, the
  bound of section 3 is above `8.5 * 10^19` at every m, more than the
  floor of (P2). The evidence checks this.
- **It stops at 98 because (P2) does.** The first row of the table in
  (P2) ends at 98 circuits. The next row gives the floor
  `2.74 * 10^19` up to 117 circuits. Against it, 99 circuits would need
  three more cutoffs, the last near 51,700 bits, and each circuit after
  that one more, each test about four times the work of the one
  before.
- **The published statements are taken as printed.** (P2) and (P3)
  rest on computations that their paper reports and the corpus has not
  rerun. The library's card records that the journal's version of
  record differs from the arXiv text in the intermediate rows of
  Table 1; that version is not held, and its first row was not read.
