---
name: research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation
desc: |
  Open lead: the off-stem census minimum (L564's min off-stem column,
  not clause (5)'s odd minimum) equals a pure integer quantity — the
  least y whose minimal-exponent backward walk survives tau steps —
  because clause (1)'s walk reads each word's letters in reverse.
  Consequences: the two stems of clause (3) are
  exactly the basin of the walk's unique fixed point (proved), the
  census table re-derives by an unrelated method (tau <= 32), and
  the chapter's residual pointwise gap becomes one sentence about a
  single deterministic orbit structure.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T13:58:00Z
updated: 2026-10-07T20:42:08Z
---

# research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation

[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/_index|..]]

[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/evidence/_index|evidence/]]: Runnable check for the walk-survival reformulation: the
reverse-reading mechanism by full enumeration at every tau <= 12
(8,190 words, zero mismatches), and the census minimum re-derived
by integer walk-survival records against L564's committed
min-off-stem column (31 rows MATCH, tau = 1 vacuous by the
y < 3^tau side condition). Exit 0 = green; pure stdout, writes
nothing; runtime well under a minute.

***

**Status: open.** Recorded by its author; tier 0. Nothing here claims more than
its check establishes, and the residual it reframes is not settled.

**Where it points.** Clause (1) states that the backward walk reads the letters
of `w` in reverse order. Taken literally that identifies the census — a
statement about word classes modulo `3^tau` — with a single deterministic
integer map. Write `W(z) = (2^e(z) z - 1)/3` with `e(z) = 2` for `z == 1 (mod 3)`
and `e(z) = 1` for `z == 2 (mod 3)`, dying on a multiple of 3, and put

```
S(y) = 0                if y == 0 (mod 3)
S(y) = 1 + S(W(y))      otherwise
```

so `S(y)` counts the consecutive non-multiples of 3 the walk from `y` visits.
Then, for every `tau >= 2`,

```
min { rep_{3^tau}(gamma_w) : w in {1,2}^tau off the two stems }
  =  min { y : 3 <= y < 3^tau, S(y) >= tau }.
```

The side condition `y < 3^tau` binds only at `tau = 1`, where both words ARE the
stems and the off-stem set is empty.

**What it rests on.** The reverse-reading identity, checked exhaustively over
every word at every `tau <= 12` (8,190 words, zero mismatches): the walk from
`rep_{3^tau}(gamma_w)` takes minimal exponents `a_tau, ..., a_1` in exactly that
order. Given it, "the class of `w` survives `tau` steps" IS "the integer walk
from its least positive representative survives `tau` steps", and the displayed
identity follows.

**The stems, explained rather than counted.** Clause (3) records the two-stem
exception as a computed fact. The walk gives it a reason, and this part is proved
by elementary arithmetic:

- `W(1) = (4 - 1)/3 = 1`, and `z(2^e - 3) = 1` has the sole positive solution
  `z = 1, e = 2`, so `1` is the walk's ONLY fixed point.
- `W(y) = 1` forces `2^e y = 4`, hence `y` is `1` or `2`.
- `W(y) = 2` forces `2^e y = 7`, which has NO solution: `2` has no preimage.

So an orbit reaches `1` only by starting at `1` or `2`. The two stems are exactly
the basin of the unique fixed point.

**The residual, as one sentence.** A general pointwise floor on the binary
alphabet asserts that the census minimum grows without bound. That minimum is
non-decreasing by clause (2), and equals `min { y : S(y) >= tau }` by the
identity above, so it fails to grow without bound if and only if some `y >= 3`
has `S(y)` infinite. By the stem argument such a `y` cannot reach the fixed
point. Hence:

> the residual pointwise gap on the binary alphabet is equivalent to: `W` has no
> cycle other than `{1}`, and no orbit that diverges without ever meeting a
> multiple of 3.

`W` is deterministic — one orbit per `y`, no branching. That is the structural
reason an aggregate calculus cannot close this gap however sharp its statistics
get: no distributional estimate decides the fate of one prescribed orbit. It
records WHY the five-direction gap measurement recorded on the kernel-K door
reaches a wall, and it replaces a diffuse program with a single question.

