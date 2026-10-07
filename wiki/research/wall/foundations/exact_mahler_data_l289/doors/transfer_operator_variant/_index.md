---
name: research/wall/foundations/exact_mahler_data_l289/doors/transfer_operator_variant
desc: |
  Dormant door: the predecessor-sum (transfer) operator
  (Lf)(y) = f(2y) + 1_{2Z_2}(y) f((y-1)/3) admits the same exact
  Mahler treatment via the two-branch binomial transforms of (4d)
  -- backward orbit data in place of forward composition.
  Undeveloped: nothing downstream needs it, and the finite-window
  kill of L290 applies to its windows identically.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T21:04:40Z
---

# research/wall/foundations/exact_mahler_data_l289/doors/transfer_operator_variant

[[research/wall/foundations/exact_mahler_data_l289/doors/_index|..]]

***

**Status: dormant** (nothing wrong, nobody has pushed; no consumer
has asked).

**The approach.** The claim's operator U tracks forward composition
f o C. The dual bookkeeping object is the predecessor-sum operator

    (Lf)(y) = f(2y) + 1_{2Z_2}(y) f((y - 1)/3),

summing f over the C-preimages of y (every y has the even
predecessor 2y; y has an odd predecessor (y - 1)/3 exactly when
y - 1 in 3 (1 + 2Z_2), i.e. on a clopen set -- the indicator
placement follows the branch structure of C). The identical machinery
applies: expand each summand through the binomial transforms of the
claim's (4d) (the substitution y -> 2y through the binom(2y, m)
transform; the substitution y -> (y-1)/3 through the inverse-branch
analog), producing an explicit integer-matrix action on Mahler
coefficients with its own band and column structure.

**Why dormant.** No downstream consumer exists: the level-blindness
kill of
[[theory/wall/foundations/L290_mahler_windows_level_blind/_index|L290]]
applies to any finite window of L-data exactly as to U-data (a
finite Mahler window of Lf is still a finite Mahler window), so the
variant buys no new attack surface against the wall -- it would only
matter to a tail-functional program that wants transfer-operator
spectra rather than composition data. Opening this door means: work
out the L-matrix entries and band explicitly, and identify a
tail-functional (slope/spectral) consumer that genuinely needs
backward data.

**Literature, reference-only.** The van der Put functional language
of
[[../library/anashin_2011_van_der_put_automata/anashin_2011_van_der_put_automata.pdf|Anashin
(2011)]] (which 1-Lipschitz maps are finite-automaton functions,
read off their van der Put coefficients) and the companion 2006
ergodicity criteria are the held raw material for such a spectral
consumer; nothing here consumes them yet — the edge reciprocates the
shelf card's hook.
