---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth
title: The change of depth in the log-depth family
desc: |
  A route to the log-depth family of L527 through the integer at a
  change of depth, which a window of blocks on each side fixes: what
  L13502 bounds, and reports with their arguments: exclusions for
  classes of words, effective statements at one depth, two boundary
  integers across a plateau, the integer that starts the word, rows
  across the change with controls, and closed routes. It stops at one
  candidate integer.
tags: []
sources: []
created: 2026-12-04T01:20:44Z
updated: 2026-12-04T06:52:07Z
---

# The change of depth in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This route looks at the integer where the depth changes. It stops at
one candidate integer that no count excludes and that no row is forced
to see.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].

Between two plateaus the depth goes from `d - 1` to d. The integer at
the change is fixed by a window of blocks of depth `d - 1` before it
and a window of blocks of depth d after it.
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0)]]
bounds the number of late depths at which both windows are within k
deviations of constant words. Three *reports* on attempts to exclude
that integer for every word, in short; the sections below have them
and others at length:

- a count of the pairs of flanks that share an integer: for flanks of
  `kappa M/d` blocks every pair was reported to share one when
  `kappa <= 1.42195`, and above that the share of such pairs to decay
  exponentially in `M/d` at convergent depths. It is a count, and the
  step from it to no pair needed cancellation in one signed sum. The
  reported constants are
  `C_* = 4 + sum_(r>=1) 2^(-r) (1 - {r alpha})`, which is
  `4.5074864759...`, and the threshold `kappa_* = C_*/(2 alpha)`,
  which is `1.4219536657...`. At `kappa = 2`, the window of the
  sections below, the share of pairs is at most
  `2^(-c M/d + O(M/d^2 + 1))` with `c = 4 - 2 kappa_*`, which is
  `1.1560926684...`, at the depths that are denominators of
  convergents of alpha from below. A second reader judged the count,
  and the reading of the integer and of the two windows from the two
  congruences, correct as written. That reading is not a filed review.
  The reading needs the exact depth after the new window: at the
  change from depth 9 to depth 10, with one block on each side and
  both letters 1, the test without the highest bit of its modulus
  admits 303987434495, whose head after the new block has depth 11 and
  not 10. The same reader confirmed, as a necessary condition only,
  the test of the section "Two boundary integers across one plateau"
  below; whether that test can fail for every candidate was left open;
- a chart of rows across the change, with two rows whose determinant is
  a non-zero monomial, and pairs of words on which no row is forced to
  pass the test;
- a census: in the windows computed, up to 262,144 windows with nine
  blocks on each side at depths 7 then 8, no rational with denominator
  prime to 6 and height below `P^0.42` follows a window with at least
  two blocks on each side, P being the modulus of the window. With one
  block of the lower depth in front, the periodic points of depth d do
  follow.

So at a change of depth the negative periodic rationals drop out. What
is left is the hop bound with about twice as many phases, and no
mechanism came with it. **Why it stops:** every attempt ended at one
candidate integer that no count excludes and that no row is forced to
see.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|A page of reports excludes classes of words at a change of depth, with both windows made of few periodic pieces, from a depth that is not effective, and has L13502's count with switches in place of deviations]].
These exclude classes of words, not the integer at the change for
every word.

The sections below give the reports behind these sentences, and
others on the same integer, each with its argument and with what
stands behind it. None of the programs behind their figures is in the
repository. The figures are as reported, and a section says so where
a second reader computed a figure again.

## Notation at a change of depth

The reports take the change from depth d to depth `e = d + 1`, as
L13502 does. Put `M = 2^(d-6)`, the number of blocks of depth d, and
`L = ceil(2M/d)`. The block that starts the depth e is block
`J = 2M - 1` of the word, and the **boundary integer** Z is the head
of that block. The **old window** u is the last L letters of depth d
and the **new window** v the first L letters of depth e. For a depth f
put `D_f = 3^f`, `C_f = 3^f - 2^f` and `a_f = floor(alpha f) - 2`. For
a word w of k letters at depth f put
`s_i(w) = i a_f + w_0 + ... + w_(i-1)`, `s(w) = s_k(w)` and

    A_f(w) = C_f sum_(i<k) D_f^(k-1-i) 2^(s_i(w)).

Composing the block law along w gives
`2^(s(w)) y_end = D_f^k y_start + A_f(w)`. So for a trajectory of
integers

    D_d^L   divides   2^(s(u)) Z - A_d(u),     2^(s(v))   divides   D_e^L Z + A_e(v).     (1)

A positive integer n with the word has, at every late change of depth,

    2^(2M-1) <= Z <= M 2^(6M),                                                            (2)

because a head more than doubles at each block and
`Z + 2 <= 8^(2M-1) (n + 2)`. The two moduli of (1) have together
`alpha d L + s(v) = (4 alpha + o(1)) M` bits, and `4 alpha` is
`6.33...`. So Z is the least solution of (1), and it must fall in (2).
Either congruence alone has solutions in (2). The reports below use
(1) and (2) together, or ask what else a solution must satisfy.

## Two exclusions for every word of a class

*Report, not derived here.* This section has five statements from two
write-ups: two exclusions, two lower bounds on the least integer of a
prefix, and a table of least integers. A second reader read both
write-ups whole and wrote the statements out. The statements below
follow that wording, in the notation of this page. The reader judged
them one by one:

- windows in a bounded number of pieces: a second reader judged that
  it stands. One step of the write-up bounds Z by the least integer of
  the prefix. The reader found that this step holds only on the
  trajectory that starts at that least integer, and that the proof
  does not need it;
- a forest inside one plateau: a second reader judged that it stands,
  as a condition on a word with one fixed positive integer;
- windows near periodic words: repaired. The reader judged the
  statement correct with its interval, and judged false the shorter
  form in which no integer at all satisfies (1). The repair follows
  the statement;
- two factors that differ by a few swaps: a second reader judged that
  it stands;
- the table of least integers of seven short prefixes: a second reader
  judged that it stands, and found the same seven values with a search
  of their own.

That reading is not a filed review, and the statements stay reports.
The reader checked the statement of the Subspace theorem and how it is
used, and did not prove the theorem again. The reader gave no depth
from which the statements that use it hold, and reached no conclusion
on whether a word outside the classes below has a positive integer.
For the comparison with L13502 below, the reader read its statement
and its scope and did not check its count again. The reader's programs
are not in the repository.

The first, third and fourth statements use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Subspace theorem over the rationals at finitely many places, for a fixed number of variables]],
at the places infinity, 2 and 3. So they hold from a depth that is not
known. The forest statement and the table use no theorem from outside.

More notation is needed. Put

    F = prod_(6<=f<=d) (3^f/2^(a_f))^(2^(f-6)),     H = floor(M F),     H^* = floor(M 2^(M/16) F).

F is the product of `3^f/2^(a_f)` over the first J blocks, and
`4^(2M-1) < F < 8^(2M-1)`. A positive integer n with the word has
`Z <= H` as soon as `M >= n + 2`, which is sharper than (2). For
`j >= 0` write `r_j` for the least positive integer that has the
first j blocks of the word and whose head at block j has exactly the
depth of block j. Every positive integer with the word is at least
`r_j`. Write `S_J` for the number of letters 1 among the first J
letters.

**Statement (windows in a bounded number of pieces).** Fix an integer
`m_0`. Suppose that at infinitely many changes of depth the windows u
and v split, each on its own, into at most `m_0` non-empty pieces in
total. Each piece is an arbitrary string, or a power `P^q` of a
non-empty word P with `q >= 1`. Suppose that at these changes the
arbitrary pieces have total length at most `M/(5d)`, and that the
words P, each counted once for each power piece, have total length
`o(M/d)`. Then no positive integer has the word. More exactly, at
every late change of that set no integer Z with
`2^(2M-1) <= Z <= H` satisfies (1).

There is a uniform form. For every `m_0` and every `eps > 0` there is
a depth from which the following holds. For every pair of windows
split in this way into at most `m_0` pieces, no integer Z with
`2^(2M-1) <= Z <= H` satisfies (1) whenever

    alpha d L + s(v) - log2 H - R - (2 m_0 + 1) P_0 >= eps M.

Here R is the sum of `alpha f |w|` over the arbitrary pieces w, and
`P_0` is the sum of `alpha f |P|` over the power pieces, with f the
depth of the piece. A window that ends inside a copy of P counts the
part left over as an arbitrary piece. In particular, for a positive
integer with the word, the number of runs of equal letters in u and v
together tends to infinity with d.

