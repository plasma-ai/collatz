---
name: theory/wall/wallk/L158_two_adic_datum_entailed
desc: |
  L158 (2-adic datum entailed): the pair's 2-adic datum -- closure
  of <3> in Z_2^x = units == 1, 3 mod 8 (the mod-4/8 dichotomy) plus
  the LTE cap v_2(3^N + 1) <= 2 against the unbounded ruler
  v_2(3^N - 1) -- is sigma-variant YES but ENTAILED at port-depth
  ZERO by exponent arithmetic mod 2^k alone: the 2-adic germ of the
  known port, not a new wall input. Per-family content is
  expressibility, split per-instance vs universal over four pinned
  fragment grammars. Proved; map: charter family M_{3,c}.
tags: []
sources: []
id: L158
statement: |
  THE DATUM (own-map form, c the map's sign constant, interpreted):
  (i) the closure of <3> in Z_2^x is the set of units congruent to
  1 or 3 mod 8 -- so -1 (which is 7 mod 8) is NOT in the closure
  while +1 trivially is (the mod-4/8 dichotomy); (ii) the LTE cap
  v_2(3^N + 1) <= 2 for every N >= 1 (= 2 iff N odd, = 1 iff N
  even) against the unbounded ruler v_2(3^N - 1) = 2 + v_2(N) for
  even N (= 1 for odd N). VERDICT, both halves proved: (V1) the
  datum is SIGMA-VARIANT -- the own-map sentence "v_2(3^N + c) <= 2
  for all N" is true at c = +1 and false at c = -1, so its truth
  flips under the sign swap; (V2) the datum is ENTAILED AT
  PORT-DEPTH ZERO in any certificate grammar whose arithmetic
  fragment contains exponent arithmetic mod 2^k: closure, dichotomy,
  cap, and ruler are theorems of modular exponent arithmetic alone
  (3^2 = 9 == 1 mod 8 generates the closure; the cap is immediate
  from 3^N + 1 == 2 or 4 mod 8; the ruler is
  lifting-the-exponent), with no chain, cycle, or port axiom
  consumed -- the datum is the 2-adic GERM of the known port
  (integrality + rho-positivity), not a new wall input. Its
  dynamical faces are known port faces: the Catalan face is the
  integrality face (|2^A - 3^m| = 1 forces every word of the cell
  integral; the cells are (1, 2) at c = +1 versus (1, 1), (2, 3) at
  c = -1, and the root of the 2:1 asymmetry is the cap, since
  3^m + 1 = 2^A only at m = 1), matching the witness-versus-
  witness-free cell data of L157 on the |D| = 1 cells; the halo
  face is rho-positivity's shadow. (V3) The per-family wall
  content is EXPRESSIBILITY, not
  provability, split per-instance versus universal and scoped to
  the four named fragment families as pinned: F7
  (congruence-counting grammars, full residue arithmetic mod
  2^j 3^k with level quantification) expresses the datum and proves
  it per level, the single universal sentence pending only a bridge
  cite (level-k and exponent-N quantifiers are distinct; the bridge
  -- 3^N mod 2^k eventually periodic in N -- is itself exponent
  arithmetic); F2 (word-cylinder grammars with exact mod-2^N class
  labels but no exponent induction in the sentence class) expresses
  and proves every fixed-N face, universal NO (a schema over N at
  the meta level, not one grammar sentence); F1 (word-statistics
  grammars at parity-measure grade, no value-residue atoms beyond
  parity) cannot EXPRESS the datum at all -- 2-adic order of VALUES
  is not a word statistic -- so the wall there is inexpressibility,
  sharper than unprovability; F4 (automata/spectral grammars over
  fixed-k residue alphabets) expresses and proves fixed-k faces,
  unbounded closure NO (finite-state). A family-uniform fact pair
  ("v_2(3^N + 1) <= 2" AND "v_2(3^N - 1) unbounded") is provable
  together in one grammar without consuming anything sign-like: the
  sigma-image of each theorem is the other theorem. (V4) The datum
  separates families by their arithmetic FRAGMENT, and port depth
  never enters: no port axiom appears in any row of the table
  [map: charter family M_{3,c}, c = +1 the Collatz map, c = -1 the
  3n-1 cousin (the minus-sign member of the pair); sigma = the sign
  swap; the shared tools package fixes the definitions]
status: proved
tier: 0
depends_on: [L157]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:41:07Z
---

# theory/wall/wallk/L158_two_adic_datum_entailed

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L158_two_adic_datum_entailed/_proof|_proof]]: Proof of L158 (2-adic datum entailed): the datum's two-line
derivations in modular exponent arithmetic (closure from
3^2 == 1 mod 8, cap from residues mod 8, ruler by
lifting-the-exponent), sigma-variance by direct truth-value flip,
the port-depth-zero reading, and the per-family expressibility
rows with the per-instance/universal split.

