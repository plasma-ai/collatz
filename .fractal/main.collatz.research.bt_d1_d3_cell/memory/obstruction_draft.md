---
name: obstruction_draft
desc: |
  The D1-D3 cell's interface-level obstruction, drained from iteration 1's
  verified scratch: the walling prose for the one-object card's D1-D3 cell
  entry and for the commissioning door, with routing, runnable-check paths,
  the honest non-theorem steps, and the REVIEW correction (primitive-word
  qualifier on the word-component bijection). Tier 0, author-recorded;
  filing waits on the chartroom's grade call.
tags: []
sources: []
created: 2026-07-29T15:10:45Z
updated: 2026-07-29T15:10:45Z
---

# obstruction_draft

Status: staged, NOT filed. The door's grade change and the filing of this
prose are the chartroom's call (radioed up at iteration 1 REVIEW). Everything
tier 0; no claim id proposed (the ingredients are classical; only the
interface-level assembly is proper to the cell — see the scope note).

Verification state at staging: the mathematical legs each carry an exact
executable check; the chain product was reproduced byte-exactly four times
(ATTACK twice, CONVERGE, RESOLVE, REVIEW) and independently re-derived by
scripts sharing no code (CONVERGE `mine/`, RESOLVE `repro/`, REVIEW
`review_probe.py`). All same-node passes: the package's rung is CANDIDATE
PROOF AWAITING ADVERSARIAL AUDIT (independent fresh-context verification is
the parent's to commission; this node never promotes its own work).

Scratch evidence paths (node scratch, survives until regenerated):

- `tmp/attack/` — driver `main.py`, `results.json`, independent `audit.py`,
  `ANALYSIS.md`, `SUMMARY.md` (verdict line ALL KILLED).
- `tmp/converge/` — `CONVERGENCE.md` (C1-C6 verdicts, C5 downgrade),
  `OBSTRUCTION.md` (Lemmas 1-4, Theorem O/O'), `mine/` (independent checks).
- `tmp/resolve/` — `RESOLUTION.md` (V1-V6, defects D1-D4, R1 synthesis,
  done-condition adjudication), `repro/` (all re-runs + the D2 replacement
  check `lemma3_injectivity.py`).
- `tmp/review/repro/` — fourth reproduction + `review_probe.py` (the D5
  probe: broader realization criterion, both signs, L <= 11).

## Corrections applied at REVIEW (D5)

The staged drafts' sentence "the map from components carrying a cycle to
realized rotation classes is a bijection" holds only for PRIMITIVE words
(word length = cycle length): powers of a primitive word are realized too,
on the same cycle (the -1 loop realizes (1), (1,1), (1,1,1), ...), so the
unqualified map is not single-valued. The check code (`lemma3_injectivity.py`)
already filters primitives (`len(cyc) == E`); only prose overstated. The
realized-word set and the primitive-word set determine each other (a realized
word is primitive iff it is not a power of a shorter realized word), so
nothing downstream moves. The prose below carries the qualifier.

## Walling prose — home: the one-object card's D1-D3 cell entry (pointer from signed_schreier_geometry)

**The D1-D3 cell is dead against the recorded transport interface.** The
enrichment the cell asks for cannot exist, for a reason internal to the
interface rather than to any one candidate.

Decorate each edge of the class-transposition action with its affine germ.
The germ cocycle then splits: along any composable path from n_0 to n_r,
gamma = t_{n_r} o mu o t_{n_0}^{-1} with t_n: x -> x + n, where mu is the
pure multiplier. So the germ decoration is a coboundary twist of an abelian
Q^x-valued cocycle: it adds nothing to the multiplier data except the integer
names of the vertices. On a component the multiplier's only name-blind
content is its holonomy 3^k/2^E, which — since 2 and 3 are multiplicatively
independent — is the pair (k, E) and nothing more.

The transported positivity projection is redundant, not merely thin. For a
cycle of T_c with parity word w of length E and k odd steps, the displacement
numerator rho_w is strictly positive whenever k >= 1 and zero when k = 0, so
for nontrivial cycles (k >= 1)

    sign(base point) = sign(c) * sign(2^E - 3^k),

while the all-even words realize only the zero cycle, base 0. The end marking
is therefore a function of the multiplier holonomy together with the
sign-site datum: pairing it with the partition contributes zero bits at
component level.

Nothing else survives either, because the parity word already determines
everything. At fixed c, w fixes (k, E, rho_w), hence the unique candidate
base point c rho_w/(2^E - 3^k), hence the cycle, hence the component as the
cycle's full backward orbit. Every component-local datum — tree branching,
ball growth, stopping profile, descent depth, spectral or index data of any
compression — is a function of w. At fixed sign a cyclic word up to rotation
has at most one realization, so each realized word determines its component;
restricted to primitive words (word length equal to cycle length), the map
from components carrying a cycle to realized rotation classes is a bijection
— powers of a primitive word are realized on the same cycle, and the realized
and primitive word sets determine each other.

Two consequences wall the cell.

First, the exclusion clause becomes the obligation it was meant to discharge.
An invariant that is a function of w can imply "no nontrivial positive cycle"
only by encoding the predicate "rho_w/(2^E - 3^k) is not a positive integer
realizing w" — which is itself a function of w. That is the cycle-integrality
condition verbatim: an equivalent formulation, not a reduction.

Second, the calibration set and the target sit in disjoint regions of the
only name-blind coordinate the interface supplies. The nonpositive cycle
components all satisfy 3^k > 2^E; every positive cycle satisfies 2^E > 3^k.
An invariant tuned to separate the former and asserted to decide the latter
crosses the log_2 3 boundary with nothing licensing the crossing. Separation
of the negative components and exclusion of positive ones therefore pull
apart structurally, for every candidate of this shape rather than for one.

The negation involution locates the single asymmetry available. It carries
the shortcut map to its twin exactly, fixes the halving generator, carries
the odd-shortcut generator tau_{1(4),2(6)} to the twin's tau_{3(4),4(6)}, and
preserves the multiplier decoration — the whole transported half is
twin-symmetric. It does NOT fix the order-adjacency generator
tau_{0(2),1(2)}, sending it to tau_{0(2),-1(2)} instead. That generator is
the only asymmetric piece, and it transports no operator datum: the recorded
translation supplies the orbit partition, the positive end, and the range
shift, and none of the three supplies it. Carrying the sign on it is a target
instrument inserted by hand. Its content is the linear order of Z, the
finite-level order statistic the exclusion already forbids.

Assembled, the factorization says the transport enriched nothing. The
negation involution is an isomorphism of the twins' unmarked transported
structures, matching cycles to cycles with equal parity words, so the twins'
realized-word sets coincide — exactly, not approximately — and the end-bit
assignment is the function w -> sign(c) * sign(2^E - 3^k). As a name-blind
structure, the cyclic part of the recorded interface is therefore the set of
realized cyclic words together with the SINGLE GLOBAL BIT sign(c) — the
component partition in its word coordinates, plus the sign-site datum the
operator demand already carried. In the phrasing of the cell's own mirror
outcome: any invariant factoring through the recorded transport interface is
component-partition-determined. A sign-consuming read consequently has
exactly one possible shape — through the global bit — and that bit is
constant across components: it separates no components, degenerates on no
control component-sensitively, and constrains no word's realization.

**What stays dead.** More affine holonomy; end-index or flux data of the
positivity cut, stable or moving; a Fredholm index of the non-invertible
functional-graph operator, which is not Fredholm on any nonzero cycle
component; and any pairing of the transported positivity projection with the
partition. Coupling distinct components does not escape either. Every
transported edge is an edge of the functional graph — the halving pair
{p, 2p} and the odd-shortcut pair {p, (3p+1)/2} each join a vertex to its own
image — so the transported structure is the disjoint union of its components,
and only the untransported order-adjacency generator glues them. An invariant
of the whole is therefore a function of the multiset of component words, and
meets the same jaw one level up. This covers components carrying a cycle; the
backward closures of divergent orbits carry no cycle word and are the
divergence conjunct's territory, not this cell's.

**What is not closed.** One shape survives: an invariant whose value is
computed OUTSIDE this structure — an analytic index, a regularized trace, a
relative class of the pair consisting of the positivity projection and the
C*-diagonal, the pairing that is nontrivial exactly because the projection
sits outside that diagonal — and only received by the transported data. Then
the constraint on which words occur comes from the external computation; the
enrichment contributes nothing, and the route belongs to a different door. A
reopening on this cell must instead calibrate inside {2^E > 3^k} rather than
on the nonpositive components, and be refuted by nothing at the sign flip
c = -1, where the twin's positive cycles are real and its transported
interface data — realized words included — matches exactly.

The ingredients here are classical: an affine map determined by its
multiplier and the image of one point; the cycle equation and its log_2 3
regime split. Only their assembly into an interface-level factorization is
proper to this cell.

## Walling prose — home: the commissioning door (grade change = chartroom's call)

The bar's CLOSED condition is unmet and cannot be met inside the recorded
transport interface. The germ decoration is a coboundary twist of the
multiplier cocycle, so it carries nothing beyond the multiplier holonomy
(k, E) and the vertex names; the transported positivity projection is
redundant, its end bit on nontrivial cycles (k >= 1; the all-even word
realizes only the zero cycle) being sign(c) * sign(2^E - 3^k); and at fixed
sign the parity word of a component's cycle already determines the component
entire — word and component determine one another, bijectively on primitive
words — so every component-local datum is a function of that word, and any
invariant factoring through the recorded transport interface is
component-partition-determined: the mirror outcome this door names. The three
enrichment candidates named here — the transported P_+ germ paired with the
partition, spectral or index data of compressions to components,
matrix-position data of the positivity projection — are all component-local,
and therefore all die together.

Two bar clauses are shown to pull apart. Clause (i) calibrates on the
nonpositive cycle components, which all satisfy 3^k > 2^E; clause (iii)
targets positive cycles, which all satisfy 2^E > 3^k. The calibration set and
the target lie in disjoint regions of the interface's only name-blind
coordinate, separated by the log_2 3 boundary. Clause (iii)'s residual
content, once the invariant is known to be a function of the parity word, is
the cycle-integrality condition itself — an equivalent formulation of the
demand, not a reduction of it.

**Frontier as it now stands.** Closed for good: further affine holonomy;
stable or moving-cut end flux of the positivity projection; a Fredholm index
of the non-invertible functional-graph operator, non-Fredholm on every
nonzero cycle component; any pairing of the transported projection with the
partition; and coupling distinct components — every transported edge is an
edge of the functional graph, so the transported structure is the disjoint
union of its components, and an invariant of the whole is a function of the
multiset of component words, meeting the same jaw one level up (for
components carrying a cycle; divergent backward closures are the divergence
conjunct's territory, not this cell's). The one shape not closed is an
invariant whose value is computed OUTSIDE the transported structure — an
analytic index, a regularized trace, a relative class of the positivity
projection against the C*-diagonal — and only received by the transported
data; that is a different door, not this cell. Any reopening on this cell
must calibrate inside {2^E > 3^k} rather than on the nonpositive components,
degenerate on the G_5 control component-sensitively rather than by the global
multiplier-rank drop, and survive the sign flip c = -1, where the twin map's
positive cycles are real and its transported interface data — realized words
included — matches exactly, leaving the single global bit sign(c) as the only
sign-consuming datum the interface supplies.

## Scope note for the chartroom (not door prose)

The mathematical legs of the obstruction — the coboundary splitting, the
end-bit formula with its k >= 1 qualifier, the word-component bijection on
primitive words, the disjoint-union factorization, and the untransported
status of the order-adjacency generator — are elementary and complete, each
with an exact executable check. The step from those to "the bar cannot be
met" turns on reading clause (iii)'s "non-tautologically" and is prose
judgment, not a theorem; the acyclic-component scope limit is stated in the
obstruction prose rather than glossed. The ingredients are classical (an
affine map is determined by its multiplier and one image point; the cycle
equation and its log_2 3 regime split); only the assembly is proper to this
cell, which is why no claim id is proposed.