*Argument.* Write `B_- = A_d(u)/2^(s(u))` and
`B_+ = -A_e(v)/D_e^L`. By (1), `Z - B_-` is divisible by `3^(dL)` and
`Z - B_+` by `2^(s(v))`. The two moduli have together
`(4 alpha + o(1)) M` bits, and H has fewer than `6M + log2 M`. So the
interval holds at most one candidate, and this alone allows one.
Expand `B_-` and `B_+` at the ends of the pieces. A power `P^q` of a
word P at depth f has the fixed point
`rho_P = -A_f(P)/(D_f^|P| - 2^(s(P)))`, with `-2 < rho_P < 0` and a
denominator prime to 6. Passing the piece is
`z -> rho_P + c (z - rho_P)` with c a power of 2 over a power of 3. So
a power piece gives two terms, each `rho_P` times a power of 2 and a
power of 3. An arbitrary piece w gives one term, a multiple of
`A_f(w)` of the same kind. Let b be the product of the denominators
`D_f^|P| - 2^(s(P))`, so that `log2 b <= P_0`, and let
`t_1, ..., t_m` be the terms, with `m <= 2 m_0`. Take the vector
`x = (b Z, b t_1, ..., b t_m)`. At infinity use the coordinates. At 3
replace the first coordinate by `x_0` minus the terms of the old
window, and at 2 by `x_0` minus the terms of the new window. The
product of all these values is at most

    2^m b^(m+1) Z 2^R / (3^(dL) 2^(s(v))).

A term that is a power of 2 times a power of 3 costs nothing in the
product. With `Z <= H`, the inequality of the uniform form makes the
product at most `2^(m - eps M)`. Under the hypotheses of the first
form that inequality holds with a fixed `eps > 0`: there
`P_0 = o(M)` and `R <= (alpha/5 + o(1)) M`, the two moduli give
`(4 alpha - o(1)) M`, and `19 alpha/5 > 6` because `3^19 > 2^30`.
After the denominators are cleared the vector has fewer than `20 M`
bits. So, along depths where the number of terms and the window of
each term stay the same, the Subspace theorem puts infinitely many of
these vectors in one proper rational subspace. In a relation that
holds on infinitely many of them the coefficient of `x_0` is 0,
because every `|x_i/x_0|` tends to 0. So one term can be eliminated,
the forms keep their values, and the product does not grow. After at
most m eliminations only `x_0` is left, with a product at least 1.
That is a contradiction. ∎

**Statement (a forest inside one plateau).** In a plateau of depth d,
join the word of L letters before a place to the word of L letters
after it, for every place with L letters of the plateau on each side.
This is a graph on two sets of words, with one edge for each place, so
with `max(0, M - 2L + 1)` edges. For every positive integer n with the
word there is a depth, which depends on n, from which this graph has
no cycle at any plateau. Two places with the same pair of words count
as a cycle. So do four places that carry the four pairs of two
different left words and two different right words, and the four words
may change with the depth. So a word whose graph has a cycle at
infinitely many depths has no positive integer.

This is a condition on a word with one fixed integer, and a finite
prefix can have both an integer and a cycle. The least positive
integer with seven blocks of letter 0, 37298730904663357679039, has
two places with the same pair of words. At depth 16 the reader took
1,023 blocks of letter 0 and then a plateau that carries the four
pairs of `0^128` and `1^128` with `(01)^64` and `(10)^64`. The least
positive integer with these 2,047 blocks has 44,194 bits, and for it
the sum E of the argument below has 48,463 bits against 6,191 for its
divisor.

*Argument.* For a trajectory of integers, two places with the same
left word have heads that agree modulo `3^(dL)`, and two with the same
right word have heads that agree modulo `2^(a_d L)`. Give the edges
around a cycle alternating signs. The signed sum E of their heads is
divisible by `3^(dL) 2^(a_d L)`, which has `(4 alpha - o(1)) M` bits.
Since each head is more than twice the one before, the latest head
exceeds the sum of all earlier ones. So E is not 0, and
`|E| < 2 * 8^(2M) (n + 2)`. That is below the divisor from a depth
that depends on n. This argument needs no theorem from outside. ∎

**Statement (windows near periodic words).** For every `g >= 0` there
is a depth from which the following holds. Take a periodic word of
period `p_-` read from the start of u, and a periodic word of period
`p_+` read from the start of v. Suppose that u and v agree with them
outside at most g disjoint intervals in total, each inside one window,
of total length t, and that

    (g + 2)(p_- + p_+) + t <= 2M/(5d).

Then no integer Z with `2^(2M-1) <= Z <= H^*` satisfies (1). And for
every word whose first `J + L` blocks end with these two windows,
whatever its other letters,

    r_(J+L) > M 2^(S_J + M/16) - 2.

So a word that meets the hypothesis at infinitely many depths, for one
g, has no positive integer. With `g = 0` it is enough that
`p_- + p_+ <= M/(5d)`, and L need not be a multiple of either period.

**The repair.** The shorter form of this statement, that no integer Z
satisfies (1), is false. For every pair of finite windows u and v the
two congruences (1), with the depth e asked after the new window, fix
Z modulo `3^(dL) 2^(s(v)+e+1)`. Every large enough positive integer of
that class has positive heads at both outer ends and the right letters
between them. So infinitely many positive integers Z satisfy (1), and
the exclusion holds only in the interval `2^(2M-1) <= Z <= H^*`. The
reader's example is the change from depth 14 to depth 15, where
`L = 37`, with both windows `0^37`. They meet the hypothesis with
`g = 0` and both periods 1. The least Z of the class has 1,614 bits,
its heads at the outer ends have 1,533 and 1,717 bits, and `H^*` has
1,207 bits. A second example has a trajectory from the start of the
word. The least positive integer with 548 blocks of letter 0 has
10,154 bits, and its Z at this change has 11,336.

*Argument.* By (1) the heads at the outer ends,
`Y = (2^(s(u)) Z - A_d(u))/3^(dL)` and
`W = (3^(eL) Z + A_e(v))/2^(s(v))`, are integers, and
`Y > 8^(-L) 2^(2M-1) - 2`, so Y grows with d. A periodic word at depth
f has a periodic rational point `rho`, with `-2 < rho < 0`, with a
denominator prime to 6, and with `rho + 1` divisible by `2^f` and not
by `2^(f+1)`. So the points `rho_-` and `rho_+` of the two periodic
words at the change are different. Let b be the product of the two
denominators, so that `log2 b <= alpha e (p_- + p_+)`. Follow the
difference between the trajectory and the periodic points from Y to W.
An exceptional interval of l letters at depth f adds an integer term
of size below `6 b 3^(f l)`, and the change of depth adds
`b (rho_- - rho_+)`, of size below `2b`. With `s = s(u) + s(v)` this
gives

    2^s b (W - rho_end) = U + T_1 + ... + T_k,     U = 3^((d+e)L) b (Y - rho_start),

with `k <= g + 1`, with every `|T_i|/U` below `6/Y`, and with the part
of U prime to 3 at most `b (Y + 2)`. The Subspace theorem, used as in
the argument above, gives the following. Let `2^s` divide
`U + T_1 + ... + T_k`, with a bounded number of integers `T_i` that
are not 0, with `1 < U <= 2^(20 M)`, and with every `|T_i|/U` tending
to 0. Then for each fixed `eps > 0` the product of `2^(-s)`, the part
of U prime to 3 and the parts of the `T_i` prime to 6 cannot be at
most `2^(-eps M)` at infinitely many depths. Here that product is at
most

    6^(g+1) (H^* + 2) b^(g+2) 3^(e t) / 2^s.

Now `s >= 4 alpha M - (12 - 2 alpha) M/d`, and
`log2 F < (6 - 2(alpha - 1)/3) M`, which is sharper than the bound 6M
behind (2). With the hypothesis, the product is at most
`2^(-c_0 M + O(M/d + log M))`, where

    c_0 = 4 alpha - (6 - 2(alpha - 1)/3) - 2 alpha/5 - 1/16 = 64 alpha/15 - 20/3 - 1/16,

and `c_0 > 19/720`. Also `U < 2^(20 M)` for large d. That excludes
every Z of the interval. For the bound on `r_(J+L)`, take the
trajectory that starts there. Its Z is at least `2^(2M-1)` and
satisfies (1), so `Z > H^*`. And `Z = F 2^(-S_J) (r_(J+L) + eta)`
with `0 <= eta < 2`. ∎

**Statement (two factors that differ by a few swaps).** Put
`K = ceil(4M/d)`. For every `g >= 0` there is a depth from which the
following holds for every word. If two factors of K letters of the
plateau of depth d, at two different places, can be changed into each
other by at most g exchanges `01 <-> 10` of two neighbouring letters,
then `r_J > 2^(2M/3)`. The two factors may overlap. So a word with
such a pair at infinitely many depths, for one g, has no positive
integer.

