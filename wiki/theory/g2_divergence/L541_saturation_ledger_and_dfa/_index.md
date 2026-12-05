---
name: theory/g2_divergence/L541_saturation_ledger_and_dfa
desc: |
  L541 (the bounded-depth saturation ledger and DFA obstruction):
  proves the exact Kummer carry ledger and discounted conservation
  law (a), the bracket 0.694 < log2(phi) < 0.695 for the no-00
  language (c), the finite theorem that no odd u survives four
  successive triplings in that language (d), and the seam identity
  s_2(3x+1) = s_2(x) - Z(x) on the saturated stratum (e). Of the
  recorded two-gauge split (b), the Cesaro bound is proved as
  L785(b); its coboundary assertion and the identification of full
  positional saturation with the Fibonacci-counted no-00 language
  stay open. Map: T / Syracuse odd points.
tags: []
sources: []
id: L541
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, and let x_0,x_1,... be its successive odd points, so
  x_{i+1}=(3x_i+1)/2^{v_2(3x_i+1)}.  Write s_2(x) for binary digit
  sum, t_i=v_2(x_i+1), and c_i for the number of binary carries
  (with multiplicity by column) in the two-summand addition
  2x_i+(x_i+1)=3x_i+1.  Then: (a) the exact per-step ledger
  s_2(x_{i+1})=2s_2(x_i)+1-t_i-c_i and its discounted conservation
  law
  s_2(x_0)=sum_{i>=0}2^{-(i+1)}(t_i+c_i-1);
  (c) for odd x the canonical binary word is 00-free exactly when
  its word above the trailing depth block (the run of t(x)=v_2(x+1)
  ones) is, and phi=(1+sqrt(5))/2 satisfies
  0.694<log2(phi)<0.695<1; and (d) the finite DFA obstruction: no
  positive odd u has all five standard binary expansions
  u,3u,9u,27u,81u free of 00.  SEAM RIDER: the quoted ledger also
  prints "Om-Y=D+1-t" and defines none of Om, Y, D on any page of
  this corpus, so the display is UNDERDETERMINED -- multiple formal
  readings can be manufactured once composite statistics are
  admitted, and this claim therefore does NOT assert any of them to
  be the display's intended one.  What this claim does assert, on
  its own warrant and not as quoted content, is the distinguished
  reading (e) SEAM: for odd x whose binary word is 00-free -- the
  00-free stratum of clause (c) -- writing L(x) for bit
  length and Z(x) = L(x) - s_2(x) for the zero count,
  s_2(3x+1) = s_2(x) - Z(x), equivalently c = L(x) - t(x) + 1,
  equivalently the printed shape with Om = c, Y = s_2(x), D = Z(x):
  c - s_2(x) = Z(x) + 1 - t(x), i.e. the Kummer gauge satisfies
  s_2(x) - c = t(x) - 1 - Z(x) there.  The 00-free hypothesis cannot
  simply be omitted: x = 9 fails all four forms.  OPEN (not proved
  in this tree): the bounded-depth saturation ledger, quoted here
  at author-recorded standing, further asserts (b) the two-gauge
  split -- count-level near-saturation is a
  digit-sum coboundary and alone separates nothing, whereas an
  orbit with t_i<=B has the Kummer-gauge Cesaro upper bound
  limsup_{n->infinity} n^{-1} sum_{i<n}(s_2(x_i)-c_i)
  <= B-0.415 (the quoted display prints this as avg(s-c) <= B-0.415
  and does not say which reading of avg it intends; the limsup of
  the Cesaro means is the reading recorded here, and the quoted
  display does not determine it); and, completing (c), that full
  positional saturation is exactly the
  language whose binary word above the trailing depth block has no
  occurrence of 00, a Fibonacci-counted (golden-mean) language of
  occupancy exponent log2(phi)=0.694...<1 (the evidence counts the
  length-n no-00 words as F_{n+2} for n<=16 only).
  [map: T; odd points in Syracuse form; depth t=v_2(x+1);
  Kummer carries as defined above; 00-free means the canonical
  binary expansion has no adjacent zero bits]
status: proved
tier: 0
depends_on:
  - L325
created: 2026-07-26T00:00:00Z
updated: 2026-12-05T07:56:18Z
---

# theory/g2_divergence/L541_saturation_ledger_and_dfa

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L541_saturation_ledger_and_dfa/_proof|_proof]]: Proof of L541 clause (e), the seam identity: on the 00-free
(positionally saturated) odd stratum, s_2(3x+1) = s_2(x) - Z(x),
equivalently c = L - t + 1 and s_2 - c = t - 1 - Z.

