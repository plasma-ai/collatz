---
name: theory/models_computation/L17_tag_system_equivalence/_proof
desc: |
  Proof of L17 (tag system equivalence): per-phase inductions for
  the even and odd segment inventories, segment composition with an
  exhaustive halt-location analysis, and the T/C orbit interleaving
  decomposition for the charter bridge.
tags: []
sources: []
created: 2026-07-23T16:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L17_tag_system_equivalence/_proof

[[theory/models_computation/L17_tag_system_equivalence/_index|..]]

***

Throughout, D is the 2-tag system P(a) = bc, P(b) = a, P(c) = aaa
over {a, b, c} with the halting convention of the statement: a word
of length < 2 is halted; otherwise one step deletes the first two
symbols and appends the head symbol's production at the tail.

## Clause (i): even segments

Let n = 2m with m >= 1.

**a-phase.** By induction on k: after k steps (0 <= k <= m) the word
is a^(n-2k) (bc)^k. The base k = 0 is the start word. For k < m the
word has n - 2k >= 2 leading a's, so the step reads head a, deletes
aa, and appends bc: a^(n-2(k+1)) (bc)^(k+1). At k = m the word is
(bc)^m: the a-phase closes after m steps.

**b-phase.** By induction on k: at step m + k (0 <= k <= m) the word
is (bc)^(m-k) a^k. For k < m the word begins b, c; the step deletes
both and appends P(b) = a: (bc)^(m-k-1) a^(k+1). After m further
steps the word is a^m = a^(T(n)). Total step count 2m = n.

**Side conditions.** Every a-phase word has length n = 2m >= 2. The
b-phase word at step m + k has length 2(m-k) + k = 2m - k, which for
the pre-step indices k < m is >= m + 1 >= 2 -- so no halt occurs
strictly inside the segment. No intermediate word is pure-a: a-phase
words with k >= 1 and b-phase words with k < m contain b. (For m = 1
the end word is a^1, which is halted; that is the composition's base
case in clause (iii), not a premature halt.)

## Clause (ii): odd segments

Let n = 2m + 1 with m >= 1.

**a-phase.** As in (i): for k < m there are n - 2k >= 3 leading a's,
and the same induction gives a^(n-2k) (bc)^k; after m steps the word
is a (bc)^m.

**Pivot step (step m+1).** a (bc)^m = a b c (bc)^(m-1) since m >= 1.
The step reads head a but deletes the two distinct symbols "ab" --
the only step of the segment whose two deleted symbols differ -- and
appends bc: c (bc)^(m-1) bc = c (bc)^m. The c now at the head was
exposed by deletion, not produced; it is what drives the tripling
phase.

**c-phase.** By induction on k: at step m + 1 + k (0 <= k <= m) the
word is c (bc)^(m-k) a^(3k). For k < m the word begins c, b; the
step deletes both and appends P(c) = aaa:
c (bc)^(m-k-1) a^(3(k+1)). After m such steps the word is c a^(3m).

**Final step (step 2m+2).** c a^(3m) with 3m >= 3 begins c, a; the
step deletes both and appends aaa: a^(3m-1) aaa = a^(3m+2). And
(3n+1)/2 = (6m+4)/2 = 3m + 2, so the endpoint is a^(T(n)). Total
step count m + 1 + m + 1 = 2m + 2 = n + 1.

**Side conditions.** Lengths are 2m+1 >= 3 through the a-phase and
at c (bc)^m, then 2m+1+k in the c-phase, then 3m+1 >= 4 at
c a^(3m) -- all >= 2, so no halt occurs strictly inside. Every
intermediate word contains b or begins with c, so none is pure-a.

## Clause (iii): composition

For n = 1 the start word a^1 has length 1 < 2: halted at 0 steps,
checkpoint list (1), matching the statement (the empty sum of seg).

For n >= 2, clauses (i)/(ii) give: the run from a^n reaches
a^(T(n)) in exactly seg(n) steps, halts nowhere strictly inside the
segment, and visits no pure-a word strictly inside the segment.