**Evidence, and exactly what it warrants.** Computational evidence, executed
and re-runnable at
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/evidence/_index|evidence]]
(`evidence/main.py`, exit 0 = green): the reverse-reading identity
exhaustively at `tau <= 12`; the census minimum re-derived by integer
dynamics, agreeing with the "min off-stem" column of L564's committed
census table at every `tau = 2..32` (31 of 31 comparable rows; the
table's clause-(5) column, the least ODD off-stem representative, is a
different quantity and first differs at `tau = 2`); and no
`y <= 2*10^6` surviving past 400 steps, deepest `S = 32`. The fixed point and preimage facts are
proved outright. The equivalence is proved GIVEN the identity, whose
exhaustive check stops at `tau = 12`; a proof of the identity for all `tau`
from clause (1) is owed and is the first thing to write.

**Not evidence, and flagged as such.** The walk's `e = 2` branch multiplies by
about `4/3` and its `e = 1` branch by about `2/3`, so equidistribution of
`z mod 3` gives a negative mean log-drift. This is the standard heuristic of the
family and predicts descent and death; it proves nothing, and its presence is a
warning about difficulty, not a route.

**Prior art: mechanism classical, formulation not found in checked
literature.** `W` is the minimal-exponent backward Syracuse map, and the
mechanism must be cited, never implied new: the odd-preimage branch formula
(`(2^r m - 1)/3`, `r` chosen by the residue class) and multiples of 3 as the
predecessor tree's leaves run through the predecessor-tree literature —
Wirsching (LNM 1681, predecessor-set density) and Applegate-Lagarias
(tree-count density bounds) own that ground, with Lagarias's annotated
bibliographies (arXiv:math/0309224, arXiv:math/0608208) beside them. "The
walk reads the letters in reverse" is parity-vector-reversal territory:
Bernstein-Lagarias, The 3x+1 Conjugacy Map (1996) — the conjugacy on `Z_2`
with an explicit inverse formula for the parity-vector map — and Rozier,
Parity sequences of the 3x+1 map on the 2-adic integers (arXiv:1805.00133),
which proves an inverse-transform formula; the exact-reversal statement here
reads as a finite canonical instance of that machinery. CORRECTION on the
prior-art record: the always-minimal-exponent path selection IS studied as a
single deterministic system in print — Banerji, "Some properties of the 3n+1
function", Cybernetics and Systems 27 (1996) 473-486, per Lagarias's
bibliography 1 entry 14, whose gloss makes the branches explicit
(`g^{-1}(6n+1) = 8n+1`, `g^{-1}(6n+5) = 4n+3` — arithmetically identical to
`W` on odd inputs, both directions checked), states the death conjecture
(every iterate chain reaches a multiple of 3 — half of this lead's residual
equivalence), asserts a ternary-automaton computability (carried at the
bibliography's own hedge), and is annotated with the Mahler Z-number analogy
(Mahler 1968, on the corpus's diophantine shelf) — the published name for
the one-prescribed-orbit wall this lead already records. The Banerji primary
is carded on [[../library/banerji_1996_some_properties_3n1_function/_index|its card]],
claims checked there (pages 473–483: the walk map is the page-480 residue
formulas, the death conjecture the page-483 parenthetical hedged "perhaps
all", and neither it nor the automaton claim is proved in the print); any
use beyond conjecture priority needs a proof-level read of the paper. Any filing that poses the walk-death
question must cite Banerji. What the theorem-level prior-art reading (see
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_prior_art_docket/_index|walk_prior_art_docket]])
still did NOT find anywhere: the identity between the walk's survival
records and a census minimum (basin-of-fixed-point framing, one-sentence
residual), the cycle/divergence equivalence, the mod-3^tau
least-representative census, or clause (2)'s monotone-pruning completeness;
and the derived record sequence 4, 10, 91,
103, 155, 175, 263, 334, 6922, 15148, 16606, 24394, ... is absent from the
OEIS (probed with and without multiplicities; the empty result validated by
a control probe). The equivalence packaging carries the chapter's novelty
weight; the walk map and its death question do not. The neighboring
both-parity scan already named on this claim's roadmap may overlap it.

**What would upgrade it.** Three things, in order. (i) Prove the reverse-reading
identity for all `tau` directly from clause (1), which turns the equivalence from
conditional into a theorem. (ii) Prior-art largely settled at theorem level
(the prior-art lead beside this one; residue: the Wirsching DM148 check still
owed there, the Banerji primary being discharged at claims-checked grade on its
card). (iii) Attack the residual in its new form — no `W`-cycle besides `{1}`,
no non-dying divergent orbit — which is where the chapter's pointwise gap now
lives.
