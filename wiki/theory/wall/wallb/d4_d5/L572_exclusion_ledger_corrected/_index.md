---
name: theory/wall/wallb/d4_d5/L572_exclusion_ledger_corrected
desc: |
  OPEN statement shell — the full successor to refuted L204: the
  exclusion ledger and density-0 robustness with the compound K = 1
  EVEN3X1 family priced at member scale (one class mod 2^(t+3) per
  depth, union density 2^-(t_min+2)); clause (ii)'s MARF quantifier
  fenced to L167's primary and scale-independent anchor sets; every
  other L204 clause carried unchanged. No evidence, no tier; L571
  proves the corrected sub-ledger independently. Map: shortcut
  T_{q,c}, committed instance (3, +1).
tags: []
sources: []
id: L572
statement: |
  Map convention as on L204: the shortcut map T_{q,c}(n) = n/2 for n
  even, (q n + c)/2 for n odd, with q odd and c = +-1; committed
  instance (q, c) = (3, +1); templates (K, m) with K in {1..12},
  m in {0, 2, 4}, t_min = K + m + 6; density unqualified is natural
  density. The corrected exclusion ledger: the refuted L204 row with
  exactly two amendments — in clause (i)'s compound K = 1 EVEN3X1
  parenthetical, the member set {2z : 3z + 1 = 2^(t+1) w, w odd} is
  priced at member scale, one residue class mod 2^(t+3) per depth
  with union density 2^-(t_min+2) over t >= t_min (the corrected
  sub-ledger proved self-contained in clause (ii) of L571); and
  clause (ii)'s "no MARF R", with clause (iii)'s kill that rests on
  it, ranges only over MARF readers whose anchor set U is L167's
  U_PRIMARY or scale-independent of the window length (L204's
  Conventions fence; window-length-tuned U are not covered, as in
  L571 clause (v)) — and every displayed clause of L204 otherwise
  carried unchanged: the exact exclusion ledger (i), the density-0
  robustness theorem (ii), the three-notion corollary (iii), the
  positive-budget frontier (iv), and the two-leg verdict structure.
  A proof filing under this id first restates the row
  self-contained — no clause consumed by reference to the refuted
  card [map: shortcut T_{q,c}; committed instance (3, +1)]
status: open
depends_on: [L167, L205]
created: 2026-07-28T04:10:12Z
updated: 2026-10-07T22:44:36Z
---

# theory/wall/wallb/d4_d5/L572_exclusion_ledger_corrected

[[theory/wall/wallb/d4_d5/_index|..]]

***

**Significance.** The successor row of door 4's duty-1 verdict: the
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] exclusion
ledger is refuted as stated on a single displayed price — the
compound `K = 1` EVEN3X1 parenthetical, costed at the z-parameter's
modulus instead of the member set's — while every other clause
survived the refutation attempt (a secondary finding against clause
(ii)'s quantifier is recorded below). This shell holds the corrected row under a live id
so the ledger's frontier has somewhere to route: the minimal_budget
question and the positive-budget frontier continue here, and the
narrow corrected sub-ledger already stands proved self-contained at
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]].

**Standing.** Open — a statement shell only. No tier rides a
statement shell, and this card carries no evidence: the refutation
record, the surviving-clause inventory, and the finite
counterexample live on
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]], and the
corrected compound sub-ledger's proof and regression live on
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]]. The
statement consumes L204's display by explicit amendment — lawful for
a shell against an immutable refuted id, and the statement's own
closing clause obliges any proof filing to restate the row
self-contained first. The review that refuted L204 also filed a
secondary statement-level finding against its clause (ii): the "no
MARF R" quantifier lacks the anchor-set fence (L167's kill on its
primary and scale-independent anchor sets) that L204 states only in
its Conventions prose, so the self-contained restatement must carry
that fence; L571's clause (v) already confines its verdict to the
witnessed inventory. On 2026-10-07 the statement's gloss on the
corrected sub-ledger was corrected to cite L571 (proved, tier 0), not
the refuted-as-stated L560. On 2026-10-07 the statement's carry of
clause (ii) was corrected from unchanged ("no MARF R", one amendment)
to fenced to MARF readers on L167's U_PRIMARY or scale-independent
anchor sets (two amendments), which narrows this row, per finding F2
of the L204 review report (L204's evidence/verify/report.txt,
"Secondary statement-level finding" and "Findings roster"). On
2026-10-07
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] and
[[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205]] (both
proved, tier 0) were added to `depends_on`: the carried clause (ii)
consumes L167's MARF class, killer families and Farkas closure, and
the carried clause (iv)'s constructive leg consumes L205's Terras
certificate family at budget eps_3(K), per finding F3 of the same
report.

**Area frame.** [[theory/wall/_index|The wall chapter's exceptional-set
pricing, corrected at its one refuted display: the compound family's
member price at full scale, with the density-0 kill and the
positive-budget frontier carried unchanged from the refuted row]].

## Roadmap

- [x] Successor shell minted: the corrected compound-member price
  stated exactly, every surviving clause carried by explicit
  amendment against the immutable
  [[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] display; no
  tier rides a statement shell.
- [ ] Restate the row self-contained: port the surviving L204
  clauses into this statement in full, so no clause is consumed by
  reference to the refuted card, with clause (ii)'s anchor-set fence
  written into the statement.
- [ ] Evidence leg: extend
  [[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]]'s
  z-versus-member regression to the full 36-row ledger at member
  scale; exact rationals throughout.
- [ ] Adopt the minimal_budget program: the open budget question and
  the frontier clause route here from L204's door once the row is
  restated and proved.

**Next:**

1. The self-contained restatement — the shell's first real filing,
   and the precondition for everything else on this card.