[[theory/wall/wallk/L158_two_adic_datum_entailed/evidence/_index|evidence/]]: Machine evidence for L158: closure equality and exact orders of 3
mod 2^k, the dichotomy (-1 excluded), the LTE cap and ruler with
exact parity laws, sigma-variance of the own-map sentence, the
Catalan-face cell inventory, and the no-port-axioms marker.

***

**Significance.** The wall program's first entailment verdict: a
candidate "new wall input" interrogated and returned to the port.
The 2-adic datum looks like fresh sign-asymmetric information -- the
two maps genuinely differ mod 8, and the difference is exactly why
deep 2-adic descent behaves differently under 3n + 1 and 3n - 1 --
but the verdict shows it was never missing: any grammar that can do
exponent arithmetic mod 2^k already proves it, with zero port use.
What remains per family is a sharper and more honest wall: which
grammars can even SAY the datum. The F1 row (inexpressibility) is
the strongest per-family characterization on this page -- for pure
word-statistics methods the wall at this datum is not that a proof
is missing but that the sentence cannot be written. Read beside
[[theory/wall/wallk/L157_consumption_necessity_cells/_index|L157]], the datum
also explains WHERE that page's Catalan witness cells come from: the
Catalan face's 2:1 cell asymmetry roots in the cap, so on the
|D| = 1 cells the mod-4/8 dichotomy decides where sign-blind
refutations can exist (L157's witness cell (7, 11), D = -139, and
the lap multiples lie off this face).

**Conventions.** Charter family M_{q,c} at q = 3: n odd maps to
3n + c, n even to n/2; c = +1 is the Collatz map, c = -1 the 3n-1
cousin -- the minus-sign member of the family pair; sigma denotes
the sign swap c -> -c. The shared tools package fixes the
definitions. Entailment is judged by the pair decision procedure
with both hidden parameters made explicit: a consequence is
beyond-port iff it is sigma-variant AND not entailed by the port
theory (integrality + rho-positivity) plus sign-blind class data --
where (a) c must be INTERPRETED (with c symbolic both sign
structures model the port schema and nothing sigma-variant is
entailed at any depth, so the procedure goes vacuous), and (b) the
base arithmetic fragment A_F must be PINNED per family ("entailed"
means provable in the family's certificate grammar; the verdict is
a function of A_F). Port-depth d of a consequence counts the port
instances consumed in its derivation; depth zero means none.

**Scope.** The expressibility table quantifies over the FOUR named
families only -- as their grammars are pinned in the rows of the
statement itself -- never over "all possible grammars"; a
demonstration that some family's fragment is pinned wrongly (that
the class of methods the label names carries a different arithmetic
than the row records) would re-grade that row,
not the verdict. The per-instance versus universal split is part of
each cell: F7's universal cell is bridge-pending (self-hedged), and
F2's universal cell is NO; the verdict (V2) needs only SOME fragment
carrying the arithmetic, so it stands on the per-instance rows and
the two-line general argument regardless. Family labels are used
here as the wall program's taxonomy of certificate-grammar classes
(word statistics F1, word cylinders F2, automata/spectral F4,
congruence counting F7); each is characterized on this page by its
arithmetic fragment, and the rows are claims about what those
grammars carry, not about their theorems' truth. The datum is
stated and checked at q = 3; the group-theoretic shape (closure of
<q> in Z_2^x, LTE at p = 2) transports to other odd q with its own
constants, but no such transport is claimed here.