**If some n_j = 1** (r minimal): each n_j with j < r is >= 2 by
minimality, so the segments for n_0, ..., n_(r-1) compose. The run
reaches a^(n_r) = a^1 after the sum of seg(n_j) (j < r) steps,
visiting pure-a words exactly at the segment boundaries
a^(n_0), ..., a^(n_r), in orbit order. At a^1 the system is halted,
and the halting word is exactly "a". Note that a segment can end at
a^1 only via an even segment with m = 1 (that is, T(2) = 1): odd
segments end at a^(3m+2) >= a^5.

**If no n_j = 1:** every n_j >= 2 (T maps {2, 3, ...} into
{1, 2, ...} and 1 is excluded by assumption), so the composition
continues indefinitely: for every j the run is defined for at least
the sum of seg(n_i) (i < j) >= 2j steps, and the run is infinite.

**Exhaustiveness of the halt location.** A halt can occur only at a
word of length < 2. By the side conditions of (i)/(ii) no such word
occurs strictly inside a segment; segment boundaries are the
checkpoints a^(n_j) with n_j >= 1, and a^(n_j) is halted iff
n_j < 2, i.e. n_j = 1 (n_j = 0 is unreachable since T maps positive
integers to positive integers). So the two cases above are
exhaustive and exclusive: the run halts iff some n_j = 1.

## Clause (iv): charter bridge

Write O_T(n) and O_C(n) for the T- and C-orbits of n (including n).
The C-orbit is exactly the T-orbit with the value 3v + 1 inserted
after each odd orbit value v: for even v, C(v) = v/2 = T(v) (no
insertion); for odd v, C(v) = 3v + 1, which is even, and
C(3v + 1) = (3v + 1)/2 = T(v). By induction along the orbit this
interleaving decomposition identifies O_C(n) as O_T(n) together
with the inserted values {3v + 1 : v odd, v in O_T(n)}, each
inserted value even. Since 1 = 3v + 1 has no solution v >= 1, no
inserted value equals 1; hence 1 is in O_T(n) iff 1 is in O_C(n).

## Corollary

By (iii), D halts from a^n iff 1 is in O_T(n); by (iv) this holds
iff 1 is in O_C(n). The Collatz conjecture in the charter convention
is therefore equivalent to: D halts from a^n for every n >= 1.

QED.

## Remarks

**Remark 1 (attribution).** The simulation is De Mol's (2008,
section 2.1 of the held manuscript, PDF pp. 7-8): the three-symbol
system T_C (alpha -> cy, c -> alpha, y -> alpha alpha alpha; renamed
a, b, c here), the unary encoding alpha^n, the two parity displays
ending at alpha^(n/2) and alpha^(3m+2), and the printed counts of n
tag steps per even input and n+1 per odd input (p. 8). What the
paper asserts correct is a reduction of the map it names C, its
charter map (p. 5): Theorem 2.1 is stated for C, the prose says one
iteration produces alpha^(C(n)), and the support is a one-paragraph
scanning explanation (p. 8). Its odd display lands on alpha^(3m+2),
the value of the map it prints as C-prime (p. 6) and never connects
to T_C; it states the terminal condition as reaching the word alpha
(p. 8); and it never applies its general halting rule (p. 2: append
the head's word, then delete v symbols; halt below length v) to T_C
or treats n = 1. Source proofs are not verified here. The
re-derivation is therefore load-bearing for the area: the halting
convention and step order are pinned and applied to D, the
shortcut-vs-charter distinction the paper leaves implicit is made
explicit, the per-phase word inventory (not in the paper) is the
input to the reachability invariant of L18, and the printed counts
are proved as first arrivals with side conditions and composed over
the orbit, which is what makes D a step-counted implementation of T.

**Remark 2 (where the content sits).** The three joints a reader
should press are the pivot step of (ii) (the head is read before the
two distinct symbols "ab" are deleted), the exhaustiveness argument
of (iii) (a halt strictly inside a segment is excluded by the length
inventory, not by fiat), and the non-vacuity of (iv)'s proof (the
interleaving decomposition is stronger than the bare iff and is what
the machine evidence checks). All three are covered word-by-word by
`evidence/main.py`.