*Argument.* Suppose that `r_J <= 2^(2M/3)` at infinitely many depths,
and take the trajectory that starts at `r_J`. Let the two factors
start at the blocks `i < j`, and let `Delta` be the head at block j
minus the head at block i. Then
`2^(j-1) <= Delta < (r_J + 2) 2^(c_1 M)` with
`c_1 = 6 - 2(alpha - 1)/3`. Let `S_t` and `S'_t` be the numbers of
letters 1 among the first t letters of the two factors. Subtracting
the two composed block laws over the K blocks shows that

    3^(dK) Delta + sum_(t<K) C_d 3^(d(K-1-t)) 2^(a_d t) (2^(S'_t) - 2^(S_t))

is divisible by `2^(a_d K + S_K)`, because the two factors have the
same number of letters 1. One swap changes one of the numbers `S_t`,
by 1. So at most g terms of the sum are not 0, and the product of
their parts prime to 6 is at most `(2 C_d)^g`. Since
`a_d K >= 4 alpha M - 12 M/d`, the product that the Subspace theorem
needs is at most `2^((c_1 + 2/3 - 4 alpha) M + O(d + M/d))`, and
`4 alpha - c_1 > 13/18`, which is more than `2/3`. The theorem is
used as above. The number of places where the two factors differ
cannot replace the number of swaps. Moving one letter 1 from the first
place to the last changes two letters and `K - 1` of the numbers
`S_t`. ∎

**How these differ from L13502.** L13502 is a count: a word that a
positive integer has meets each budget k of deviations at no more than
`2^(160(k+2))` late depths. It is explicit, and it reaches a budget
that grows slowly with the depth. It does exclude single words, for
example a word whose windows are constant at infinitely many depths,
however far apart. It says nothing about any one depth: it names no
depth at which a given word fails, and it gives no explicit lower
bound for the deviations at a given depth. The statements here exclude
each single word of their class, from an unknown depth on, and only
for a bounded number of pieces. An earlier reader, who compared the
two write-ups with the count and did not review their proofs, gave an
example on each side. The second reader checked both examples and made
them exact:

- excluded here and not by the count: a word whose two windows
  alternate, `0101...`, at every late change of depth. The statement
  on periodic words applies with period 2. So does the statement on
  pieces, with at most one letter left over in each window. The two
  windows are `2 floor(L/2)` deviations from constant words, which is
  more than d for large d, and the count only takes budgets `k <= d`.
  Alternating windows at infinitely many changes are enough for the
  exclusion here. They are not enough for this example, because a word
  with constant windows at the other changes is excluded by both;
- excluded by the count and not reached here: put
  `k = floor((log2 d)/1024)` and `G = floor(L/(k + 2))`. Let the old
  window have its letters 1 at the places `i G + i^2` for
  `1 <= i <= k`, and let the new window be `0^L`. The gaps
  `G + 2i + 1` between these places are pairwise different. Every
  depth with `2^j <= d < 2^(j+1)` meets the budget `k = floor(j/1024)`,
  and for large j there are more than `2^(160(k+2))` such depths. So
  the count excludes the word. A power with two or more copies of its
  word holds at most two of the letters 1, since otherwise a gap would
  occur twice. So for a fixed number of pieces, the pieces that the
  statement on pieces allows cover at most `k/10 + o(k)` of the k
  letters 1 and a bounded number more. The statement on periodic words
  also misses a positive share of them, for each fixed g.

On windows within a bounded number of deviations of constant words at
infinitely many depths, both apply.

**On the October pages.**
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_supplier_composition|A page there excludes other explicit classes of words of the family, by a pair of rows that separates or by a rational model of bounded size for a window]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/_index|another builds rows on windows that cross a change of depth]].
The earlier reader searched those pages and found no statement on the
two congruences (1) for the integer at the change. The classes here
are defined by the letters of the two windows alone.

**Where they stop.** For independent fair letters, almost surely no
late depth meets any of the three hypotheses, for any fixed bound. A
word can keep every factor of `ceil(4 log2 M)` letters of each plateau
distinct, for example with a part of a de Bruijn cycle on each late
plateau. Then the graph has no cycle, no piece is a long power, and no
two factors of K letters are within a bounded number of swaps. That
such a word avoids the three hypotheses does not show that an integer
has it. Using the statements for each fixed bound in turn gives no
explicit bound that grows with the depth. Expanding every toll
`1 - (2/3)^f` into two terms makes the product small for every word,
but the number of terms is then `4L + 1`, which changes with the
depth, and the Subspace theorem gives nothing.

**Statement (least integers of short prefixes).** The least value of
`r_j` over all `2^j` choices of the first j letters, and the largest
precision over the same choices. The precision of a prefix is the
number of low binary digits of an integer that the j blocks and the
depth of block j fix.

| Blocks j | Bits of the least `r_j` | Largest precision, bits | A word with the least `r_j` |
| --- | --- | --- | --- |
| 0 | 6 | 7 | the empty word |
| 1 | 15 | 16 | `0` |
| 3 | 32 | 37 | `110` |
| 7 | 71 | 82 | `0111000` |
| 15 | 162 | 187 | `010100101001101` |
| 31 | 362 | 412 | `1000000000100000011111100011111` |
| 35 | 420 | 476 | `01000010000011000110001101001000001` |

Each entry of the second column exceeds the entry of the third column
one row higher. So between two rows every word gains a binary digit 1
above the precision of the earlier row. A single block need not change
the least integer: the word `0111000110` and its first nine letters
have the same one. The reader's own search went on to 438 bits at 36
blocks and 459 bits at 38. These are finite facts and give nothing for
large depths.

**A test on shortened windows.** One write-up tested (1) on windows
shortened to t letters on each side, over all pairs of such windows,
with the depth e asked after the new window. The table gives the least
solution that is at least `2^(2M-1)`. The second reader found the
first four rows again and added the last two.

| d | L | t | Bits of H | Bits of the least solution |
| --- | --- | --- | --- | --- |
| 10 | 4 | 4 | 86 | 132 |
| 11 | 6 | 6 | 165 | 211 |
| 12 | 11 | 11 | 295 | 401 |
| 13 | 20 | 16 | 629 | 641 |
| 13 | 20 | 20 | 629 | 797 |
| 14 | 37 | 18 | 1191 | 766 |

So at the depths 10 to 13 no pair of windows has a solution with
`2^(2M-1) <= Z <= H`. At depth 13 the row with `t = 16` already shows
it, because two full windows contain 16 letters on each side of the
change, with the depth e after the first 16 new blocks. At depth 14
the shortened test excludes nothing: the windows `110001111000011001`
and `000001000001000101` have a solution of 766 bits, which is below
H. The reader has no search over full windows above depth 13. These
are finite facts and give nothing for large depths.

## Effective statements at one depth

The exclusions above start at an unknown depth, and L13502 counts
depths. The statements of this section hold at every depth from a
stated one. *Report, not derived here.* A second reader judged that
statements (i) and (ii) stand as written, after deriving their steps
again and checking them by a program of its own on exact integers.
That reading is not a filed review, and it did not verify the proof of
the published theorem that both statements use. Statement (iii), the
paragraph on logarithmic forms and the open estimate were outside that
reading.

**Constant windows.** Let the letters of u all equal `c_d` and those
of v all equal `c_e`. Put, for `f = d` and `f = e`,

    q_f = a_f + c_f,     F_f = D_f - 2^(q_f),     rho_f = -C_f/F_f,     b = F_d F_e,
    K = F_e C_d - F_d C_e = b (rho_e - rho_d),     T = 3^(dL),     S = 2^(q_e L),     H = M 2^(6M).

`rho_f` is the fixed head of the constant block, in `(-2, -1)`.
`F_f` is prime to 6, `v_2(K) = d` and `|K| < 2b < 2^(4d+1)`. For
constant windows (1) reads `T | F_d Z + C_d` and
`S | F_e Z + C_e`. So

    X = F_e (F_d Z + C_d)/T     and     Y = F_d (F_e Z + C_e)/S

are positive integers with

    T X - S Y = K.                                                                         (3)

**Statement (i).** Let `d >= 64`, let the two windows be constant,
with any of the four pairs of letters, and let Z be an integer in (2).

- If Z satisfies (1), then
  `log2 Z > max(alpha d L, q_e L) + 2^(-20) M`, and the parts of X
  and Y prime to 6 each exceed `e^(2^(-18) M)`.
- More generally let `t <= dL` and `s <= q_e L` be the exact orders
  at 3 and at 2 to which Z satisfies the two congruences, cut at
  those two values, and put `X = b (Z - rho_d)/3^t` and
  `Y = b (Z - rho_e)/2^s`, so that `3^t X - 2^s Y = K`. If
  `alpha t + s > log2 Z + M/4`, then `Y/X` in lowest terms is a
  convergent of the continued fraction of `3^t/2^s`, not the last
  one, and the next partial quotient exceeds `2^(M/5)`.

The second item includes a Z that matches the windows in part. A
large partial quotient alone does not give an integer Z. The bound
`d >= 64` is needed in the second item: the second reader found a
solution of (1) in the interval at `d = 8` whose ratio `Y/X` is not a
convergent.

*Argument for the first item.* By (3), `v_2(X) = d` and
`v_3(Y) = v_3(K)`. Write
`X = 2^d 3^i x` and `Y = 3^(v_3(K)) 2^j y` with x and y prime to 6.
Dividing (3) by the two prime powers gives

    v_2(3^(dL+i) - K/(2^d x)) = q_e L + j - d > M,
    v_3(2^(q_e L+j) + K/(3^(v_3(K)) y)) = d L + i - v_3(K) > M.

