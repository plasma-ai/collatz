---
name: research/models_computation/denominator_realization_l108/doors/generalized_word_classes
desc: |
  Dormant door: the one interface assumption. (iv-b) consumes the
  certificate-word definition as an interface — a word is a parity
  PREFIX of the covered integer's orbit with the exact validity
  inequality 3^(a_p) < 2^|p|. If a consumer generalizes the word
  class (non-prefix words, relaxed validity, richer alphabets),
  (iv-b) must be re-derived against the generalized definition;
  (i)-(iii) are class-independent and survive any such change.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/denominator_realization_l108/doors/generalized_word_classes

[[research/models_computation/denominator_realization_l108/doors/_index|..]]

***

**Dormant** (an interface watch, not a gap).

**The assumption.** Parts (i)-(iii) are statements about the
integers d(j, a) = 2^j - 3^a and quantify over exponent pairs and
lattices directly — no word class enters. Part (iv-b) is different:
it derives length > K and ones >= K from the definition of a valid
certificate word as the length-j T-parity PREFIX of the covered
integer's orbit with validity 3^{a_p} < 2^j. Both ingredients are
used exactly: prefixhood makes (iv-a) bite on the word (the orbit's
first K steps are the word's first K letters), and the exact
inequality turns 1^j into a contradiction.

**What would reopen it.** A consumer that generalizes the word
class: words that are not orbit prefixes (e.g. windows starting
mid-orbit), a relaxed validity condition (3^{a_p} <= 2^j, or a
margin), or annotations keyed on richer alphabets. Each change
invalidates the (iv-b) derivation as written and requires
re-deriving the length/ones forcing — or exhibits a family that
covers the ladder with bounded ones, which would break (iv-c) for
that class while leaving (i)-(iii) untouched. Until such a consumer
exists, the assumption is a flag on the statement, not work.
