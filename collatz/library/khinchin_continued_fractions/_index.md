---
name: library/khinchin_continued_fractions
title: "Khinchin (1964): Continued Fractions"
desc: |
  Khinchin, Continued Fractions, University of Chicago Press 1964 (Phoenix
  edition, translated from the third Russian edition of 1961): the
  elementary convergent theory five corpus proofs cite -- Theorem 2 (the
  determinant identity), Theorems 8, 9, 12 and 13 (position, error bounds
  and growth of the convergents), Theorem 17 (convergents are best
  approximations of the second kind) and Theorem 19 (Legendre's
  criterion), read on the page images of the held 1964 copy; no proof
  verified.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:42:29Z
updated: 2026-09-09T20:42:29Z
---

# Khinchin (1964): Continued Fractions

[[library/_index|..]]

[[library/khinchin_continued_fractions/khinchin_continued_fractions.pdf|khinchin_continued_fractions.pdf]]: ...

[[library/khinchin_continued_fractions/theorem_12|theorem_12]]: Theorem 12 (page 13): for continued fractions with natural elements,
q_k >= 2^{(k-1)/2} for arbitrary k >= 2, so the denominators of the
convergents grow at least geometrically.

[[library/khinchin_continued_fractions/theorem_13|theorem_13]]: Theorem 13 (page 15): for all k >= 0, |alpha - p_k/q_k| >
1/(q_k (q_{k+1} + q_k)), the lower bound that supplements Theorem 9,
under the convention excluding a last element equal to 1.

[[library/khinchin_continued_fractions/theorem_17|theorem_17]]: Theorem 17 (page 26): every convergent is a best approximation of the
second kind (page 24: c/d != a/b and 0 < d <= b imply |d alpha - c| >
|b alpha - a|), the sole exception being alpha = a_0 + 1/2 with
p_0/q_0 = a_0/1; Theorem 16 (page 24) is its converse.

[[library/khinchin_continued_fractions/theorem_19|theorem_19]]: Theorem 19 (pages 30-31): every irreducible rational fraction a/b with
|alpha - a/b| < 1/(2 b^2) is a convergent of alpha -- Legendre's
criterion, proved from Theorem 16.

[[library/khinchin_continued_fractions/theorem_2|theorem_2]]: Theorem 2 (page 5): for all k >= 0, q_k p_{k-1} - p_k q_{k-1} = (-1)^k,
with the order -1 convergent p_{-1} = 1, q_{-1} = 0 of the remark on
page 5; the recursion (7) of Theorem 1 is its input.

[[library/khinchin_continued_fractions/theorem_8|theorem_8]]: Theorem 8 (page 9): the value of a convergent infinite continued
fraction is greater than any of its even-order convergents and less than
any of its odd-order convergents; Theorem 4 (page 6) is the finite
statement behind it.

[[library/khinchin_continued_fractions/theorem_9|theorem_9]]: Theorem 9 (page 9): the value alpha of a convergent infinite continued
fraction satisfies |alpha - p_k/q_k| < 1/(q_k q_{k+1}) for every k >= 0;
for a finite fraction the same holds for k < n, with equality at
k = n - 1.

***

## Source and access