Both differences are not 0, and both exponents are at most `8M`. The
report takes from
[[../library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud and Laurent (1996), Théorème 3, a bound for the p-adic valuation of a difference of two powers]]
this consequence: if `1 <= n <= 8M`, `M >= 2^58`, R is a rational
unit at p with `l^n` not equal to R, where `{p, l} = {2, 3}`, and
`v_p(l^n - R) >= M`, then the natural logarithm of the height of R
exceeds `2^(-18) M`. Since `ln |K| < 2^(-19) M`, both `ln x` and
`ln y` exceed `2^(-18) M`. With `X >= x`, `Y >= y` and
`log2 (b (Z - rho_f)) < log2 Z + 4d + 1` this is the statement. The
case of two powers of one base is treated apart, by the exact
valuations of `3^n - 1` at 2 and of `2^n - 1` at 3. ∎

*Argument for the second item.* Let g be the greatest common divisor
of X and Y. It divides K. The distance from `3^t/2^s` to `Y/X` is
`|K|/(g 2^s (X/g))`, and its inverse divided by `(X/g)^2` is

    2^s 3^t g^2/(|K| b (Z - rho_d)) > 2^(alpha t + s - log2 Z - 8d - 2),

because `|K| < 2b`, `b < 2^(4d)` and `Z - rho_d < 2Z`. Under the
hypothesis this exceeds `2^(M/5 + 1)`, since
`M/4 - 8d - 2 > M/5 + 1` for `d >= 64`. So the distance is below
`1/(2 (X/g)^2)`, and Legendre's criterion makes `Y/X` a convergent.
It is not the last one, because K is not 0. The inverse above is at
most the next partial quotient plus 2. ∎

**Statement (ii).** Let the windows be within k deviations in all of
two constant words, as in L13502. For an integer Z in (2) put
`m = min(dL, v_3(2^(s(u)) Z - A_d(u)))`,
`s = min(s(v), v_2(D_e^L Z + A_e(v)))`, and

    P = the largest s(u) - s_i(u) - a_d over the places i where u deviates,  or 0 if there is none,
    R(d) = 30 + 2 log2(d + 1) + 2 log2(1 + log2(d + 1)),     k_*(d) = floor(((d - 6)/2 - 1)/R(d)) - 1.

For every `d >= 256`: if `k <= k_*(d)` and
`log2 Z + P <= alpha m + sqrt(M)`, then
`alpha m + s <= log2 Z + M/4`. The count k and the number P are taken
for the same pair of constant words, and one pair that passes both
conditions suffices. Z needs no trajectory behind it and no condition
on the depth at the end of v. In particular no Z in (2) with
`log2 Z + P <= alpha d L + sqrt(M)` satisfies (1) for such windows,
because a Z that satisfies (1) has `alpha d L + s(v)` above
`6M + log2 M + M/4`. An old window matched in full, with the new one
matched in part, is not excluded: the second reader gave such a Z at
`d = 256` with `k = 1`. So a word has no positive integer if at
infinitely many depths its windows have `k <= k_*(d)` and

    log2 (the product of the multipliers of the first J blocks) + P <= alpha d L + sqrt(M)/2.

This asks nothing about how often. `k_*(256) = 1`, `k_*(512) = 3`,
`k_*(1024) = 7`, and `k_*(d)` grows like `d/(4 log2 d)`. With a
constant old window `P = 0`. The argument gives a second form at every
`d >= 64`, with the two conditions replaced by one on the cofactor
`W'` defined below: if
`max(16d, log2 W') (2^30 (k + 2)^2 (1 + log2(k + 2))^2)^(k+1) <= M`,
then `alpha m + s <= log2 Z + M/4`.

*Argument, in outline.* Write the predictions of the two windows as
`P_- = rho_d + sum of the old terms` and
`P_+ = rho_e - sum of the new terms`. There is one term for each
deviation and one for the change of fixed head, `rho_d - rho_e`. Each
term, times b, is an odd integer of absolute value at most `4b` times
`2^p 3^g`. In time order the exponents p rise strictly and the
exponents g do not rise. Then `v_3(Z - P_-) >= m` and
`v_2(Z - P_+) >= s`. The **cofactor**
`W = 2^P b (Z - P_-)/3^m` is a positive integer. Let `W'` be its part
prime to 6. At the place 2,

    2^P b (Z - P_+) = 3^m W + sum_i w_i 2^(n_i) 3^(g_i) = 0     modulo 2^(P+s),

with `n_i = P + p_i`. Cut the sum after its first j terms. The cut sum
is `2^(n_1) 3^(g_j) W' (3^t - beta_j)` with `beta_j` a rational unit
at 2, so the next exponent satisfies
`n_(j+1) - n_1 <= v_2(3^t - beta_j)`. The legal steps of the exponents
give `alpha (g_i - g_j) <= 2 (p_j - p_i) + 9d`, which bounds the
height of `beta_j` by `max(log2 W', 3 (n_j - n_1) + 16d)`. Théorème 3
then bounds each next gap by a fixed multiple of that height, with a
factor of order `(k log k)^2`. After `k + 1` cuts the total is at
most `M/128`, as long as `max(16d, log2 W')` times
`(2^30 (k + 2)^2 (1 + log2(k + 2))^2)^(k+1)` is at most M. The
hypothesis `log2 Z + P <= alpha m + sqrt(M)` gives
`log2 W <= 2 sqrt(M)`, and `k <= k_*(d)` makes the product small
enough. ∎

**Where logarithmic forms stop.** The hypothesis on `log2 Z` in (ii)
cannot be dropped by this method, even with no deviation. In (3) a
solution with `log2 Z` near `6M` has X and Y of
`(6 - 2 alpha + o(1)) M` bits each, and their greatest common divisor
divides K, so the ratio `X/Y` keeps that height. The real form
`dL ln 3 - q_e L ln 2 + ln(X/Y)` is as small as `2^(-log2 Z + O(d))`,
and Matveev's bound for three logarithms allows a smallness of order
`M d` bits. The two forms at 2 and 3 have the same cofactor in them.
So the published bounds give no contradiction on the upper part of
(2). What is left there is the second item of statement (i): a
convergent of `T/S` with a very large next partial quotient.

**Statement (iii), not effective.** Fix `0 < c < c'` and `eta > 0`.
For all large M, if `c M <= m, v <= c' M`, `0 < |a| <= M^(c')`,
`1 <= g <= M^(c')` and g is odd, then every integer w with
`g 3^m w = a` modulo `2^v` has `|w| > 2^(v - eta M)`. The proof
applies the Subspace theorem to the vector `(g 3^m w, a)`, with the
coordinate forms at infinity and at 3 and the forms `x - y` and y at
2. The product is at most `g |a| 2^(-eta M)`. So the vectors lie on
finitely many lines, and on a line the ratio of the two coordinates is
fixed while it tends to infinity. With `(a, g, v) = (K, 1, q_e L)`
this gives, for all large d and all four pairs of letters,

    the least non-negative residue of K/T modulo S   exceeds   b (H + 2)/T.               (4)

By (3), X is in the class of `K/T` modulo S and is below
`b (H + 2)/T`. So (4) excludes every Z in (2) for constant windows.
The depth from which it holds is not known.

**The open estimate.** Three separate attempts ended on the same
request: an explicit `d_0` such that (4) holds for every `d >= d_0`.
A weaker form that still suffices keeps the factor `F_e`:

    the least non-negative residue of (K/2^d)/(F_e T) modulo S/2^d   exceeds   (F_d H + C_d)/(2^d T).   (5)

(4) implies (5). The exact test adds one congruence modulo `F_d` to
(5). Two effective facts are reported. At every `d >= 64` the pairs of
letters that fail (4) all have the same sign of K, so one of the pairs
`(c_d, c_e) = (1, 0)` and `(0, 1)` passes. And one fraction settles a
depth: with `R_M` the inverse of `9^M` modulo `8^M`, a reduced
fraction `p/v` with `2^(3d+1) < v <= 2^(M/7)` and
`v |v R_M - p 8^M| <= 8^M` gives (4) for all four pairs at that depth.
Such fractions were found at `d = 18` and 20.

**Computed.** The number of the four pairs of letters that pass each
test:

| d | Pass (4) | Pass (5) | No Z in (2), by the exact test |
| --- | --- | --- | --- |
| 10 | 0 | 4 | 4 |
| 12 | 0 | 2 | 4 |
| 13 | 2 | 4 | 4 |
| 14 | 4 | 4 | 4 |
| 16 | 4 | 4 | 4 |
| 18 | 4 | 4 | 4 |
| 20 | 4 | 4 | 4 |

