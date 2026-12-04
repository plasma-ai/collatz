---
name: research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests
title: "Finite polynomial comparison tests"
desc: "Exact construction searches for short native dividends, repeated-window redundancy, delayed-overlap rank-one examples and a bounded recurrence screen."
created: 2026-10-28T17:21:24Z
updated: 2026-10-29T15:34:49Z
---

# Finite polynomial comparison tests

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence/_index|evidence/]]: Rerunnable exact repeated-window, polynomial-comparison, delayed-overlap and recurrence first tests.

***

These are exploratory finite tests of source-sensitive comparisons for the
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|binary integer clock]].
They prove neither uniform source-height separation nor positive-integer
exclusion. Every replay retains its own positive integer source and the native
coset 106 modulo 115. Sources chosen for distinct finite words are not spliced
into a single orbit. All checks are author checks, with no independent tier.

Put P=243, Q=128, R=115 and u=Q/P. A legal word satisfies
Q y_(i+1)=P y_i+R e_i with e_i in {0,1}. For length N, let
F(X)=sum e_i X^i and d=floor(3N/4). The tests construct integer A,B of
degree at most d with BF-A divisible by X^N. They verify the coefficient
norm H of B, the evaluations U=P^d B(u), V=P^d A(u), and the dividend
D=P y U+R V. In every checked comparison Q^N divides D and D=-2U modulo R.
The short-comparison bound is H<=(N+1)^2. Signs U>0,V>=0 or two distinct
evaluated ratios certify a nonzero dividend in the tested cases; universal
existence of such certificates remains open.

## Reproduction and exact input scope

The [[research/models_computation/annular_gluing/coupled_payment/original_bank/comparison_algebra|complete comparison algebra]]
states the short-relation consumer and its one-point source exception.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|module and weighted-price construction]]
adds exact structural repairs while leaving uniform nonzero selection open.

Run `uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence/main.py`.
The single-threaded suite uses less than 4 GiB. It recomputes every reported
search and independently checks each returned polynomial by integer arithmetic.
Its temporary JSON products are disposable. The required 42 word/source pairs
are read by relative path from the existing binary-clock
`evidence/assets/height_minima.json`; this suite uses them as witnesses and
does not certify their minimality. Additional exact inputs are the fixed seeds
and explicit families in the retained scripts.

- `attack_separation.py` checks all 42 witnesses and 300 binary words of lengths
  8 through 42 from Python's Random(7107), constructing one native CRT source
  per word. It verifies 169403 split-window congruences and the exact collapse
  of every split to Q^L dividing the original state difference. Its 112
  past-residue checks identify the least representative only under the stated
  size condition. The resulting repeated-window bounds do not establish GH on
  any of the 42 witnesses.
- `pade_separation.py` uses the same 42 witnesses and 64 words of lengths
  8 through 64 from Random(7119). A rational kernel generates an integer
  sublattice; LLL, basis vectors and pairwise sums/differences supply candidates.
  This is not exhaustive search of the coefficient box. All 106 returned
  positive comparisons have H<=(N+1)^2; the largest H is 869. Cancellation,
  signs, native dividend classes and coefficient inequalities are checked
  exactly. The all-zero word of length 243 with y=63*128^243 and
  B=243X-128 gives U=V=D=0; division by that common factor repairs this
  particular comparison to B=1,A=0.
- `press_pairs.py` tests the same 106 words. It finds 103 pairs with nonzero
  evaluated determinant; the other three comparison spaces have evaluation
  rank one with short positive fallbacks. For the explicit word
  e_i=[i=0 mod 10]+[i=1 mod 11], 0<=i<84, the full comparison space has
  rank one, so a pair cannot be required universally. Its rational generator
  has numerator 1+2(X+...+X^10) and denominator
  (1-X^10)(1+...+X^10), positive at u with denominator norm 20. No
  20-term state repeats in the prefix, and coefficient 100 is 2. A separate
  screen of binary seeds of length 2r, r=1,...,7, retains 1235 exact
  order-r recurrences binary through 4r+4 terms. None has a negative value
  at u. The 461 cases already satisfying r(r+3)/2 observed binary terms
  pass further exact continuation. This finite screen alone proves no
  universal continuation rule.

The controls replay native 3n-1 cycles through 5 and 17 and 5n+1 cycles
through 13 and 17. Their odd lap times are 2,7,3,3 and their D values are
4,2224,-36,-48. Repeated laps have unbounded unit cost; nonzero D is not a
bank. The construction supplies no payment for arbitrary later renewals,
censored paths or terminal liabilities of the full Collatz sketch.