[[theory/g2_divergence/L541_saturation_ledger_and_dfa/evidence/_index|evidence/]]: Exact evidence for L541: exhaustive carry-ledger checks,
discounted-prefix identities, the enumerated seam-convention
audit, Fibonacci and phi certificates, a complete finite
product-automaton proof of the four-triplings obstruction, and
finite corroboration of clause (e)'s seam identity through thirty
bits on the saturated stratum.

***

[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785]]
supplies a separate author-recorded proof of the scalar Cesaro fragment;
the positional recurrence and DRS gaps remain open.

**Significance.** This files the structured half of the saturation ledger, the
SAT input quoted by [[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]].
It separates a ledger gauge that telescopes from a positional gauge with a
genuine subcapacity language.  The golden-mean language supplies an exponent
gap, while the product DFA shows that exact positional saturation
self-destructs after four triplings.  The open step is not any of these finite
facts but the ledger's Cesàro-to-density upgrade: clause (e) supplies the
seam coupling exactly, and leaves the collapse hypothesis it would have to be
paired with untouched.

**Ledger convention.** The carry convention is pinned rather than guessed.
Kummer's digit-sum formula for adding \(2x\) and \(x+1\) gives
\[
  c=s_2(2x)+s_2(x+1)-s_2(3x+1).
\]
For odd \(x\), \(s_2(x+1)=s_2(x)+1-v_2(x+1)\), and deleting the factors of
two in \(3x+1\) does not change digit sum.  These two identities give the
per-step ledger exactly.  Iterating it for \(n\) odd steps gives the finite
identity
\[
 s_2(x_0)=\sum_{i<n}2^{-(i+1)}(t_i+c_i-1)+2^{-n}s_2(x_n).
\]
The remainder tends to zero because an odd Syracuse step is less than
\(2x+1\), so the bit length and hence \(s_2(x_n)\) grow at most linearly in
\(n\).  Thus the infinite conservation display is independently pinned even
though the wider saturation theorem remains unproved in this repository.

**Seam notation, honest disposition.** The quoted ledger states
`Om - Y = D + 1 - t` but defines none of `Om`, `Y`, or `D`, so no reading can be
attributed to it.  The display is not unsatisfiable, however: it is
underdetermined.  The bounded convention audit in the evidence leg refutes all
84 combinations on its stated list of primitive length/digit/carry/depth
statistics.  That negative cannot determine the display's meaning: undefined
symbols permit arbitrarily many manufactured composite readings.  Clause (e)
records one distinguished reading in which `D` is the zero count whose collapse
is that program's G2 gap, `Y` is the digit sum, and `Om - Y` is minus the Kummer
gauge \(s-c\) that clause (b) bounds.  Clause (e) is proved here (see
`_proof.md`) and carries its own executable corroboration, so it is this tree's
own result -- NOT a recovery of the display's definitions, which remain
unknown.  Nothing about clause (e) licenses reading the quoted display as
clause (e).

**What clause (e) buys, and what it does not.** It is the coupling the ledger's
seam gap needs, and nothing more.  With bounded depth \(t_i\le B\), a bound
\(Z(x_i)\le K\) at saturated times gives the exact pointwise interval
\[
  -K\le s_2(x_i)-c_i=t_i-1-Z(x_i)\le B-1.
\]
This does not by itself give clause (b)'s stricter Cesàro upper gap
\(B-0.415\).  Nor does it supply the dynamical input -- that a divergence
hypothesis forces recurrent \(Z(x_i)=O(1)\) at saturated times -- or positive
density of such times.  Thus it discharges no gap.

**Clause (e) and the L562 seam.**  The digit seam proved in
[[theory/g2_divergence/L562_saturated_stretch_survival/_index|L562]] (tier 0;
the review its card describes has no retained report or grade) derives clause
(e) directly.  On a 00-free odd \(x\) of length \(L\), the middle digits of
\(3x+1\) record exactly where adjacent input bits agree, with a single leading
one above the word, so \(s_2(3x+1)=1+\#\{1\le i\le L-1: x_i=x_{i-1}\}\); on a
00-free word every agreement is a \(11\) pair, and summing over maximal
one-blocks gives \(s_2(x)-Z(x)-1\) of them, whence
\(s_2(3x+1)=s_2(x)-Z(x)\).  This is independent corroboration of clause (e)
alone.  It does not recover the quoted display's undefined `Om, Y, D`, does not
verify clauses (a)--(d), does not change this row's whole-row tier, and does
not close the Cesàro-to-density gap the row leaves open.

**Sign-site.** The \(+1\) enters the exact ledger at
\(t_i=v_2(x_i+1)\).  It is not decorative: the identity
\(s_2(x+1)=s_2(x)+1-t_i\) accounts for the whole toll term when
\(2x\) is added to \(x+1\).  The two-gauge bound is explicitly conditioned on
the distribution of this depth.  Erasing \(t_i\) would erase the sign-site and
leave only the count-level coboundary that clause (b) fences.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter places the
claim on L566's bounded-depth SAT branch, upstream of its Cesaro-to-density and
seam gaps]].