The second reader of statements (i) and (ii) computed the columns for
(4) and (5) again at the depths 10, 12, 14, 16, 18 and 20 and found
these counts. The row for `d = 16` is from that reader and from a
second computation of (5); its last entry follows from (4). The same
reader found, at `d = 22`, that the least solutions of (1) at or
above `2^(2M-1)` for the four pairs of letters have 410,321, 416,277,
410,322 and 416,279 bits, and H has 393,233. At `d = 12` the two
least solutions that (5) misses
have 406 and 407 bits, and H has 391. With deviations allowed, the
least solution of (1) at or above `2^(2M-1)` exceeds H for every pair
of windows within 2 deviations in all at `d = 14, 15, 16`, and within
1 deviation at `d = 17`:

| d | L | Deviations allowed | Pairs of windows | Bits of H | Bits of the least solution |
| --- | --- | --- | --- | --- | --- |
| 14 | 37 | 2 | 11,104 | 1,545 | 1,588 |
| 15 | 69 | 2 | 38,368 | 3,082 | 3,214 |
| 16 | 128 | 2 | 131,588 | 6,155 | 6,304 |
| 17 | 241 | 1 | 1,932 | 12,300 | 12,749 |

## Two boundary integers across one plateau

This section is the exact form of the sentence "every attempt ended at
one candidate integer". *Report, not derived here.* A second reader
confirmed that the test below is necessary for a positive integer
with the word, and computed the two finite facts at `d = 12` again.
No second reader has read the statement on spacing, the formula with
one integer or the construction without upper bounds. Two separate
attempts reached the statement on spacing, one by
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's inequality for sums of S-units (1984), Theorem 2]]
and one by
[[../library/corvaja_zannier_2002_subspace_applications/_index|Theorem 4 of Corvaja and Zannier (2002)]].
Both theorems are not effective.

**Setting.** The plateau of depth e has `2M` blocks. It starts at the
boundary integer Z and ends at the next one, `Z'`. Let X be the head
after the new window of Z, L blocks after Z. Let Y be the head at the
start of the old window of `Z'`, `L' = ceil(4M/e)` blocks before
`Z'`. Between X and Y lie `P = 2M - L - L'` blocks that neither window
sees. In this section `a = a_e`, `D = D_e`, `C = C_e`, `q = 2^a/D`,
`I = [1, D/(D - 2^(a+1))]` and `F_c(t) = 1 + 2^c q t`. If the P middle
blocks have h letters 1, the block law gives

    2^(aP+h) Y = D^P X + C (a sum over the middle blocks).

Two things follow, and they are the **test** for a pair `(X, Y)` and a
**weight** h:

- `X = 2^((a-e)P+h) Y` modulo C, because `D = 2^e` modulo C;
- the number `(2^(aP+h) Y/D^P - X) D/C` lies in
  `F_(w_0)(F_(w_1)( ... F_(w_(r-1))(I)))` for some word w of
  `r = ceil(10M/d)` letters with `0 <= h - |w|_1 <= P - r`. The word w
  stands for the first r middle letters.

A positive integer with the word passes at every late depth, with its
true weight. The test is weaker than the truth: it does not ask that X
makes the middle blocks.

**Statement (spacing).** Fix `c > 0`. For every large d, two different
weights that pass for the same Y, with any two integers X, differ by
more than `c e`. So each Y has `o(P/e)` passing weights. One passing
weight for each Y is not excluded.

*Argument.* Let h and `h + k` pass, with `X_1, X_2` and the numbers
`R_1, R_2` of the second test. Then

    X_2 - 2^k X_1 = C m,     m = (2^k R_1 - R_2)/D,     0 < m < 2^(k+1)/D,

and m is an integer, positive because `1 <= R_i < 2`. So
`k >= a + 2`. Suppose `k <= c e`. Fix an integer t with
`alpha t > c + 2`. Each `X_j` has t true blocks of depth e before it.
With `g_(j,i)` the number of letters 1 among the last i of them and
`x_(j,i) = D^(i-1) 2^(-a i - g_(j,i))`, the block law gives that
`X_j/C - sum_(i<=t) x_(j,i)` is divisible by `D^t` at the place 3. So

    m + sum_(i<=t) 2^k x_(1,i) - sum_(i<=t) x_(2,i)     is divisible by D^t at 3.

The terms other than m are products of powers of 2 and 3. The terms
with a minus sign add up to less than 1, and m is a positive integer,
so no part of the sum that holds m vanishes. The height of m is below
`2^(c e + 1)` and the other heights are `2^(O(e))`, with a constant
that depends on c and t. Theorem 4 of Corvaja and Zannier then allows
finitely many such tuples, since `D^t` exceeds the height of m times a
small power of the other heights. But `x_(2,1)` tends to 0 with the
depth, so the tuples are infinitely many. ∎

**One integer fixes a passing tuple.** Put `m_0 = L + P`, and let g be
the number of letters 1 on the `m_0` blocks from Z to Y. For a tuple
that passes, with Z making its L blocks to X,

    Z = floor(2^(a m_0 + g) Y/D^(m_0)) - 1.

So for a given `Z'` the candidates are indexed by the single integer
g, `0 <= g <= m_0`.

**The test is decided by its upper bounds.** Keep the windows, the
depths, the lower bounds of (2) at both boundaries and both parts of
the test, and drop the upper bounds of (2). Then at every large depth,
for every allowed h and w and any four windows, infinitely many pairs
of positive integers `(X, Y)` pass while X does not make its first
middle block: `v_2(D X + C) = e + 1`, below a. The construction adds
`2^(e+1)` to the sum over the middle blocks of a word b that extends
w, which keeps the second test, and solves the first test and the
windows by the Chinese remainder theorem. `2^(e+1)` is the least
change that an integer X of depth e allows. So the test, with no
bound from above, cannot tell an integer that makes the middle blocks
from one that fails at once.

**Computed.** At `d = 12` and `d = 13` no integer Z in the interval
`2^(2M-1) <= Z <= M F` satisfies (1), with the depth e asked at the
end of the new window, for any pair of windows. F is as in the first
section. At `d = 12`, windows cut to 7 letters each
have solutions for all 16,384 pairs, and windows of 8 letters for
none of the 65,536 pairs. At `d = 13`, with the windows cut to 16
letters, the least solution that is at least `2^255` lies between 2777
and 2778 times the upper end of the interval.

## The integer that starts the word, at a join

The test of the last section forgets where X comes from. This section
keeps the starting integer. *Report, not derived here.* No second
reader has read these arguments. They use no published estimate.

**Setting.** Take d with `0 < {alpha d} < 1/d`. There are infinitely
many such d, the denominators of the convergents of `alpha` from
below. For them `D_e/2^(a_e) = 6 * 2^({alpha d})`. Keep `a = a_e`,
`D = D_e`, `C = C_e`, `q = 2^a/D` and `I = [1, 1/(1 - 2q)]` as in the
last section, and put

    r = ceil(10M/d),     t_0 = 2M - 1 + L + r,     n = 2M - L - L' - r.

Fix a bound K. For each integer `1 <= N <= K` run the first `t_0`
blocks of the word. If they all succeed and the head U reached has
depth e, **keep** U. The **middle** is the next n blocks, at depth e,
with letters `w_0, ..., w_(n-1)`, and after it come the `L'` blocks of
the old window of `Z'`. For a weight j the test of the last section
allows, in each class of right words, one integer y in

    q^(-n) 2^(-j) (U + (C/D) I)     with     y = 2^(-((a-e)n+j)) U  modulo C.

A **true bridge** is a y that U reaches by n true blocks of weight j.
Theorem A is equivalent to this: for every K, at infinitely many of
these depths no kept U has a true bridge whose y makes the `L'`
blocks and reaches the depth `e + 1`. An integer with the word gives
such a bridge at every late depth. And if no integer up to K has the
word, each of them fails at some block, so at late depths no U is
kept.

**Statement (a): a cut near the left end decides a bridge.** Put
`k = floor(e log 3/log 6)`. Suppose that U makes k true blocks to a
head X, that y has `n - k` true blocks before it, back to a head V,
and that j minus the weight of those `n - k` blocks lies in `[0, k]`.
Then for large d, `X = V`, so the bridge is true. Also, if y has
`n - 1` true blocks before it and j minus their weight is 0 or 1, the
bridge is true.

*Argument.* Let i be the weight of the k blocks from U and l the
difference of weights. The two computations give
`X = (D/2^a)^k 2^(-i) (U + (C/D) F_1)` and
`V = (D/2^a)^k 2^(-l) (U + (C/D) R) - (C/D) F_2`, with `F_1, F_2, R`
in I, and `V = 2^(i-l) X` modulo C. So `V - 2^(i-l) X`, or
`2^(l-i) V - X`, is a multiple of C of absolute value at most
`(C/D) ((D/2^a)^k |I| + 2^k max I)`. Divided by C this is at most
`2^(k {alpha d}) |I| + 2^k max I/D`, and its upper limit is at most
`2^(log 3/log 6 - 1)`, below 1, because `|I| < 1/2`. So the multiple
is 0. X and V are odd, so `i = l` and `X = V`. For the second
sentence, pull y back over a whole word w of weight j and then over
the true past. The start found differs from N by
`2^s C delta/(G D^n)`, where `delta` is the difference of the two
sums of the middle, G is the product of the `D_f` of the past and s
its number of steps. `2^(e+1)` divides `delta` and
`|delta| <= D^(n-1) |I|`. So if `delta` is not 0 the start has a
denominator of at least `G D 2^(e+1)/|I|`. With `n - 1` true blocks
only one division by D is left, so the denominator is at most `G D`.
Hence `delta = 0`. ∎

