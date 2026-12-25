---
name: theory/models_computation/L15007_three_adic_anchor_transfer/evidence
desc: |
  Compare word-by-word integrality at rational points with the
  coset, the budget, actual predecessors and selected earlier uses.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/models_computation/L15007_three_adic_anchor_transfer/evidence

[[theory/models_computation/L15007_three_adic_anchor_transfer/_index|..]]

[[theory/models_computation/L15007_three_adic_anchor_transfer/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/L15007_three_adic_anchor_transfer/evidence/main.py
```

Allow under half a minute and little memory. With `--quick` the word
lengths and the forward search are shorter and the run takes a few
seconds. The arithmetic is exact, with Python integers and fractions.

**What is checked.** Clauses (i) and (ii) are tested for five
alphabets: the inverse branches of $T$, $S$ and $U$, the shortcut
branches in the coordinate $x+1$, and three invented letters, one of
which divides by nine. The forward words have at most two letters. The
inverse words have at most six letters for the two shortcut alphabets
and fewer for the others. The $U$ alphabet here uses exponents
$b=1,\ldots,4$. The points are 21 rationals, some negative and
some with a power of three in the denominator.

- **(i).** Every chain is tested value by value and compared with its
  endpoint. The coset is tested by points inside it and just outside
  it.
- **(ii).** Every pair of points is compared for every word, on both
  sides of the budget, together with the endpoint formula.
- **(iii).** For each small $h$ the program follows its forward
  path and records meetings with the orbit of $n$. It compares
  those meetings with the legal inverse words in the same search.
  For $U$ the search takes at most three steps, two in quick mode,
  and retains only paths with all exponents at most eight.
  The comparison with each anchor uses words within its budget.
- **(iv).** For each pair of points a word one division past the budget
  is built as in the proof and tested at both points. Words from values
  divisible by three are tested up to four letters.
- **The cards.** For a selection of the uses named on the card the
  program takes a start, the forward word and the anchor, recomputes
  the budget, and tests all short words within it, one word that uses
  the whole budget and one that exceeds it by one. The constants
  printed on L8239, L10017 and L10812, the two transplants printed on
  L6022, and one member each of the families of L5481 and L5825 are
  recomputed. For L5828 and L5834 it tests at one start that the word
  one division past the budget is legal at the start and not at $-3$.

A wrong budget would fail these checks: with one more division allowed
the comparison in (ii) finds words legal at one point only.

**What is not checked.** The finite ranges do not prove the clauses
for all words and points; the
[[theory/models_computation/L15007_three_adic_anchor_transfer/_proof|proof]]
does. The starts used for the cards satisfy the word and the valuation
of the card but not every other hypothesis of it. For L10017 and
L10812 the start is a small integer with the same prefix, not a member
of their progression. No anchor-specific argument of any card is
tested.
