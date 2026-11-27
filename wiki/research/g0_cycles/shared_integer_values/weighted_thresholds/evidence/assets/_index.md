---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets
desc: Literal control cycles, exact context and closure words, collective cut witnesses, and an ordinary-prefix affine antichain input.
tags: []
sources: []
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/assets

***

`cases.json` specifies the literal multipliers, offsets and ordered
vertices of the eight controls. Its two tuple cases specify the exponent
word or its repository-relative location, positive and negative indices,
cut and width, smooth modulus, rank and valuation expectations, record
comparisons, and transport and lift outcomes. Indices and ranks start at
zero; `arity` is the number of distinct values on each side of the cut.
`cut` counts the low values and `width` counts all retained values.

The large word is the existing file
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`.
The small word is explicit in `cases.json`. The checker reconstructs both
cycles from their words, reduces the common denominator, and checks the
literal rows; expected outputs do not stand in for those checks. Decimal
interval endpoints are read as exact rationals.

The controls include the trivial unit cycle, both specified negative
cycles, both multiplier-five cycles, the two offset-five cycles and the
offset-59 cycle. Their actual integer clearings and their rational unit
normalizations are kept distinct.

`closure_words.json` retains six literal exponent lists:

| Key | Role |
|---|---|
| `mismatch17` | A conservative-scale rectangle with no paired valuation mismatch. |
| `zero12` | An at-scale binary exact zero, of repeated-pair block form. |
| `complement30` | A complementary block zero outside every repeated-pair form. |
| `coarse37` | An ordinary 27-to-23 prefix whose closed rational source defeats one-period coarse overflow. |
| `patch306` | A two-sided ordinary patch at 31 surviving short local thresholds and all pair core tests. |
| `bridge1277` | A high bridge defeating every independent transported interval test at the specified logarithmic budget. |

These are literal witnesses obtained by finite word construction and
search, not stored success reports. Their denominators, values,
primitivity, residues, intervals, zeros and nonzeros are recomputed.
The last object also retains its ordinary forward and inverse paths
as inputs; the checker verifies each row and its occurrence at the
corresponding end of the word. No discovery randomness is needed to
check any witness. All list positions start at zero.

`affine_words.json` retains two additional 15601-state words as literal
exponent lists, named `excursion_left` and `excursion_right`, with their
explicit six-value certificates and one mixed-sign rectangle. They were
obtained by finite word construction and search; verification reads
these exact lists, with no randomness or search-log dependency. The
`large_original` entry references the existing adaptive-arity word and
specifies its collective six-value certificate without duplicating it.
Certificate residues and intervals are obligations to recompute, not
stored successful outcomes.

Its `shadow63` entry retains the 37-row ordinary prefix from 31 to 53,
its listed values, the whole word with 25 appended exponent-one rows
and a final exponent 17, and two explicit subsets in the chosen
ordinary-sum fibre. The full fibre count and its extremal slopes are
recomputed from the prefix. All cycles, roots, continuation failures and
shared-vertex equations are checked from these mathematical inputs.

`coupling_words.json` retains seven explicit cut witnesses on four
ordinary-prefix words, specifying each seed, length, anchor, support,
modulus and integer weight. These were obtained by exact finite searches;
their verification reconstructs the words and cuts directly. Its boundary
input names the ordinary prefix from 31, its complete finite subset
domain and two compact tails, (8817,5160) and (9482,5549). The tails
give primitive closed sources with (K,E)=(8855,14035) and (9520,15089);
their respective gcds are 35 and 1. No search is needed to rebuild them.
The listed finite counts and denominator sizes are obligations to
recompute. The completion inputs name cuts on three controls already
held in `cases.json`, with exact normalized values and unchanged moduli.
