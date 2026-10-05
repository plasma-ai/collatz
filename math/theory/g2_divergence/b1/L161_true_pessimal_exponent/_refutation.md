---
name: theory/g2_divergence/b1/L161_true_pessimal_exponent/_refutation
desc: |
  The refutation of the headline as stated: Lemmas R1 and R2 and the
  witness at 13 -> 17, extracted per the corpus's refutation-file law.
tags: []
sources: []
created: 2026-07-23T21:50:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/b1/L161_true_pessimal_exponent/_refutation

***

## 1. Refutation of the headline

**Lemma R1 (realized menus).** For fertile odd w, the admissible
backward shifts are exactly k0(w) + 2Z_{>=0} with k0(w) = 1 when
w == 2 (mod 3) and k0(w) = 2 when w == 1 (mod 3). No menu starts at
shift 4 or higher.

*Proof.* Fix k >= 1 and write n = (2^k w - 1)/3. Three conditions,
each automatic or a pure residue condition. Integrality: since
2 == -1 (mod 3), 2^k w - 1 == (-1)^k w - 1 (mod 3), so 3 divides
2^k w - 1 iff (-1)^k w == 1 (mod 3) -- for fertile w this holds
exactly when k is even (w == 1 mod 3) or exactly when k is odd
(w == 2 mod 3), i.e. on the full arithmetic progression
k0(w) + 2Z_{>=0} with k0(w) as stated. Positivity:
2^k w - 1 >= 2 * 1 - 1 = 1 > 0. Oddness: 3n = 2^k w - 1 is odd
(k >= 1 makes 2^k w even), and 3n odd forces n odd. So EVERY
divisibility-admissible shift yields a positive odd n, the menu is
exactly k0(w) + 2Z_{>=0}, and k0(w) in {1, 2}. (The evidence census
re-confirms the menu shape exhaustively for all fertile odd
w <= 10^6 with shifts up to 9 -- corroboration, not load-bearing.)
**Witness:** w = 13 (fertile, 13 == 1 mod 3): k = 2 gives
n = (2^2 * 13 - 1)/3 = 51/3 = 17, odd -- a genuine shift-2 backward
odd step. QED

The claim's fence prices shifts {4, 6, 8, ...} only. By Lemma R1
the realized worst-case (p = 2 parity forcing) menu is {2, 4, 6,
...}, with 2-of-3 sterility triples {2, 4, 6}, {8, 10, 12}, ...
(the fence of
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]], whose
restored reading is consumed here as the canonical inventory). So
the claim's inventory is not the faces-only technology of the map.

**Lemma R2 (the claimed f_min is an unrealized sub-inventory).**
For every placement P of the canonical fence and every z in (0, 1),
f_P(z) - (z^6 + z^8)/(1 - z^6) >= z^4 (1 - z^4)/(1 - z^6) > 0.

*Proof.* By the placement-minimum mechanism (section 2, applied to
the canonical triples), the canonical termwise minimum is
kill-smallest, f(z) = (z^4 + z^6)/(1 - z^6), so
f_P(z) >= (z^4 + z^6)/(1 - z^6) for every canonical P; and
(z^4 + z^6)/(1 - z^6) - (z^6 + z^8)/(1 - z^6)
= (z^4 - z^8)/(1 - z^6) = z^4 (1 - z^4)/(1 - z^6), positive on
(0, 1). QED

**Refutation.** L150 certifies the canonical pessimal crossing --
the any-placement FLOOR of the realized technology -- in
(407/1024, 51/128). The claimed bracket (293/1024, 147/512) lies
strictly below and disjoint from it (147/512 = 294/1024 <
407/1024). By Lemma R2 no realizable placement has generating
function f_min, so theta*_min is the crossing of an inventory the
map never realizes, and claim (ii)'s denotation -- "the TRUE
pessimal faces-only critical exponent" -- is false. The friendliest
placement consequence also falls: the realized kill-largest
placement f_3(z) = (z^2 + z^4)/(1 - z^6) is supercritical at 27/64
(certified M > 1.66 in the evidence), so the faces-only inventory
certifies no NO at 27/64 from the friendliest side, and
"bounded away from 27/64 at every placement" is unavailable as
stated. Refuted as stated. QED
