---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence
desc: |
  The programs behind the claim on step B, each run as it was written:
  a second reader's scan of every nonzero class on 647 necklaces of
  1s and 2s up to length 14 and seven longer words, 8,791,074,538
  classes, with its census of the criterion on 26,367 necklaces up to
  length 20; the exact search for witnesses of the working text that
  the claim follows; and a further reader's scans of every class,
  zero included, up to length 24. The entry point compares what they
  print with kept figures.
tags: []
sources: []
created: 2026-12-05T09:31:23Z
updated: 2026-12-05T09:49:47Z
---

# theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|..]]

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/_index|verify/]]: Records of readings of L13570 by others than its author, both of
2026-12-05. focused_report/ holds a second reader's focused report
on the closing text of working notes that the claim follows: the
criterion stands after one repair, the count taken on nonzero
classes. focused_report_2/ holds a further reader's focused report
on that repair: it stands, and nothing else needed to change. No
record here asserts a tier.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/main.py

The run takes about a minute and exits 0 when every check passes.
There is no reduced run. It needs a C11 compiler found as `cc`, and
`numpy` from the repository's evidence group. Build products go to
the ignored folder `output/` beside the program, and nothing else is
written.

**The programs.** `main.py` is the entry point. It changes no
program: it builds one, runs three, and compares what they print with
figures kept in its own text and in two kept outputs.