**Standing and provenance.** Recorded by its author; tier 0.  The four-layer
statement is quoted from the
[[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/saturation_occupancy_route/_index|saturation_occupancy_route]]
door and from L566, which record the ledger at author-recorded standing, so for
the Cesàro theorem and the saturation-language identification no proof is
filed in this repository.  The ledger algebra and DFA obstruction have fresh
executable certificates here, and clause (e) is proved in this tree rather than
quoted -- it is the only clause `_proof.md` proves -- but no independent
whole-statement adversarial pass has occurred.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] supplies the
orbit/map vocabulary at tier 1 in the live ledger on its filed review.  The
statement asserts what the tree proves: (a), proved by the Kummer derivation
under "Ledger convention" above, the trailing-block equivalence and the bracket
\(0.694<\log_2\phi<0.695\) of (c), proved in `_proof.md` and by exact power
comparisons in `evidence/main.py`, (d), proved by the evidence's exhaustion of
the complete nine-state product automaton, and (e), proved in `_proof.md`; the
two-gauge split (b) and the rest of (c) -- the identification of full
positional saturation with the no-00 language, its Fibonacci count at every
length and its occupancy exponent -- stand in a part marked OPEN (not proved in
this tree). Of (b), the Cesàro bound is proved as clause (b) of
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785]],
with the constant \(B-\log_2(4/3)\), which is below \(B-0.415\); the assertion
that count-level near-saturation is a digit-sum coboundary and alone separates
nothing is proved by no claim.

**How to verify.** Run `python3 evidence/main.py --quick` (the default run and
`--quick` execute the same checks).  It checks the ledger for every odd
\(x<2^{20}\), using both a
column-by-column carry simulation and Kummer's digit-sum count; checks the
finite conservation identity at every prefix of four reference orbits; audits
the seam candidates; checks the Fibonacci word counts and
\(0.694<\log_2\phi<0.695\) by exact rational bounds; scans every odd
\(u<2^{22}\); and exhausts the entire product automaton.  The automaton has
nine reachable states and no accepting state for the five multipliers.  Its
boundary is witnessed sharply by \(u=7\), for which \(u,3u,9u,27u\) are all
\(00\)-free but \(81u\) is not.  For clause (e) the leg checks all four of its
equivalent forms on every 00-free odd word of at most thirty bits, checks that
the proof's carry automaton reproduces \(3x+1\) bit for bit, and checks that the
saturation hypothesis is sharp at \(x=9=1001\).

**What this claim does NOT assert.** The finite seam solve settles nothing about
the quoted display's intended meaning: clause (e) is asserted on its own proof,
never as the display's definition, and undefined symbols admit further
manufactured readings of the printed shape.  Clause (e) is a pointwise identity on the saturated
stratum and says nothing off it, nor about how often an orbit is saturated.  The
evidence does not prove the Cesàro bound or identify positive-density saturated
times.  A Fibonacci language count is a capacity
bound, not an assertion that a divergent orbit realizes capacity.  The DFA
theorem kills exact positional saturation stretches only; it does not by itself
kill approximate saturation or the SAT branch.

## Roadmap

- [x] The carry convention, ledger identities, golden-mean convention, DFA
  theorem, and sign-site are pinned without invention.
- [x] The seam display's underdetermination is recorded, and the distinguished
  reading is proved in-tree as clause (e) with its own exhaustive check.
- [ ] The Kummer-gauge Cesàro theorem and the positional-identification bridge
  remain unproved in this repository and need independent whole-statement
  verification.
- [ ] The quoted display's own `Om`, `Y`, `D` remain unknown; no consumer may
  read that display as clause (e), nor spend clause (e) as a discharge of the
  seam gap.

**Next:**

1. Pair clause (e) with a zero-count control at saturated times: the identity
   already converts \(Z=O(1)\) there into a pointwise Kummer-gauge bound, so the
   whole remaining demand is the recurrence of small zero count.
2. Audit the Cesàro bound independently, then attack the positive-density
   upgrade without weakening the explicit \(v_2(x+1)\) sign-site.