A. Ya. Khinchin, *Continued Fractions*, The University of Chicago Press,
Chicago and London, 1964, Phoenix Books paperback (the copyright page
adds "This book is also available in a clothbound edition from The
University of Chicago Press"). Translated from the Russian by Scripta
Technica, Inc.; English translation edited by Herbert Eagle, Brown
University; Library of Congress Catalog Card Number 64-15819; "© 1964 by
The University of Chicago. All rights reserved. Published 1964. First
Phoenix Edition 1964." The same page records the Russian lineage, "First
Russian edition published 1935. Third edition published by the State
Publishing House of Physical-Mathematical Literature, Moscow, 1961", and
the translated preface to the third edition (signed B. V. Gnedenko) says
that edition reprints the text "without change except for brief remarks
of a bibliographic nature", marked in the body by his initials (B. G.).
Theorems are numbered consecutively through the book, and sections 1-16
run across its three chapters: Chapter I, Properties of the apparatus
(sections 1-4, pages 1-15); Chapter II, The representation of numbers by
continued fractions (sections 5-10, pages 16-50); Chapter III, The
measure theory of continued fractions (sections 11-16, pages 51-94;
index on page 95).

The inspected copy is an OCR-layered scan (FineReader) of the 1964 Phoenix
paperback from the Internet Archive item
[khinchin-continued-fractions](https://archive.org/details/khinchin-continued-fractions)
(file "Khinchin - Continued Fractions.pdf"), 112 PDF pages. Held as
[khinchin_continued_fractions.pdf](khinchin_continued_fractions.pdf):
2,931,622 bytes, SHA-256
`9fc6553d8987c0e63f4d5902b238e68c71d6a1a16282c03a316655b572591a33`. The body's
printed page n sits on PDF page n + 14 (printed page 3 on PDF page 17). The text
layer garbles displayed formulas, so every statement below was read on the page
image. The pages read carry no usage notice beyond the copyright line quoted
above. The Dover reprint (1997) and the Russian editions were not inspected;
every theorem number, section number and page here is the 1964 Chicago
edition's.

## Digest and reading status

Chapter I develops the formal apparatus for finite and infinite continued
fractions [a_0; a_1, a_2, ...] with convergents p_k/q_k: the recursion
p_k = a_k p_{k-1} + p_{k-2}, q_k = a_k q_{k-1} + q_{k-2} (Theorem 1, (7),
page 4, valid for k >= 1 with p_{-1} = 1, q_{-1} = 0), the determinant
identity [[library/khinchin_continued_fractions/theorem_2|Theorem 2]]
(page 5) with its corollary p_{k-1}/q_{k-1} - p_k/q_k =
(-1)^k/(q_k q_{k-1}) (9), the alternation of even- and odd-order
convergents (Theorem 4, page 6, for positive elements from a_1 on), the
value of a convergent infinite fraction between them
([[library/khinchin_continued_fractions/theorem_8|Theorem 8]], page 9),
the upper error bound
[[library/khinchin_continued_fractions/theorem_9|Theorem 9]] (page 9),
the convergence test Theorem 10 (page 10), and, once the elements a_1,
a_2, ... are natural numbers and a_0 an integer (section 4, page 12, with
finite fractions ending in 1 excluded), the irreducibility of every
convergent (Theorem 11, page 12), the growth bound
[[library/khinchin_continued_fractions/theorem_12|Theorem 12]] (page 13),
intermediate fractions and mediants (pages 13-15) and the lower error
bound [[library/khinchin_continued_fractions/theorem_13|Theorem 13]]
(page 15). Chapter II represents real numbers by continued fractions
(Theorem 14, page 16: unique, finite exactly for rationals) and treats
best approximations: best approximations of the first kind are
convergents or intermediate fractions (Theorem 15, page 22), best
approximations of the second kind (defined on page 24) are convergents
(Theorem 16, page 24), and every convergent is one
([[library/khinchin_continued_fractions/theorem_17|Theorem 17]], page 26);
section 7 gives the order of approximation, Theorem 18 (page 30: one of
two consecutive convergents satisfies |alpha - p/q| < 1/(2 q^2)),
Legendre's criterion
[[library/khinchin_continued_fractions/theorem_19|Theorem 19]] (pages
30-31) and the 1/(sqrt(5) q^2) theorem (Theorem 20, page 31); sections
8-10 (general approximation theorems, algebraic irrationals, quadratic
irrationals and periodicity) and Chapter III (the elements as functions
of the number, Gauss's problem and Kuz'min's theorem, average values)
were not read beyond their headings.

The corpus consumes the elementary convergent theory, for theta = log_2 3
or a general irrational alpha, on five proofs.
[[theory/g0_cycles/L3_cycle_product_identity/_proof|L3's proof of (iv)]]
applies Legendre's criterion as "Khinchin, Continued Fractions, Theorem
19", exactly the printed Theorem 19.
[[theory/g0_cycles/L5_real_relaxation_barrier/_proof|L5's Step 2]] cites
"ch. I" for |q_j alpha - p_j| < 1/q_{j+1}, the alternation around alpha
and q_j -> infinity: Theorems 9, 8 and 12 (pages 9 and 13).
[[theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's part (iv)]] cites
"ch. I" for p_j q_{j-1} - p_{j-1} q_j = (-1)^{j-1}: Theorem 2 with its
two terms exchanged.
[[theory/g0_cycles/L46_records_are_rungs/_proof|L46's conventions]] cite
"sec. 4-6" for the sign pattern of e_j = q_j theta - p_j, the strict
decrease of |e_j|, the recurrence e_{j+1} = a_{j+1} e_j + e_{j-1} and the
unimodular basis matrix; in the inspected edition the sign pattern is
Theorems 4 and 8 (sections 2-3), the recurrence is Theorem 1's (7) and
the unimodularity is Theorem 2 (section 2), the strict decrease is not a
separately numbered statement of sections 1-7 (Theorems 9 and 13 bound
|e_j| above by 1/q_{j+1} and below by 1/(q_{j+1} + q_j)), and section 6
contains none of these facts.
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235's
Theorem BA]] (|q alpha - p| >= |q_n alpha - p_n| for 1 <= q < q_{n+1}),
proved on the page, adds that "Theorem 17 is the textbook statement"; the
printed Theorem 17 covers 0 < d <= q_n with strict inequality and the
trivial exception alpha = a_0 + 1/2, and the range q_n < q < q_{n+1} is
not part of its statement. On the research side
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
quotes Borda's divisibility form of Legendre's theorem with "Khinchin,
Continued Fractions, p. 30", the page on which Theorem 19 begins, and
[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/attack_theorem_ba_repair/_index|attack_theorem_ba_repair]]
records L235's proof as "the classical argument (Khinchin, Continued
Fractions, Thm 17) re-derived in full". The name alone appears elsewhere
for other results: the "Khintchine" singular-number and dimension-one
statements on
[[research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement]]
and
[[research/spine_potential/g1_tower_kill_l527/leads/compactified_sag_gauge/_index|compactified_sag_gauge]],
and the "metric Lévy/Khinchin results" of
[[research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p2_cf_sunit_citations|p2_cf_sunit_citations]],
cite no statement of this book.

**Read status: claims checked.** Theorems 1, 2 and 4 with the remark and
corollaries of section 2 (pages 4-6), Theorems 8 and 9 (page 9), Theorem
12 (page 13), Theorem 13 (page 15), the definition of best approximations
of the second kind with Theorems 16 and 17 (pages 24 and 26) and Theorems
18 and 19 (pages 30-31) were read clause by clause on the page images of
the held 1964 copy; the consumers' citations agree with the print as
recorded above, with the range and section-pointer caveats noted for
L235 and L46. No proof was read for verification; sections 8-16 were not
read beyond their headings; the Dover reprint and the Russian editions
were not inspected.

## Extracted results

- [[library/khinchin_continued_fractions/theorem_2|Theorem 2: the determinant identity of consecutive convergents]].
- [[library/khinchin_continued_fractions/theorem_8|Theorem 8: the value lies between the even- and odd-order convergents]].
- [[library/khinchin_continued_fractions/theorem_9|Theorem 9: the upper error bound 1/(q_k q_{k+1})]].
- [[library/khinchin_continued_fractions/theorem_12|Theorem 12: geometric growth of the denominators]].
- [[library/khinchin_continued_fractions/theorem_13|Theorem 13: the lower error bound 1/(q_k (q_{k+1} + q_k))]].
- [[library/khinchin_continued_fractions/theorem_17|Theorem 17: convergents are best approximations of the second kind]].
- [[library/khinchin_continued_fractions/theorem_19|Theorem 19: Legendre's criterion]].