- **A second reader's programs**, the files `classes.c` and
  `word_checks.py` under `util/`, are byte copies of the blocks that
  [the reader's report](verify/focused_report/report.md) prints. The
  report's commands are `cc -O3 -std=c11 classes.c -o tmp/classes`
  and then `python3 -I -B word_checks.py`, both from the folder that
  holds `tmp/`; `main.py` runs the same two commands in `output/`.
- **The check of the closing text** of the working notes that the
  claim follows, the files `j03_onetwo.py` and `jlib.py` under
  `assets/focused_report/`, is kept as the reader received it, with
  its two outputs. Its commands are
  `python3 j03_onetwo.py 1 14 2000000` and
  `python3 j03_onetwo.py 15 20 1000000`; `main.py` runs both.
- **A further reader's class scans.** The program `refcheck.py`
  under `verify/focused_report_2/` is a byte copy of the block that
  [the further reader's report](verify/focused_report_2/report.md)
  prints. It checks five results in turn, and only its function
  `class_scan` and the last lines of its main block concern this
  claim. The driver `class_scans.py` under `util/` loads the program
  without running its main block and calls `class_scan` on the words
  of those lines, in the same modes. It runs no other part of the
  program and adds no check of its own. The whole program runs by
  the report's command, `python3 -IBS refcheck.py`, in about ten
  seconds.

**What a run prints.** The entry point prints fifteen lines of the
form `[ok] <check>` and then `ALL CHECKS PASS (15 checks)`. The
second reader's program prints eleven lines, which the entry point
requires word for word:

    criterion census 26367 6318 (Fraction(2057990509, 686321335), 18)
    class scan 647 3619868462 383
    class scan 1 19205524 1
    class scan 1 225388734 4
    class scan 1 5077564 0
    class scan 1 149450422 0
    class scan 1 985222180 0
    class scan 1 808182894 0
    class scan 1 2978678758 0
    control 295 5 (Fraction(66, 59), 27)
    matching pairs with multiplicity 190461

A necklace is a word taken up to rotation. The first line counts the
necklaces of 1s and 2s with positive conductor up to length 20,
primitive or not: 26,367 of them, 6,318 with a position of the set I
of the claim, and among these the largest least state is
2057990509/686321335, at length 18. A line
`class scan` gives a number of words, the number of their nonzero
classes, and the number of classes t with J(t) < 1. The first is the
647 necklaces up to length 14. The seven others are one word each, of
lengths 15, 16, 17, 18, 19, 20 and 22; the second of them is
(1,2,2,2) repeated four times, which is not primitive and has four
witnesses. The classes add up to 8,791,074,538 and the witnesses to
388. The line `control` is the word (1,1,1,3,1,3) of the research
page on dual rounding: conductor 295, common divisor 5 of the
numerators, and least J over the nonzero classes 66/59, at t = 27.
The last line belongs to the reader's findings on repeated windows,
which are not part of this claim.

The check of the closing text ends its two outputs with the totals
647 necklaces, 220 on which step B holds, and 25,720 necklaces, 6,098
on which it holds; each with 0 mismatches of the criterion, 0
failures of the form of a witness and 0 words with a state below 1.
The sums 26,367 and 6,318 are the second reader's figures.

The driver of the further reader's scans prints ten lines, which the
entry point also requires word for word:

    words to length 7 78 121
    classes 1222 47 [0, 21]
    batched 1222 47 [0, 21]
    classes 112221122211222 2428309 [0]
    batched 112221122211222 2428309 [0]
    classes 111122222222122 19205525 [0, 708588]
    batched 111122222222122 19205525 [0, 708588]
    classes 11111111122222222222222 43295774645 [0]
    classes 112122221121222211212222 267326277407 [0]
    classes 122212221222122212221222 4115616974623 [0, 18596183472, 29386561536, 46438023168, 73383542784, 115964116992, 1555124262837]

The first line counts the words of 1s and 2s with positive conductor
up to length 7, every word and not one for each necklace: 78 words,
and on them 121 classes with J(t) < 1, the 78 zero classes and 43
witnesses. A line `classes` gives a word, with digits for its
letters, its conductor, and every t with J(t) < 1, the zero class
included. A line `batched` gives the same from the second way of
scanning, where both run. The last word is (1,2,2,2) repeated six
times, of length 24: it has the zero class and six witnesses.

**Arithmetic.** Python integers and fractions are exact. `classes.c`
works in unsigned 64-bit integers and refuses a conductor above
2^32 - 1; every product it forms is below 2^64. The check of the
closing text uses `numpy` int64 in one scan, for conductors at most
2,000,000, and rechecks its minimum exactly.

**What is checked.** Section and lemma numbers are those of
[the proof page](../_proof.md).

1. **Clause (a).** On each of the 26,367 necklaces no numerator
   `r_i` is below the conductor. The first two sets of programs test
   this, and the third tests it on its own words.
2. **Clause (b), the witnesses.** On each of the 647 necklaces up to
   length 14 and on the seven longer words, the second reader's
   program takes each position r of I and forms the vector of
   section 6 from two rows of the inverse. It requires that every
   coordinate is
   positive, that the height is `(n_r + 5)/8` and below 1, that the
   vector is the representative `h(t)` of its class, that its sums
   over the letters 1 and over the letters 2 are equal, that its
   forcing is exactly `b_(r+2) - b_r`, that its coordinate at r
   exceeds 1/3 and the one at r + 1 exceeds 1/4, and that different
   r give different t.
3. **Clause (b), the count.** `classes.c` tests every t from 1 to
   the conductor less 1 on those words, and the classes with
   J(t) < 1 must be exactly the classes of item 2. The scan may stop
   adding coordinates once the sum reaches the conductor; it skips no
   class.
4. **Clause (b), by a second method.** On each of the 26,367
   necklaces the check of the closing text searches for witnesses by
   their forcing, with the bounds of section 2, and finds one exactly
   when I is not empty; the forcings it finds are exactly the vectors
   `b_(r+2) - b_r` with r in I. On 301 of the words it also scans all
   classes, and the counts agree.
5. **Clause (c).** The words (2) and (2,2) are among the necklaces,
   and the scans find no witness on them.
6. **The inverse and the states.** On the words of item 2, the
   control and one word of 127 letters, the second reader's program
   checks the determinant of L, the rows of the inverse and their
   sums, the relation `2^(e_i) n_(i+1) = 3 n_i + 1`, the product of
   Lemma 3.1, and the two ratios 9/8 and (9/8) 2^A / 3^K of section
   6.
7. **The count over all classes.** On each of the 78 words up to
   length 7 and on five longer words, the further reader's
   `class_scan` finds every class t with J(t) < 1, from t = 0 on, and
   requires these to be the zero class and the classes of the vectors
   of section 6 at the positions of I, each once. So the count is
   `1 + |I|` over all classes and `|I|` over the nonzero ones, and at
   lengths 1 and 2 only the zero class is found. Up to length 15 the
   scan goes class by class. On the three words of lengths 23 and 24
   it groups the classes in progressions, discards a group only when
   its partial sum has reached the conductor, and requires that the
   classes it has accounted for are as many as the conductor. On the
   three listed words up to length 15 both ways run and agree.

**What is not checked.** Clause (d) follows from (b) and (c), and
clause (e) is an argument about every set of words; neither has a
program of its own. No class is scanned on a word longer than 24,
and beyond length 20 the criterion is tested on four single words.
No word with a letter above 2 is tested but the control. The
statement at every length rests on the proof. The second reader's
third program,
[`strip_checks.py`](verify/focused_report/strip_checks.py), and the
other parts of `refcheck.py` are kept with the two reports; they
concern other results and are not run here.
