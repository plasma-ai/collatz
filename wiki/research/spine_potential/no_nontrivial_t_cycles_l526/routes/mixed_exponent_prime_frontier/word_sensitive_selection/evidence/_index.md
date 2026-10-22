---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/evidence
title: Exact evidence for word-sensitive selection
desc: |
  Deterministic integer and rational checks of local Taylor
  certificates, periodic residuals, full-gcd transfer, coprime
  terminal cells, long block powers, legal-state capacity,
  repeated factors, block commutators, bounded digit carries, integer
  return defects and overlapping channels.
  Negative controls and complete finite remainders accompany
  the qualified family theorems. Uniform
  extraction for unrestricted words remains open.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# Exact evidence for word-sensitive selection

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/evidence/main.py|main.py]]: ...

***

The author evidence uses integer arithmetic, exact rational coefficients,
and modular inverses. It has no external mathematical dependency.
The standard-library checker uses the repository's `Checker` harness
only for reporting.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/evidence/main.py
```

The full default run is expected to take a few seconds. It runs all
checks; there is no reduced quick mode. Failed obligations return a
nonzero exit even under `python -O`.

The retained input `assets/controls.json` specifies the channel bits,
flips, terminal words, exact numerical witnesses, conductor
factorizations, and expected orders. The four-block construction is
specified in the mathematical pages and implemented directly in the
checker. Factorizations and primality in the small retained cells are
checked by trial division, not probabilistic tests.

The input `assets/structural_controls.json` retains the unequal-block
prototypes, overlap patterns, exact full-conductor witnesses and
selected-power orders. `util/structural_selectors.py` implements
their checks and is called by the same entry point. All required
inputs are retained; no scratch discovery output is read.

The inputs `assets/repeated_factor_controls.json` and
`assets/balanced_block_controls.json` retain the literal factors,
rotation-code intervals, de Bruijn bits, mechanical block counts,
original numerator and gcd values, exact valuations and selected
orders. Their matching helpers under `util/` are called by the
same entry point. The mechanical floor rule and cyclic-factor
constructions are specified on the owning pages.

The input `assets/carry_combination_controls.json` retains the complete
permutation comparisons, the positive 17-letter obstruction word,
prescribed signed pairs, exact multipliers and selected-power orders.
Its helper `util/carry_combinations.py` evaluates every rotation
directly as well as by the recurrence. It checks the complete pair
domain of the obstruction and the specified finite certificates,
without searching for or assuming an all-word extraction theorem.

The input `assets/bounded_digit_controls.json` retains bounded digit
vectors, exact zero collisions, their dual carries, fixed-point anchor
minima and the base-four boundary. Its original control words are read
from `assets/carry_combination_controls.json` where named; the two new
words, all new masks and three saturation-family parameter pairs are
retained in the new input. The helper
`util/bounded_digits.py` checks the actual unequal branch matrix,
least common denominators, the full-gcd identity and the stated finite
boxes. No private artifact or discovery output is read.

The input `assets/integer_potential_controls.json` specifies the exact
path lengths, future-window lengths, valuation-jump parameters and CRT
transport exponents. `util/integer_potentials.py` replays the actual
unit-forcing integer rows, all neighboring valuations and the prescribed
windows. No potential coefficients are fitted, and no floating-point
logarithm is evaluated. These open paths are never treated as cycles.

The input `assets/integer_return_controls.json` retains the canonical
integer returns, both forcing signs, selected-power orders, two negative
defects, finite-envelope output and modular controls. It names existing
words in `assets/carry_combination_controls.json` and retains the two
new words in full. `util/integer_returns.py` recomputes every integer
branch, the exact original gcd, the complete size remainder and the
declared congruence classes using integers and rational arithmetic.

The helper `util/order_floor_controls.py` retains the complete bounded
order census in its source and reuses the actual words from
`assets/carry_combination_controls.json`. It checks every positive
conductor cell with \(2\le A\le200\) for an order of 2 at most
\(A+73\), independently certifies each reported order, and checks
the exact signed 2-adic and 3-adic quotient identities. The same-cell
comparison retains all prime components. These finite checks certify
neither the two-log source theorem nor an unbounded order floor.

Coverage is finite and explicit:

- All positive compositions at \((6,10)\) and \((4,8)\), and the
  fixed coalescing-torsion and attained-twin controls.
- The three primitive words at \((45,75)\), every prime-power
  component, and the orders of 2, 3, and both carrier coordinates.
- The two larger lifting controls at \((u,v)=(6,49)\) and
  \((12,13)\), using the named primes only. Their conductors
  need not be factored. Orders are checked both at the full
  conductor powers and at the selected powers 49 and 13.
- Every binary channel choice at \((u,v)=(2,3)\), every single
  bit flip, and every pair with one flip in each channel: 1536
  configurations. Configurations are not independent necklaces.
- The general legal-prefix construction at all 34 cells with
  \(3\le k\le12\), \(k+2\le a<2k\), and \(\gcd(k,a)=1\):
  all four blocks, their coefficient-width hypothesis, and their
  terminal mismatch at periods \((2,3)\) and \((3,5)\).
  The terminal size estimate is tested on all 35 positive instances.
- Every nonconstant sequence of four of the small base blocks:
  252 coefficient-width and whole-gcd checks.
- All 32 zero-residual binary channel choices at \((2,3)\),
  with exact complementary-factor valuations; the lifted
  \((2,25)\) control selecting 25 from the original \(5^3\)
  component; and one legal three-channel construction at
  \((k,a)=(5,8)\), with periods \(2,3,5\).
- All 32 legal blocks in the wider \((217,347)\) alphabet,
  whose coefficient range exceeds \(2^{347}+3^{217}\).
  The specified five indicator channels of periods \(2,3,5,7,11\)
  define a word at \((501270,801570)\). Its original numerator
  is evaluated by exact periodic sums, and its whole gcd,
  selected 5-adic deficit and orders modulo 5 and 25 are checked.
- All 32 channel choices followed by \((1)\) in the coprime
  cell \((19,31)\), with the exact whole-gcd mismatch identity.
- A terminal-word control with a nonunit multiplier, where
  \(v_5(B)=v_5(N)=2\) and \(v_5(\rho)=0<v_5(\Delta)=3\),
  including orders at the selected power 5 in the new quotient.
- The exact endpoint and derivative bound in the general-base
  terminal comparison at \(K=2048\). This does not verify the
  cited L328 source input.
- The complete remaining terminal parameter domain \(kuv+1<2048\)
  specified on the terminal-transfer page: 53,733 positive-base
  cells, of which 53,671 have positive completed conductor.
  Each is closed for **all** binary channel choices by its
  exact maximum-numerator envelope. The minimum integer
  ratio of conductor to envelope is checked to be 30.
- The unequal-block identities on the retained original words,
  with every prime of the common cell \((17,27)\), selected and
  full-power orders, a true lift selecting 25, and a nonunit
  multiplier at 13. The small \((6,10)\) controls retain both
  original factors, and the attained twin defeats a sign-blind
  strengthening of the size test.
- All positive prototype words at \((5,8)\) and \((7,11)\)
  for the maximum-numerator envelope, followed by the complete
  177-pair parameter domain \(A<256\) on the unequal-block page.
  The check bounds every choice of the prototypes. The minimum
  integer ratio is 11 at \((m,n)=(2,1)\). The exact large-range
  comparison at 256 and its derivative bound are also checked;
  this does not reverify L328 or its source.
- The 14 retained prototypes, every ordered pair, and counts 1
  through 7: 9604 literal-word checks, including 980 zero-mismatch
  cases, 4333 positive conductors and 320 positive nonzero cases
  with both counts at least six. Integer powers check the geometric
  bound and \(g<K2^{37A/39}\). A primitive proportional-cell
  control and an attained zero-mismatch control test the missing
  determinant and necessary primitivity hypotheses. The exact
  endpoint at \(A=4096\) and the derivative constants are checked;
  the cited source proofs and computational inputs are not verified.
- Legal-state capacity on all block sequences of lengths 1 through
  4 over the six positive \((3,5)\) prototypes; lengths 1 through
  6 over the two \((2,3)\) prototypes; and lengths 1 through 4 over
  the four wide blocks: 2020 exact orbit, denominator, order,
  interval and spacing checks. Repeated \((6,10)\) and attained
  negative-cycle controls retain the full conductor and sign.
- The two full-period 12-block capacity controls at \((132,216)\),
  with whole gcds 1 and 5 and selected primes 5 and 7. The second
  saturates 5. Their selected valuations, actual orders and the
  \(D_3\) selection condition are checked without factoring the
  large completed conductor.
- The complete finite legal-state reduction for all 35 positive
  prototypes in cell \((5,8)\). All odd candidate entrances in
  the proved interval and every block are checked; the sole edge
  is \(73\mapsto71\) with coefficient 437, and the graph has
  no cycle. The four wide blocks have no eligible entrance in
  their interval. These computations close arbitrary-length
  words over the specified alphabets by the owning page's finite
  reduction. A nine-coefficient positive-array counterexample
  verifies that the legal-itinerary hypothesis cannot be dropped.
- The variable-cell capacity bound on all 232 primitive exponent
  words among block sequences of lengths 1 through 7 over the two
  retained contracting prototypes. The coprime \((27,44)\) control
  checks every conductor factor, the selected 601-adic deficit,
  and the actual orders of both block ratios.
- The complete finite graph for the 41-block union of cells
  \((3,5)\) and \((5,8)\): all actual itineraries at candidate
  entrances are checked, and the eight eligible edges have no
  output that is an eligible entrance. Label-primitivity and
  expanding-block controls test both scope boundaries. All
  16 possible cuts at \((17,27)\) fail the two-part contracting
  condition, using integer bit lengths rather than logarithms.
- Every binary sequence of lengths 2 through 10 at base pairs
  \((X,Y)=(4,3),(8,9),(32,27)\): 6132 denominator-order
  identities and 15780 proper-divisor rigidity checks. For every
  divisor, amplitudes \(1,5,7,25,35,6,30,-126\) give 175296
  exact period-loss checks, including removal of their 2- and
  3-parts. A nonbinary counterexample marks the digit hypothesis.
- The two overlapping-period words in cell \((36,60)\), their
  complete conductor factorizations, distinct selected primes,
  original gcds and orders. The lift at periods \((125,10)\)
  selects 25 from a conductor with 5-adic valuation 4 and checks
  orders modulo 25 and 625.
- All four legal blocks in the wide \((11,18)\) alphabet, and
  its primitive \((132,216)\) word with periods 4 and 6. Its
  coefficient range exceeds \(2^{18}+3^{11}\); the selected
  5-adic deficit and actual orders are checked.
- The first contracting returns of both \((17,27)\) controls,
  including their original denominators and singleton capacities;
  and the six-state return cycle of the \((66,105)\) switching
  word, with its exact interval width and capacity three.
- Every positive composition of \(A\) into \(K\) parts for
  \(2\le K\le7\), \(K\le A\le2K\): 4704 words. Every
  pair of positions and every matching factor length less than
  \(K\) is checked for the two smooth divisions, nonvanishing
  when primitive, original whole-gcd divisibility, cell envelope,
  and the local valuation rule at every conductor prime. All
  rotations are also evaluated directly. The domain includes
  both conductor signs and nonprimitive zero mismatches.
- The repeated-factor same-cell selections at 5 and 71; the
  genuine nonunit lift selecting 25; separated occurrences;
  the original \((6,10)\) conductor; and the attained twin.
  Selected and full-power orders are checked in the actual
  quotient. Exact endpoints and power comparisons check the
  two-fifths and logarithmic-length consequences, without
  verifying their L328 or period-floor source inputs.
- Both primitive rotation codes at \((1004,1592)\), with
  distinct selections at 5 and 13. Their certified expansion
  envelopes, all 116-letter factors, exact longest repeated
  factors and strict original-gcd comparisons are checked.
  Neither has a two-fifths repeat. A retained binary de Bruijn
  word of order seven checks every binary length-seven factor,
  the expanded word's unique block phase, its absence of the
  proposed logarithmic repeat, and its separate capacity-one
  exclusion. The unbounded relaxed counterfamily has a proof
  on the mixed-expansion page; this instance corroborates it.
- Balanced block orderings on all ordered pairs of the six
  retained prototypes and all coprime counts 1 through 6:
  828 exact common-prefix, commutator and whole-gcd checks,
  including 414 unimodular cells and 138 zero commutators.
  The original \((71,113)\) words select 5 and 19 differently;
  the proportional-cell \((65,104)\) control selects 13 and
  checks the necessary nonunit correction and orders modulo
  13 and 169. The positive coprime \((8,13)\) control has an
  actual unimodular gap but retains \(g=7\), checking why the
  balanced ordering cannot be replaced by counts and a unit
  multiplier. The original \((6,10)\) control retains 5 while
  selecting 59; the attained twin reaches \(g=D=|T|=139\)
  in this same commutator construction.
- Every prototype in cells \((5,8)\) and \((7,11)\) for the
  commutator envelope, then all 30 coprime positive-conductor
  count pairs with \(8m+11n<128\). The minimum conductor is
  checked to be 5077565 at \((2,1)\), exceeding the envelope
  441936. This closes that finite remainder for every prototype.
  The exact endpoint and derivative constants for \(A\ge128\)
  are checked separately; L328 is not reverified.

- Five actual block-permutation comparisons, including the unbalanced
  and balanced \((8,13)\) pair, the \((66,105)\) switching word
  and both \((17,27)\) return-collapse controls. Every adjacent
  swap keeps its actual prefix and suffix weights, and the total
  is compared with direct numerator subtraction.
- All 136 pairs of the primitive positive word on the permutation
  page: 81 distinct normalized values, with minimum 6505951 greater
  than conductor 5077565. This exhaustive check establishes that
  particular word's single-pair size obstruction. The prescribed
  two-pair combination gives \(N=8443\); a same-cell control instead
  gives \(N=215\), retaining 5. Their selected primes, 5 and 71,
  have exact numerator valuations zero and the stated minimal orders.
  A duplicate pair value is tested to ensure that its zero combination
  is rejected, including under optimized Python.
- The combination formula and complete pair values for the original
  \((6,10)\) control, attained twin and genuine nonunit lift at
  \((75,125)\). The certificates are respectively \(N=5\),
  \(N=D=139\), and the retained integer with
  \(v_5(N)=2,v_5(\mu)=1,v_5(\rho)=1<v_5(D)=3\).
  Selected and full-power orders, and the exact whole-gcd formula,
  are checked without discarding unselected conductor components.
- The normalized-difference gcd on every retained combination word,
  compared with the exact original gcd and exponent-difference bound.
  The explicit word \((1,1,1,4)\), with rotated numerators
  \((65,121,205,331)\), checks the real extra factor:
  \(D=47\), \(g=1\), but the normalized-difference gcd is 7.

- Both complete binary boxes at \((17,27)\), each with 131072
  vectors and distinct sums, and their retained \(N=7\) and \(N=5\)
  certificates. The exact multipliers, selections at 5 and 71,
  numerator valuations and minimal orders are checked. The \(g=5\)
  word has no binary collision, so its bounded collision-denominator
  lcm is 1 and leaves a genuine cofactor 5.
- The complete binary boxes of the original \((6,10)\) control,
  attained twin, positive collision word \((1,1,1,3,1,3)\), and
  short-span word \((1,1,1,1,4)\). They have respectively 64,
  112, 63 and 32 distinct values. The positive collision word's
  complete ternary box has 729 vectors and 665 values. Every fiber
  is checked, including its injection into the original quotient
  and the denominators of differences from its representative.
- The two retained zero collisions, their exact dual carry vectors,
  denominator 5 or 139, and rejection as strict certificates. The
  base-four control \((1,3,1,2)\) has \(g=1\) and an integer
  zero-sum carry, checking the sharp coefficient restriction.
- The nonunit lift at \((75,125)\), using only the four binary
  vectors on positions 0 and 3. Its exact valuation subtraction
  selects 25; both selected and full-power orders are checked.
  No full binary box at length 75 is enumerated. Every fixed-point
  anchor in each retained word is checked, including the two
  positive \((17,27)\) size failures and the attained twin.
- All positive compositions with \(2\le K\le5\) and
  \(K\le A\le2K\): 348 words, both signs and nonprimitive
  words included. Both full digit boxes are checked, comprising
  9368 binary and 67500 ternary vectors. Every fiber obeys the
  claimed bound and quotient injection, and every member is
  compared with a representative through the exact dual carry.
  These checks corroborate the algebraic proof, not unrestricted
  collision extraction. Exact endpoint and monotonicity arithmetic
  for \(K\ge512\) checks the conditional dissociation bound;
  the L328 and period-floor source proofs are not checked.
- The positive primitive saturation family at \((u,v)=(2,3)\),
  \((8,9)\) and \((16,17)\), with exact original gcds and
  all boundary and intermediate states. The first full binary
  box has 262144 vectors, 202912 values and maximum fiber 7.
  The other two boxes are not enumerated: the exact span and
  divisor bounds certify binary fibers larger than \(2^{120}\)
  and \(2^{635}\). This checks instances of the page's unbounded
  failure of a word-only exponential distinct-value estimate.


- The integer-potential obstruction at window lengths 1, 2 and 4,
  and run lengths 1, 2, 7 and 32: 24 exact paths with 252 edges,
  including the endpoint windows and accumulated 2-adic and 3-adic
  valuations. Eighteen exact one-step jumps retain all neighboring
  valuation costs. Every binary transition word at these window
  lengths is realized on two inputs of a fixed-valuation arithmetic
  progression: 44 words in total. The CRT transport check uses all
  these words, both signs and exponents 2, 4 and 12, giving 264
  exact rows. No path is claimed to close. The unbounded obstruction
  follows from the page's families and coefficient inequalities.

- The canonical integer return on the two \((17,27)\) words,
  the original \((6,10)\) control, both signs of the attained
  twin, and the \((75,125)\) lifting control. Every integer
  branch and all 129 rotations are checked. The selected powers
  5, 71, 59 and 25 have exact numerator valuations and minimal
  orders, including the full \(5^3\) power. The whole gcd is
  checked without discarding complementary components. The actual
  twin and the trivial positive cycle retain zero defects.
- The exact \(165\to167\) path, whose positive total conductor
  has half-return defect \(-1\). Its first shortcut coefficient
  dip is separately checked to be 2, with actual descent there;
  it is not a coefficient-stopping counterexample. The separate
  \(257\to263\) control has defect \(-3\), distinct states,
  and every state prime to 3; it too descends at first dip 2.
- Every positive-conductor cell with \(2\le K<512\) and
  \(K<A<2K\), using the proved maximum-numerator envelope:
  54038 cells, with maximal ratio \(1121/6656\) at \((5,8)\).
  This is the complete reduced finite part of the qualified
  all-word return-size theorem. The analytic tail's endpoint
  and monotonicity arithmetic are checked separately. The
  source proof behind L328 is not reverified.
- Both forcing signs on all 348 positive compositions with
  \(2\le K\le5\) and \(K\le A\le2K\), giving 696
  independently replayed integer paths and their first lifts.
  Complete parameter classes modulo every \(1\le m\le64\)
  are checked on the six named controls, 384 congruences in all,
  against direct enumeration of every parameter residue. Feasible
  classes also give explicitly replayed nonclosing paths whose
  every state exceeds 1000 and is prime to 3. The retained 5/25/125
  and 5/59/295 controls check multiplicities and the omitted component.
- The fixed-modulus counterfamily at moduli 1, 5, 25, 59, 295,
  1001 and 1555200. Its primitive word, exact original gcd 1,
  explicit least lift, distinct states prime to 3, and modular
  endpoint matching are checked.
  Arbitrarily large paths and the all-modulus statement follow
  from the displayed formulas, not from these seven instances.

Negative controls preserve the point of each hypothesis: a zero
residual can saturate the large component; two parallel residual
terms do not give a nonzero determinant; omitting the complementary
factor loses part of the original gcd; the terminal cell does not
give \(q^d=1\); and an attained twin is not excluded.
The additional controls show that the unequal-block mismatch can
lose a geometric factor, that primitive arbitrary switching cannot
be replaced by occurrence counts, and that two equal-period channel
sums can cancel through the full original \(5^2\) component.

The infinite-family proofs, asymptotic saturation statement, and
general transfer identities are on the owning pages. Most checks
corroborate those arguments on a finite domain. The exhaustive
small-terminal, unequal-block, balanced-block and integer-return remainders,
and the finite-state alphabet checks, are additionally
load-bearing finite parts of their qualified family theorems; each
prose argument reduces its unbounded parameters to precisely the
declared domain. None of these checks proves
the missing structural extraction for unrestricted integral words.