**Statement (b): two blocks left unchecked admit false bridges.** At
every large d, for any past, any middle word of weight j and any right
word, there are positive integers N, U, V, y such that N makes the
whole past to U, V makes the last `n - 2` blocks of the middle and the
right word, y passes the test of the last section with the weight j,
and U fails its first middle block. The construction replaces the
first two blocks, with letters b and c, by the relation

    2^(2a+b+c) V = D^2 U + C (D + 2^(a+b) - 2^(e+1)),

and solves it with the past and the right word by the Chinese
remainder theorem. Modulo `2^a` it gives `v_2(D U + C) = e + 1`, below
a. Computed at `d = 12` with alternating letters: N, U, V, y have
4383, 4745, 4749 and 4836 bits, and the failing block has valuation 14
against `a = 18`.

**Statement (c): a signed sum that charges the starting integer.**
For a middle word put `lam_i = D/2^(a+w_i)`,
`tau_i = 1 - 2^(e-a-w_i)` and `Gam_i = prod_(k<i) lam_k`. With
`W_i = x_i + 1` for the heads `x_i` of the middle,
`W_(i+1) = lam_i W_i + tau_i`. For an integer vector
`v = (v_0, ..., v_n)` put `H_n = v_n`,
`H_i = v_i + lam_i H_(i+1)` and

    H(v) = H_0 = sum_i v_i Gam_i,     B(v) = sum_(i<n) tau_i H_(i+1).

Then

    sum_i v_i W_i = (U + 1) H(v) + B(v).                                                   (6)

(i) Every middle word has a vector with `|v_i| <= 63` and

    0 < H(v) <= 126 Gam_n/(64^(n+1) - 1).                                                  (7)

(ii) For large d, a true bridge from a kept U with `N <= K` has, for
every vector as in (i),

    B(v) = -(U + 1) H(v),     a number in [-2^(-M/2), 0).                                   (8)

(iii) So a word is excluded if, for some fixed `eta > 0`, at
infinitely many of these depths it has a vector as in (i) with
`B(v) >= 0` or `B(v) <= -eta`.

*Argument.* (i) The `64^(n+1)` sums `sum k_i Gam_i` with
`0 <= k_i <= 63` are different: at the last index where two differ,
multiply by the power of 2 and reduce modulo `2^a`. They lie in an
interval shorter than `126 Gam_n`. Two neighbours give v. (ii) Here
`lam_i > 3`, so for these vectors `H(v) < 1`, then `|H_i| <= 63/2`,
and `|B(v)| < 63 M`, below `2^(e-1)`. On a true bridge every `W_i` is
a multiple of `2^e`, so the left side of (6) is. Each multiplier of
the past is below 8, so `U + 1 <= 8^(t_0) (N + 3)`. With
`t_0 = (2 + o(1)) M` and `n = (2 + o(1)) M`, the number
`(K + 3) 8^(t_0)` times the right side of (7) is at most
`2^(-M/2)`, because `6 + 2 (log2 6 - 6)` is `log2(9/16)`, below
`-1/2`. So `0 < (U + 1) H(v) <= 2^(-M/2)`, the right side of (6) is
below `2^e` in absolute value, and it is 0. (iii) follows: if
`B(v) >= 0` the left side of (6) is positive, and if `B(v) <= -eta`
then `(U + 1) H(v) >= eta`. ∎

On a constant middle `B(v)` has the sign that excludes, so (iii)
gives the constant words again. **The open step.** The box principle
in (i) controls the one linear form `H(v)`. Nothing bounds `B(v)`
away from `-(U + 1) H(v)` on the one word that an integer would have.
On such a word every vector of (i) lies in the plane
`sum_i v_i W_i = 0`, and (8) holds exactly. A lower bound for the
negative value of `B(v)`, for some vector of (i), on every word, is
what is missing.

**Statement (d): one candidate for each starting integer.** Put
`l = floor(e/2)`. Run each `N <= K` for `n - l` blocks beyond `t_0`,
to a head X of depth e. Let R be the least non-negative residue of
`-D^l X/C` modulo `2^(a l)`. A true bridge needs R in `D^(l-1) I`,
and then

    y 2^i = (D^l X + C R)/2^(a l)     with y odd and i <= l,

and y must make the `L'` blocks and reach the depth `e + 1`. This is
one integer to test for each N, whatever the weight and the right
word. That the test fails for every `N <= K`, at infinitely many of
these depths, for every K, is equivalent to Theorem A. The reason is
that the sum of the last l blocks, divided by C, lies in `D^(l-1) I`,
which is inside `(0, 2^(a l))` for large d, and it is R modulo
`2^(a l)` for every weight.

**Statement (e): two depths give nothing more.** By (ii) of (c), each
vector v of (i) at a depth d gives a function
`N -> sum_i v_i W_i`, which is `I_v N + J_v` with `I_v > 0`, and a
positive integer `N <= K` with the word is a zero of all of them at
every late depth. The **two-depth statement** asks this, for every K
and infinitely many pairs of consecutive such depths: every word has
two vectors v and u, among those of the two depths, with
`I_v J_u - I_u J_v` not 0, or else the common zero of its vectors is
not an integer in `[1, K]`. The report proves that this is
equivalent to Theorem A, and stays so with one vector fixed at the
later depth. The reason is exact. Let m be the last index with `v_m`
not 0. For large d and an integer `1 <= N <= K`,

    sum_i v_i W_i = 0     if and only if     N makes the first t_0 + m blocks of the word,

up to the last `v_2(v_m)`, at most 5, of the e odd steps at the head
reached. So a vector that vanishes at a small integer says only that
the integer has the word that far, and a second depth adds the same
statement. What a common integer zero does force is a set of exact
identities on the letters: with `g = a - e`, for `0 <= c <= g`,

    sum_i v_i 2^(w_i + ... + w_(i+c-1)) = 0     and     sum_i v_i 2^(c - w_(i-1) - ... - w_(i-c)) = 0,

where the letters run into the two windows. One vector of (i) that
breaks one identity excludes the integer. On a word that an integer
has, every vector of (i) satisfies all of them, so their number gives
nothing. The false bridges of (b) are rejected by every vector of
(i).

## Rows across the change, and controls that pass every local test

This section expands the second report of the list at the top of the
page. *Report, not derived here.* No second reader has read these
arguments. The proofs in the work behind (a) and (b) are long. This
page gives each statement and the mechanism of its proof, and it does
not restate every step.

**The setting of (a).** Let `k = a_e - a_d`, which is 1 or 2, and let
u be the last old letter. The statements are for a change with
`k >= 1 + u`. The work calls a change *upward* when the last gap of
the new plateau is longer than the last gap of the old one. Every
upward change satisfies the condition, and the work shows that every
four consecutive changes of depth hold an upward one. The **ceiling**
is `3 M' + M'/e`, with `M' = 2M` the length of the new plateau. The
head that enters the new plateau has fewer bits than the ceiling at
every late change of depth of a positive integer with the word.

Take a window of old blocks before the change and new blocks after
it. Give the blocks weights `c_i`, with `c_0 = 1` at a chosen centre,
multiplied by `2^(b_i)` across an old block and by `2^(k+b_i)/3`
across a new one. With `Y_i = y_i + 1`, `S_i = c_i Y_i` and
`q = 2^(a_d)/D_d`, the block law is `q S_(i+1) - S_i = K_i`, where the
**tolls** `K_i` are `c_i` times a number that depends on the depth and
the letter of block i only. A **row** is a polynomial with
coefficients fixed by linear equations on the tolls. There are two of
each size n: `L_n`, with constant term 1 and
`sum_j L_(n,j) K_(r-j) = 0` for `1 <= r <= n`, and `R_n`, monic of
degree n with the same equations for `0 <= r < n`. Each row has a
numerator, `A_n` or `B_n`, the part of low degree of the row times
the series of the tolls on the new side. The **residual** of a row at
the true head `Y_0` of the centre is `Y_0 L_n(q) + A_n(q)`, or
`Y_0 R_n(q) + B_n(q)`. It is a ratio of two determinants:

    Y_0 R_n(q) + B_n(q) = (-1)^n q^n det(S_(i-j))_(0<=i,j<=n) / det(K_(i-j))_(0<=i,j<n),

