---
name: research/wall/foundations/exact_mahler_data_l289/doors/transfer_operator_variant
desc: |
  Dormant door: the predecessor-sum (transfer) operator
  (Lf)(y) = f(2y) + 1_{2Z_2}(y) f((y-1)/3) admits the same exact
  Mahler treatment, the even branch through (4d)'s binom(2y, m)
  transform and the odd branch through an inverse-branch analog not
  yet worked out -- backward orbit data in place of forward
  composition.
  Undeveloped: nothing downstream needs it, and the finite-window
  kill of L290 applies to its windows identically.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T22:38:15Z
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
placement follows the branch structure of C). The same machinery
applies: expand the substitution y -> 2y through the claim's (4d)
binom(2y, m) transform, and the substitution y -> (y-1)/3 through an
inverse-branch analog of (4d)'s binom(3y+1, m) transform, which (4d)
does not supply, producing an explicit matrix action on Mahler
coefficients with its own band and column structure. Its
entries are 2-adic integers, not all rational integers: on the odd
branch binom((y - 1)/3, m) has Mahler coefficients in Z[1/3] (already
-1/3 at m = 1, y = 0).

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