**What this kills and what it leaves.** KILLED: "the mod-4/8 dichotomy plus the
LTE cap is a candidate beyond-port wall input" -- any argument may use the datum
freely; it was always available, and the wall was never about lacking it. LEFT:
the datum as the sharpest anchor-pinpointer on the board -- it says in two lines
why the port's positivity face has the 2-adic shape it has (the Catalan face
has one cell on the plus side and two on the minus side because -1 lies outside
the closure), and the F1
inexpressibility row as a genuinely per-family wall clause. The kill routes are
the doors: a committed F1-grade derivation of the dichotomy (would break the F1
row) at
[[research/wall/wallk/two_adic_datum_entailed_l158/doors/word_statistics_derivation/_index|word_statistics_derivation]],
and a grammar containing mod-2^k exponent arithmetic in which the datum is
provably NOT derivable (would break V2) at
[[research/wall/wallk/two_adic_datum_entailed_l158/doors/non_deriving_fragment/_index|non_deriving_fragment]].

**Area frame.** [[theory/wall/_index|The wall chapter cites this claim on
its value-reading face as an expressibility result, not a new wall
input: the pair's 2-adic datum is entailed at port depth zero by
exponent arithmetic alone, so the chapter's grading of certificate
families at this datum reads their arithmetic fragment — with
inexpressibility, sharper than unprovability, as the F1 row's
wall]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author (tier 0). Machine evidence green in quick and full modes: the
closure equality at every level k in range, the exclusion of -1, the
cap and ruler with their exact parity laws over an exponent sweep,
the Catalan-face cell inventory, and the no-port-axioms marker (the
evidence consumes no chain, cycle, or orbit data anywhere). Both
doors are open; neither kill route has been exhibited. On 2026-10-07
the Catalan-face reading here and on [_proof.md](_proof.md) was scoped
to the |D| = 1 cells: L157's witness cell (7, 11) and the lap
multiples lie off that face, so the cap does not decide them.
On 2026-10-07 the statement's Catalan-face match was corrected from
"the witness-versus-witness-free cell data of L157" to that data
"on the |D| = 1 cells", per L157's witness-cell list ((7, 11),
D = -139, and the lap multiples lie off the face) and the proof's
"The faces are port faces" paragraph.

## Roadmap

- [x] Proved: sigma-variance (V1), port-depth-zero entailment (V2),
  and the four-family expressibility table with its
  per-instance/universal splits (V3, V4) (see
  [_proof.md](_proof.md)). Tier 0 (author-recorded).
- [x] Evidence green in quick and full modes: closure, dichotomy,
  cap and ruler with exact parity laws, the Catalan-face cell
  inventory, and the no-port-axioms marker.
- [ ]
  [[research/wall/wallk/two_adic_datum_entailed_l158/doors/word_statistics_derivation/_index|word_statistics_derivation]]
  (open kill route): an F1-grade derivation of the dichotomy would break the
  inexpressibility row.
- [ ]
  [[research/wall/wallk/two_adic_datum_entailed_l158/doors/non_deriving_fragment/_index|non_deriving_fragment]]
  (open kill route): an independence result over a fragment containing mod-2^k
  exponent arithmetic would break V2.
- [ ] F7's universal cell is bridge-pending: the single universal
  sentence awaits the cite that 3^N mod 2^k is eventually periodic
  in N -- itself exponent arithmetic. The awaited fact stands
  recorded in-tree:
  [[theory/models_computation/L69_terras_coding_nonregular/_index|L69
  (tier 0) records the exact order ord_{2^j}(3) = 2^{j-2} for
  j >= 3 (LTE lift-sweep, re-derived exhaustively to j = 64 by the
  fresh-context pass its card describes, which retains no record), so 3^N mod 2^k is purely periodic in N, with
  period 2^{k-2} for k >= 3 (periods 1 and 2 at k = 1, 2)]]; the
  cell stays self-hedged until that cite is folded into the table.

**Next:** 1. Close the F7 universal cell by supplying the bridge
lemma; it is the cheapest open item and removes the table's one
self-hedge. 2. Stress the kill doors on their own terms: candidate
F1 sentences audited for value-residue smuggling; fragment-pinning
disputes landed on the non-deriving-fragment door rather than
silently re-grading V2. 3. Transport the group-theoretic shape
(closure of <q> in Z_2^x, LTE at p = 2) to another odd q with its
own constants, which the scope names but does not claim.

## Research

Approaches and exploratory work concerning L158 are collected in
[[research/wall/wallk/two_adic_datum_entailed_l158/_index|its research collection]].