and a like formula holds for `L_n`, with the first determinant
shifted by one place. A row is **kept** when it passes a test of height: the number
of bits it gains, less the size of its cleared values at q with their
odd common factor removed, exceeds the ceiling. A kept row forces its
residual to be 0 on a trajectory whose entering head is below the
ceiling.

**Statement (a).** Centre the window at the last old head, with
`m + 1` old blocks and `m - 1` new ones. Let `n_1` be the number of
consecutive letters 1 just before u when `u = 0`, and 0 when `u = 1`.
Let `n_0` be 1 when `k > 1 + u`, and otherwise 1 plus the number of
letters 0 at the start of the new plateau. Put `l = n_1 + n_0 + 1`.
For every m with `m >= l + 1` and `m = 1` modulo l that fits the two
plateaus, the residuals of the two rows have the exact 2-adic
valuations

    d + (a_d + 1 + u) m     for the first row,     d + a_d (m - 1)     for the second.

So neither residual is 0, on any trajectory with odd heads of the
right depths. Hence one kept row at such an m excludes the change. For
two such sizes `m < m'` the values that the first rows predict for the
head entering the new plateau differ by a rational of 2-adic valuation
exactly `d + (a_d + 1 + u) m - a_d - u`. At a late change of a
positive integer with the word, `n_1 + n_0` is `O(M/d)`, so such m
exist all along the window.

*Mechanism.* Divide the entry at offset i by `2^(d + (1+u) i)`. On the
old side the result is a unit exactly at the offsets `-n_1, ..., -1`,
and on the new side exactly at `1, ..., n_0`. So both determinants
reduce modulo 2 to band matrices of width l. Such a band matrix is
invertible at the sizes 0 and 1 modulo l, by an argument on the
periods of a vector of its kernel. So the determinants are units after
the scaling, and the scaling gives the valuations. ∎

**Keeping a row is not forced.** The statement needs a kept row, and
nothing supplies one. Computed, on two whole plateaus: at `d = 10`,
`e = 11`, with the old word `0011111101111010` and the new word
`01010000110010101110111101000011`, the 64 rows of the charts centred
at the first new head all fail the test, the best by 50.7 bits. Here
`l = 3`, and the sizes of the statement are 4, 7, 10 and 13. At each
of them the better of the two rows, by the test or by a sharper bound
of the same work, still fails by 62.3, 38.7, 27.9 and 20.7 bits. Yet the
least head that enters this new word and leaves it at the depth 12
has 507 bits, against a ceiling of `98.90...`. So the rows do not see
an entrance that is far too large, and no bound for the cost of a row
follows from a large entrance. At `d = 9`, `e = 10`, with the words
`01101000` and `1101001100101101`, all 32 rows centred at the first
new head fail, and a row of the statement at `m = 7` passes a
sharper bound by 5.2 bits. The same work reports that an exact search
found no entering head below the ceiling at the depths 7 to 14, over
all words. That is a finite fact.

**Statement (b): three controls.** Each is a family of positive
integers that passes a test built from part of the data.

- *Every letter of a decoder that reads real sizes, and the weight.*
  Let x enter a plateau of depth d and z enter the next one. With
  `G = D^M`, P the power of 2 of the word and `R = G - P`, the number
  `t_0 = 1 + {P (z - x)/R}` and the rule
  `t_(i+1) = (D t_i - C)/2^(a+b_i)`, with every `t_i` in `(1, 2)`,
  read the letters back. A true plateau returns to `t_0` after M
  letters. For any positive x and any first `M - 3` letters, one of
  the endings `001`, `010`, `100` has a positive integer z that passes
  every letter and the weight and does not return.
- *The lattice of all toll congruences.* Fix the first r and the last
  r letters and the weight of a plateau. The differences of the sums
  of the tolls over the words allowed have the exact common divisor
  `C D^r 2^(s+a)`, with s the number of steps of the first r letters.
  At every late depth there are positive boundary integers, each
  joined to the next by true blocks on about `M/d^3` letters at both
  ends of the plateau, of height below the multiplier of the plateau
  times `2^(32M/(d(d+1)))`, whose sum of tolls lies in that lattice
  and inside the convex hull of the true sums, while no word gives
  it: the head before the last r letters is a multiple of 3, and a
  true block never ends at a multiple of 3.
- *Two short windows.* Any p old letters and q new letters with
  `p + q <= (1 - eps) M'/(alpha e)` have a positive boundary integer
  below `2^(M')` with those blocks true on both sides: the two
  congruences have a modulus Q with `2Q` below `2^(M')`, and the
  solution between Q and `2Q` serves. So short windows at a change of depth admit integers
  smaller than the multiplier of any whole plateau. And if all the
  residues are translated by one number, every word fails at some
  translate, even one that agrees with 0 on about M low binary
  digits. The untranslated residues carry the information.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|A fourth control of the same work is on a page of its own, with its argument: for arbitrary words, one sequence of positive boundary integers with true blocks on about `M/(4 alpha d)` letters on each side of every change of depth, which no plateau takes from one integer to the next; a second reader judged that it stands]].

The work also has an identity that goes the other way. At the jump
that the two windows force, if the reading at 2 of the next word
succeeds and the four heads involved have `O(M)` bits, then the two
residues of the bridge between the windows agree exactly. So the local
tests are consistent on a true trajectory, and no contradiction comes
from them alone.

**Statement (c): a word whose rows at one degree are expensive.** Let
`k_0, l_0 >= 2` be coprime, `n = k_0 + l_0`, and take a word that
begins `(0^(k_0) 1^(l_0)) (0^(k_0) 1^(l_0 - 1) 0) b`, with b any
letter. Then every non-zero pair of integer polynomials `(Q, P)` of
degree at most n whose contact with the series of the word is at
least `2n + 1` has

    (2^(k_0 l_0) - 1)/((2^(k_0) - 1)(2^(l_0) - 1))     divides     Q(0).

So the coefficient charge `h_N(Q)` of the proof of
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486]]
is at least `log2` of that number at `N = 2n + 1`, which is of order
`n^2` when `k_0` and `l_0` are close. So no bound for the charge at
this degree that holds for every word is of smaller order.

*Argument.* Put `A(z) = sum_(i<k_0) z^i + z^(k_0) sum_(i<l_0) (2z)^i`
and `F(z) = 1 - 2^(l_0) z^n`. The series of the word agrees with `A/F`
through degree `2n - 1` and differs at degree `2n` by
`eps = -2^(2 l_0 - 1)`. So a pair as above satisfies

    F P - Q A = eps Q(0) z^(2n),

since both sides have degree at most `2n`. A and F are coprime: at a
root of F, `(1 - z)(1 - 2z) A = -z (1 - z^(k_0))` and `|z| < 1`. So
`Q(0)` is not 0. Put `H_0 = 2^(k_0 l_0) - 1`, choose c with
`c n = 1` modulo `k_0`, and `t = 2^(-l_0 c)` modulo `H_0`. Then
`t^(k_0) = 1` and `F(t) = 0` modulo `H_0`, so `H_0` divides
`(1 - t)(1 - 2t) A(t)`. The two factors have the greatest common
divisors `2^(l_0) - 1` and `2^(k_0) - 1` with `H_0`, and these are
coprime. So the quotient divides `A(t)`, and the identity at
`z = t` gives the statement, because `eps` and t are units. ∎

The divisor is on file in two other places, for the word without the
changed letter.
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|Clause (e) of L13507 puts it on a coefficient of the numerator of every row outside the multiples of the period row]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|an October page puts it on the leading coefficient of the numerator of a complementary row]].
What the changed letter adds is that the divisor lands on `Q(0)`,
which the charge of L13486 reads. Other windows and other degrees of
the same word can be cheap, and the word is not claimed to have a
small positive integer.

## Closed routes

Each report here closes one way of using (1) and (2). *Report, not
derived here.* No second reader has read these arguments.

**A proof must use that the exponents of 2 rise by `a_d` or `a_d + 1`
at each block.** The argument above uses three things about the terms
of `B_-` and `B_+`: their number, their real size, and the size of
their parts prime to 6. Those three do not suffice. Prescribe the
whole new window v and the last `r = floor(M/(2d))` letters of the old
window. With the depth e at the end of v, these fix one class modulo
`m' = 3^(dr) 2^(s(v)+e+1)`, of `(5 alpha/2 + o(1)) M` bits, between
`2M` and `4M`. Take Z in `[m', 2m')` in that class. It lies in (2),
its r old blocks and its L new blocks are true blocks, and the first
`2r` terms of the old sum match it modulo `3^(dr)`. Now fill the rest
of the ternary precision in `2 (L - r)` steps of about `d/2` ternary
digits. If the sum matches Z through j digits and the next step has g
digits, add a term `3^(j+i) 2^(-k)`, with i the number of digits
already right in that step and k chosen with

    2^(-k) = (Z - sum)/3^(j+i)     modulo 3^(g-i),

which is possible because 2 generates the units modulo every power of
3. Then k can be taken above `alpha (j + i)` by less than `3^g`, which
is `o(M)`, so each term lies in `(0, 1]`. The result is a sum of at
most `2L` terms, each a power of 3 over a power of 2, that matches Z
modulo `3^(dL)`, while the new side is the true `B_+`. Every quantity
the argument used is as small as on a true word. The exponents k were
chosen freely. On a legal old window they must rise by `a_d` or
`a_d + 1` from one block to the next. Any extension to all words has
to use that.

**Two rational approximations and the abc conjecture.** Take the abc
conjecture in the form `max(|A|, |B|, |C|) <= c_eps rad(ABC)^(1+eps)`
for coprime `A + B = C`. Put `xi_- = A_d(u)/2^(s(u))` modulo
`3^(dL)` and `xi_+ = -A_e(v)/D_e^L` modulo `2^(s(v))`. Consider this
hypothesis on a word: there are `K` and `eta > 0` such that at
infinitely many changes of depth there are fractions `a/b` and `c/e'`
with `b` a power of 2, `e'` a power of 3, `log2(b e') <= K M`, both of
absolute value at most `M 2^(6M)`, and precisions
`t <= dL`, `s <= s(v)` with

    a/b = xi_-  modulo 3^t,     c/e' = xi_+  modulo 2^s,     Delta = e' a - b c  not 0,
    alpha t + s >= 6M + 2 log2 |Delta| + eta M.

The report states and proves two things. First, the abc conjecture and
this hypothesis together exclude a positive integer with the word: for
such an integer put `X = b Z - a` and `Y = e' Z - c`, so that
`3^t | X`, `2^s | Y` and `e' X - b Y = -Delta`, and apply the
conjecture to this sum of three terms. Second, the abc conjecture
itself shows that the hypothesis fails for most words. For every old
window u, the share of the new windows v that admit it is at most
`c_K M^4 2^(-l)` with `l = floor(eta M/(8 (a_e + 1)))`. The reason is
that two fractions which serve two new windows with a common beginning
can be subtracted. Their difference keeps almost all of the precision
at both primes and costs one bit in `Delta`, and then the inequality
of the first part excludes the second fraction. So one infinite word
defeats the hypothesis for every K and `eta`, by choosing at each
depth a beginning that no fraction serves. With the conjecture of Lang
and Waldschmidt on linear forms in logarithms in place of abc, the
factor 2 before `log2 |Delta|` becomes 1 and the same two statements
hold. Without any conjecture the share is still small when
`log2 |Delta|` is allowed to be `o(L)` only. The report leaves one
case untested: a denominator `b` that also holds a power of one prime
between 5 and `2^(2L)` that changes with the depth.

**A residue test at the change of depth.**
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/ternary_past_rows|A page beside the October pages has this report with its derivation]].
Integer vectors W that cancel the last `ceil(8M/d)` blocks of the
ternary past of a plateau satisfy `sum_j W_j y_(M-j) = 0` on a
trajectory of integers, where `y_M` is the boundary integer and
`y_(M-j)` the head j blocks before it. Reducing modulo `2^(a_d)`,
where the heads are known, gives the test
`sum_j W_j + (2^d/(3 C_d)) W_0 = 0` modulo `2^(a_d)`. The barrier: for
every large d the letters of the plateau can be chosen so that every
such W passes the test, and so that all of them agree with the true
later letters through `floor(M^(1/5))` binary digits. One infinite
word does this at every late depth. So the test excludes nothing by
itself. On the words of the barrier a different test, by size,
excludes a positive integer, so they are not candidates for a
positive integer either. No second reader has read the barrier.

**One polynomial in the boundary integer.** The idea: cover the
`2^(2L)` pairs of windows by families, and for each family find a
non-zero polynomial P with coefficients in `Z[1/6]`, of any degree,
that takes values in `Z_3` on the 3-adic ball of every old window of
the family, values in `Z_2` on the 2-adic ball of every new window,
and has absolute value below 1 on the real interval
`2^(2M-1) <= Z <= M F`, with F as in the first section. Then `P(Z)`
is an integer below 1 in absolute value, so Z is a root of P.
The balls are

    (A_d(u) + D_d^L Z_3)/2^(s(u))     and     (2^(s(v)) (2^e - 1 + 2^(e+1) Z_2) - A_e(v))/D_e^L.

Let `N(d)` be the least number of families that such polynomials can
cover, with no check of the roots, and W the length of the interval.

*Statement.* `log2 N(d) = log2 W/(alpha d) + O(1 + M/d^2)`. So at
least `2^((2/alpha - o(1)) L)` polynomials are needed, at any degree,
and `2/alpha` is `1.26...`. For the wider interval (2) the exponent
is `(3/alpha + o(1)) L`.

*Argument.* Lower bound. Let a family have the sets of old and new
windows `U_0` and `V_0`, and put `t_- = L - log2 |U_0|` and
`t_+ = L - log2 |V_0|`. Choose a window of the family at random and
then a point of its ball at random. Two old windows that first differ
j letters before the change give points whose difference has
valuation exactly `d j` at 3, because the two letters of a block give
different residues modulo 3. Two new windows that first differ after j
letters give a difference of valuation exactly `s_j + a_e` at 2. A
given string of j letters has at most `2^(L-j)` completions, so the
number of common letters has mean at most `t + 1`. So for every
algebraic number `x`, the mean of `v_3` of the random point minus `x`
is at most `d (t_- + 1) + 1/2`, and the mean of `v_2` is at most
`(a_e + 1)(t_+ + 1) + a_e`. Factor P of degree m over an algebraic
closure. The values of P are integral, so the mean valuations of
`P` are at least 0, which bounds the denominator of the leading
coefficient c: `|c| >= 2^(-m B_0)` with
`B_0 = alpha d t_- + (a_e + 1) t_+ + O(d)`. By Chebyshev's inequality
the largest value of `|P|` on an interval of length W is at least
`2 |c| (W/4)^m`. So a polynomial with all values below 1 needs
`t_- + t_+ > (log2 (W/4) - O(d))/max(alpha d, a_e + 1)`. A family has
at most `2^(2L - t_- - t_+)` pairs, which gives the lower bound.
Upper bound. Fix the r old letters and the t new letters nearest the
change, with `r + t = 1 + floor(log2 W/min(alpha d, a_e))`. The
boundary integers of the family lie in one class modulo a number Q
above W. With `z_0` the member of the class nearest the middle of the
interval, `(X - z_0)/Q` serves. There are `2^(r+t)` such families. ∎

So an auxiliary polynomial in Z buys `O(d)` bits at the two primes
for each root and pays about M bits for each degree in the real
interval, whatever its degree. The upper bound shows what is left in
this form: one integer `z_0` for each family, the candidate of the
earlier sections. A polynomial in two heads of one trajectory is not
covered by this statement.

**The signed sum behind the count of pairs.** The first report of the
list at the top of the page counts the triples `(u, v, Z)` with Z in
the interval `2^(2M-1) <= Z <= M F` that satisfy (1) with the depth e
asked at the end of v. Call that number `N_d`. Finite Fourier
inversion on the circle of period `Q_v = 3^(dL) 2^(s(v)+e+1)` writes
`N_d` as a sum over frequencies k. The term `k = 0` is the average
over all translates of the interval,
`mu_d = 3^L W/(3^(dL) 2^(a_e L+e+1))`, which is `2^(-c M)` with
`c > 1.83` along the depths where `{alpha d}` reaches a new least
value. The work proves two things. First, at one translate, for each
new window at most `2^((0.421955 + o(1)) L)` old windows have a
solution, along those depths, and the same with the two sides
exchanged. This is the count of the first report: the constant is
`kappa_* - 1`, with `kappa_* = C_*/(2 alpha)` as in the list at the
top of the page. A second reader judged this count correct as
written; the rest of this paragraph was outside that reading.
Second, for every large d with `{alpha d} < 1/16`, keep in each group
only the frequencies k with `gcd(k, Q_v) < 2^(3L/2)` and call their
signed sum `S_d`. Then

    |N_d - S_d| < 2^(-L/40).

So `N_d` is the integer nearest to `S_d`, and `S_d < 1/2` at
infinitely many such depths would give Theorem A. No bound for `S_d`
is known. A bound by absolute values is impossible: a translate of
the interval that holds the solution of one pair changes the phases
only and gives a count of at least 1.

One natural way to finish is closed by an exact computation at
`d = 12`, the first depth with `{alpha d} < 1/16`. Group the
frequencies by the powers of 3 and of 2 in their order, so that the
group of index `(i, j)` holds the frequencies that see i old letters
and j new letters. At `(8, 8)` the count of the projected solutions is
positive, and the three groups `(9, 8)`, `(8, 9)` and `(9, 9)` have
count 0. So the frequencies that are new in one direction contribute
the negative of the `(8, 8)` value each, and the frequencies that are
new in both directions contribute it with the sign plus. Its size is
between 0.67570 and 0.67571 times `mu_d`. So "every mixed block of
frequencies has a contribution that is not positive" is false, and an
induction on such blocks does not hold.
