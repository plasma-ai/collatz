---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair
desc: |
  Successor to refuted-as-stated L560 (one clause narrowed: the six
  word<->class maps are per-family bijections, NOT one identical
  map); the consumed exclusion rows are proved here, never
  imported. Orbit labels n_i mod M are word-affine in the initial
  label; the label cannot eat and carries no sign;
  word-side eating is priced by a self-contained AP sub-ledger with
  the corrected K = 1 compound member price. The s4/s4b kill at
  q = 3 and twin off upper-density-0 sets is open. Map: shortcut
  T_{q,c}.
tags: []
sources: []
id: L571
statement: |
  Map convention: Syracuse aggregation Syr_{q,c}(n) = (q n + c)/2^a,
  a = v_2(q n + c), over the shortcut map T_{q,c}(n) = n/2 (n even),
  (q n + c)/2 (n odd); q odd, c = +-1; committed instance
  (q, c) = (3, +1), twin (3, -1); family axis q in {3, 5, 9}. Along an
  orbit n_0, n_1, ... of odd terms write a_i for the i-th valuation
  and A_k = a_0 + ... + a_(k-1) (A_0 = 0). MARF and the killer
  families CLIMB, DESC, JUMP_X1, JUMP_X with their inequality system
  (C1)-(C4) are those of L167 (cited at tier 0); templates are
  (K, m) with K in {1, ..., 12}, m in {0, 2, 4}, t_min = K + m + 6.
  Density unqualified is natural density.

  (i) AFFINE COLLAPSE. Fix q odd >= 3, c = +-1, M odd >= 3 and a
  depth k >= 0. For every odd n_0 (either sign) and every i <= k:
  n_i 2^(A_i) = q^i n_0 + C_i with C_i = c sum_(j<i) q^(i-1-j) 2^(A_j)
  (exact integers). Since M is odd, n_i mod M =
  (q^i (n_0 mod M) + C_i) inv_M(2^(A_i)): the label sequence is a
  word-determined affine image of the initial label. Hence for EVERY
  predicate Phi on finite-depth joint sequences the exceptional set
  {n_0 odd : Phi} equals {n_0 odd : Psi_c(n_0 mod M, exact word)} for
  the substituted predicate Psi_c -- exact set equality at every
  finite depth. FENCE: finite depth with explicit windows only; no
  density claim about infinite-horizon statistics is made.

  (ii) EXCLUSION SUB-LEDGER (exact, proved here, not imported). For a
  template (K, m): the depth-t CLIMB layer {x : v_2(x + 1) = t} is the
  class 2^t - 1 mod 2^(t+1) of density 2^-(t+1), and its union over
  t >= T is {x == -1 mod 2^T} of density 2^-T; the DESC union is
  {x == 0 mod 2^T} of density 2^-T; the JUMP_X1 union is
  {2^K y : y == -1 mod 2^T} = {x == -2^K mod 2^(K+T)} of density
  2^-(K+T); the JUMP_X depth-t layer is {2^(K-1) z : z == z_t mod
  2^(t+2)} with z_t = (2^(t+1) r_t - 1)/3, r_t = 1 for t odd and 5 for
  t even, of density 2^-(K+t+1), and its union over t >= T has density
  2^-(K+T). SCALING: for every k >= 0, 2^k {y == a mod 2^s} =
  {x == 2^k a mod 2^(k+s)}, of density 2^-(k+s) -- a price for the
  parameter y is not a price for the member 2^k y. At K = 1 the
  compound EVEN3X1 family {2z : 3z + 1 = 2^(t+1) w, w odd} therefore
  has depth-t member set ONE CLASS MOD 2^(t+3), of density
  2^-(t+3), and member union over t >= T equal to
  {x == -2 inv(3) mod 2^(T+2)}, of density 2^-(T+2); at
  K = 1, m = 0 (T = t_min = 7) that union is x == 170 mod 512, of
  density 1/512. The four standard unions are pairwise disjoint, and
  the K = 1 compound union at depth >= T is disjoint from all four;
  for every T >= t_min the four-family cost at depth >= T is exactly
  2^(1-T) + 2^(1-(K+T)) -- positive for every finite T, arbitrarily
  small as T grows -- which at T = t_min is
  d_total(K, m) = 2^-(K+m+6) (2 + 2^(1-K)); the K = 1 five-family cost
  at depth >= T is 3 * 2^-T + 2^-(T+2), which is 13/512 at T = 7.

  (iii) NON-EATING AND SURVIVAL. Every layer of (ii) is an AP
  base + step * w with step a power of two, so for odd M it meets
  every initial-label class in exact 1/M shares: cutting by the
  initial label removes a fixed 1/M proportion of every layer at every
  depth and can never remove a family; all eating power lies in the
  word coordinate. If E contains no AP-tail {x == a mod N, x >= x*}
  of any modulus N >= 1, then A \ E is unbounded for every AP A; an
  AP-tail mod N has natural density 1/N > 0, so every E of upper
  natural density 0 contains no AP-tail.

  (iv) SIGN AND FAMILY. Conjugation x -> -x carries v_2(x + 1)-layers
  to v_2(x - 1)-layers and the compound family {2z : v_2(3z + 1) =
  t + 1} to {2z : v_2(3z - 1) = t + 1}, bijectively, with residues
  negated and every modulus, density and total unchanged: the
  corrected compound row transports verbatim to (3, -1). Sign content:
  NONE in these word-defined budgets -- the equality of prices holds
  AFTER the sign-sensitive relabeling, not by ignoring the sign-site.
  For every q in {3, 5, 9} and c = +-1 the all-ones class mod 2^s is
  x == -c inv(q - 2) mod 2^s and, for each of the six (q, c)
  separately, the word<->class correspondence is a bijection onto
  {0,1}^s; for every window s >= 4 the six bijections are NOT the
  same map -- their all-ones anchors already differ -- but each is
  onto, so every word-defined family has the same class count and the
  price sheet is family-uniform. A q = 5, 9 decrease kill is NOT
  claimed.

  OPEN (not proved in this tree). Part (v) below is not proved here:
  its proof rests on L167's Farkas closure at tier 0, moves that
  closure off E without proof, and does not fix the reading sets U it
  covers.

  (v) VERDICT (BAR-FAIL for s4 and s4b on the witnessed inventory,
  kill-only). At the committed instance (3, +1) and its twin (3, -1),
  for every template (K, m) in the grid and every E of UPPER NATURAL
  DENSITY 0: there is no MARF R drawn from the witnessed closure
  inventory -- the four standard unions and the K = 1 compound (fifth)
  family, the classes on which L167's Farkas closure is instantiated
  here -- no delta > 0 and no n_0 with R(T^K x) - R(x) <= -delta for
  all x >= n_0 with x not in E. MARF readers OUTSIDE that inventory
  (the window-tuned residue classes admitted by L167's
  arbitrary-finite-U quantifier) are NOT excluded by this proof: that
  branch is unproved and carries no load in this row or its consumers.
  Within the witnessed scope, no statement of shape s4 (the
  orbit-value joint reader) or s4b (its general residue-alphabet
  extension) supports a decrease: the reader's residue coordinate is
  word data plus one non-eating initial label by (i) and (iii), its
  word-side eating is priced by (ii), the prices are sign- and
  family-blind by (iv), and L167's Farkas closure -- cited at tier 0,
  including its K = 1 compound closure through the fifth family, for
  which L167 states only the parameter congruence z == -inv(3) mod
  2^(t+1) and no density -- reasserts on the realizations that
  (iii) keeps above every threshold
  [map: shortcut T_{q,c}; committed instance (3, +1)]
status: proved
tier: 0
depends_on:
  - L167
created: 2026-07-27T14:10:38Z
updated: 2026-11-11T03:54:09Z
---

# theory/wall/wallb/d4_d5/L571_affine_collapse_repair

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof|_proof]]: Proof of L571: the affine collapse identity and label transport by
induction, the corrected self-contained exclusion sub-ledger
(scaling lemma, five killer layers, disjointness, deep-tail costs
inside their scope), AP-tail survival and the natural-density-zero
corollary, twin transport of every price, and the s4/s4b BAR
verdict at q = 3 off an upper-natural-density-zero exceptional set,
citing L167 (author-recorded, tier 0) for the Farkas closure only.

[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/_index|evidence/]]: Machine evidence for L571: the affine identity and label transport
at members ~2^180 for all six (q, c) and odd M in {3, 5, 7, 9, 15},
pointwise joint reconstruction, the scaling lemma exhaustively,
every layer price by definition-scan over complete periods, the
parameter-versus-member regression on the compound K = 1 family, the
36 exclusion cells and the five-family census, twin transport, the
six distinct per-(q, c) bijections and anchors, exact CRT shares,
and finite AP-tail instances.

***

**Significance.** The repaired terminal row of door 4, in its second
generation. L249 established the collapse — the joint value-residue reader is
word data plus one initial label — but filed its BAR verdict on top of an
imported price sheet, and that import was the row's undoing: the exclusion
ledger it consumed stood at tier 0, and one of the rows it consumed is false as
displayed (the compound `K = 1` family is a set of even starts `x = 2z`, and
its price had been recorded at the modulus and density of the *parameter* `z`).
The first successor,
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]], proved the
exclusion prices from the definitions but overreached in one sub-clause of its
statement (iv): it called the six word<->class bijections "identical", where
the maps are pairwise distinct — refuted as stated by independent fresh-context
verification, with every other clause surviving. This row is L560's one-clause
narrowing: per-`(q, c)` bijectivity alone carries the family-uniform price
sheet (a set of `N` words maps onto `N` classes under *any* bijection), so the
narrowing costs the kill nothing. The kill itself, part (v), is open (see
Standing).

**The sign-site.** The `+1` of `3x + 1` enters these budgets exactly twice: as
the carry condition `v_2(x + 1) = t` that fixes the CLIMB residue `-1`, and as
`3z + 1 = 2^(t+1) w` that fixes `z_t` for JUMP_X and the compound family. The
twin engages both — `v_2(x - 1)` and `3z - 1` — and the price sheet is unchanged
because negation is a bijection of each layer onto its mirror with the residues
negated and the moduli fixed. "No sign content" is that proved equality, never a
sign-blind heuristic.

**In-corpus corroboration.** The negation mechanism of (iv) stands at theorem
grade in models_computation, on this same shortcut family, under other names —
corroboration a verifier can check the narrowed clause against, never an input:
this row imports nothing from those pages.
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491 proves
the conjugation `T_{m,-b}(-x) = -T_{m,b}(x)` — `(q, c)` here is its `(m, b)` —
and its prefix-relation involution, author-recorded at tier 0: residues
negated by `neg_l` with moduli and counts unchanged, the mechanism clause
(iv)'s layer transport instantiates on the AP layers]].
[[theory/models_computation/L48_b_blindness_theorem/_index|L48's clause (ii),
at tier 1 on the refutation review filed under its
`evidence/verify/refutation_review/`, is the set-level precedent for
the narrowed wording: the `(m, -b)` never-dip set is the exact
mod-`2^k` negation of the `(m, b)` set — counts equal while the sets are
disjoint at `m = 3`, `k >= 2`]]. And
[[theory/models_computation/L70_negation_pairing_law/_index|L70's deviation law,
author-recorded at tier 0, is the recorded boundary theory for how per-rig maps
differ while counts agree: the sign of `b` localized to the one exceptional
class `s = 0`, deviations `Delta in {-1, 0, +1}`]] — exactly the failure mode
behind the predecessor's refuted "identical" wording, which clause (iv) narrows
to per-`(q, c)` bijectivity.

**How to verify.** Read `_proof.md` in order: Lemma 4 (scaling) is the pivot —
every price in Lemma 5 is one application of it, and the corrected compound row
is the case `k = 1`. Then run `evidence/main.py` (exit 0 = green; `--quick` for
the reduced ranges). The evidence carries a standing regression that asserts the
parameter price and the member price *separately* for the compound family, so a
future edit that conflates them turns the suite red rather than passing quietly.

**Standing.** Tier 0, author-recorded. On 2026-10-07 a refutation-charge
whole-claim review of the statement as frozen that day, by a fresh-context
independent reviewer (Claude Opus 5.5;
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/report|its report.md under
evidence/verify/refutation_review/]]), graded PASS by a separately spawned
fresh-context grader (Claude Opus 5.5;
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/refutation_review/grade|grade.md beside it]]), found
that statement **refuted-as-stated** on two sentences and its part (v)
**proof defective; statement unresolved**. The (ii) sentence "the K = 1
compound family is disjoint from all four" fails at x = 254, which lies in
JUMP_X1 at K = 1, depth >= 7, and in the compound family at depth t = 0;
only the compound union at depth >= T is disjoint. The (iv) sentence "the six
bijections are NOT the same map -- their all-ones anchors already differ"
fails at s = 1, where the six maps are one map; the anchors are pairwise
distinct exactly from s = 4. Part (v) rests on L167 at tier 0 through a
transfer of L167's closure off the exceptional set E that L167's statement
does not assert, over reading sets U the statement does not fix; no
counterexample is known. Parts (i), (iii) and the rest of (ii) and (iv)
survived. The grade asserts no tier, so the row is tier 0. The
two refuted sentences were corrected as the grade names, to the compound
union at depth >= T in (ii) and to windows s >= 4 in (iv), and (v) moved
unchanged into the statement's part headed "OPEN (not proved in this tree)";
the corrected statement holds no tier and can take one only from a fresh
blind review. The review discloses two exposures, a directory listing of
this folder (file names and sizes only) and a `grep` of this row of
`wiki/standing.md` cut to its first 60 characters (no tier or standing);
the grade rules both immaterial. The premise L167 reads proved, tier 0, with
no stale mark, in the live ledger. Open finding (F6), outside the statement:
three legs of `evidence/main.py` cannot fail, and its docstring item 5
claims disjointness on all 36 cells where it is enumerated only at K = 1,
T = 7; Lemma 6 proves it in general. The proof of (i)-(iv) is self-contained;
(v) cites one row, L167 (author-recorded, tier 0), for the certificate system
and the Farkas closure. The row imports nothing
from the exclusion ledger L204 (tier 0, refuted as stated) — deliberately, since
L204's compound `K = 1` row is false as displayed and its verification is not
warranted at any tier above 0. This row does not repair L204 and does not speak
for it: L204's own standing is settled on its own card. Both predecessors
remain refuted as stated, permanently: L249 (imported false price), and
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]], whose
statement (iv) called the six word<->class bijections identical — the one clause
this row narrows; every other clause of L560 survived its independent
verification, and the adopted refutation harness beside L560's evidence re-runs
against this row's subject matter unchanged. The surviving fragments of both are
restated here with proof rather than cited. The statement's two glosses on L167
read the live ledger; they were brought to tier 0 after the
retained verification record examined the statement with them at tier 1.
The statement's AP-tail clause in (iii) was corrected from
"{x == a mod M, x >= x*}", which reused the odd label modulus M, to
"{x == a mod N, x >= x*} of any modulus N >= 1" with density 1/N: the proof
of Lemma 10 in _proof.md takes the tail `A n [x*, oo)` at the progression's
own modulus, a power of two on the killer layers Theorem 12 applies it to.

**Earlier verification (2026-07-30).** The whole statement as it stood
before the corrections recorded in Standing survived the independent batch
fresh-context adversarial verification (its L571 section of the report of
2026-07-30T15:04:16Z, retained as
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/report|the
retained 2026-07-30 verification report under evidence/verify/]]), charged to
refute the row frozen at the pin of 2026-07-30T08:55:26Z; its verdict is
**refutation-failed** on a three-leg harness, adopted whole as the keeper
legs under
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|evidence/verify/]]
— a direct ascending census of the defining valuation predicates over
complete periods (every count and disjointness exact, including `13/512`;
this leg shares the author census's complete-period predicate-scan primitive
at a broader grid — a reproduction, not a disjoint route), word-first
backward solution of the branch equations with large signed affine tests and
invariant odd-label slices, and a
formal-in-`L = log2 3` certificate-cancellation and
positive-CRT-slice leg on exactly the Farkas
seam the author evidence leaves to L167 — the reverse-word and Farkas legs
structurally disjoint from the author route. The affine, AP-price, survival,
sign-transport, family-bijection, and fenced Farkas conclusions all survived
the attacks; the verdict is limited to the pinned statement's witnessed
inventory and does not enlarge its explicit reader, multiplier, density, or
finite-window fences. The commissioning grader graded that non-author
record and adjudicated the move to tier 1 for that statement. The record
warrants no tier for the changed statement.

This grading record was itself adjudicated **refuted-as-stated** — record
only, no finding on the mathematics and no tier move — on the report of
the later batch fresh-context verification (the report of 2026-07-31;
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/second_batch_report|its report on this record, retained under evidence/verify/]]),
for two record defects, both repaired here: the relied-on keeper legs had
no claim-local home (they are now adopted under `evidence/verify/`, re-run
green from this tree), and the harness was described as unqualifiedly
three-leg-disjoint where the census leg shares the author's
complete-period predicate-scan primitive (the route relation above is now
stated leg by leg). The record warrants exactly what it asserts. A card
the batch report read, L325, changed after it: the
Significance and 'Scope and later progress' paragraphs of its card body
were rewritten to record that L683 supplies the reciprocal-sum floor and
that L325(e) composes with it to exclude the tame face; L325's statement,
proof, evidence and tier were unchanged by that rewrite, and that report
read the earlier text. L325's statement field has since been repaired, clause
(e) now fixing its base time s_0, so that report read an earlier statement.

## Roadmap

- [x] Affine identity, label transport, and the finite-depth exceptional-set
      shape, proved and machine-checked at members ~2^180.
- [x] The consumed exclusion rows proved from the definitions: scaling lemma,
      five layer prices, disjointness, the exact totals inside `T >= t_min`.
- [x] The corrected `K = 1` compound member price, with a standing regression
      that separates the parameter price from the member price.
- [x] Twin transport of every price, including the mirrored compound family.
- [x] Non-eating (exact `1/M` CRT shares), AP-tail survival, and the
      natural-density-zero corollary.
- [ ] The s4/s4b BAR verdict with an explicit upper-natural-density-zero
      quantifier, at `q = 3` and its twin: open. Name the
      covered reading sets `U`, and prove here that L167's closure holds off
      `E` (or cite a premise at tier >= 1 that asserts it).
- [x] Independent whole-statement verification: the batch
      fresh-context adversarial pass returned refutation-failed on the whole
      displayed statement as it stood before the corrections recorded in
      Standing, fenced to the
      witnessed inventory (the earlier-verification paragraph above).
- [x] Grading record adjudicated refuted-as-stated — record only, no tier
      move — by the later batch fresh-context verification ([[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/second_batch_report|its retained report]]); repairs applied: the keeper legs adopted under
      `evidence/verify/` (all three re-run green from this tree) and the
      census leg named as a shared-primitive reproduction rather than a
      disjoint route.
- [x] Refutation-charge review of 2026-10-07, graded PASS with no tier:
      (ii) and (iv) refuted as stated on one sentence each and corrected;
      (v) proof defective, moved to the statement's OPEN part (Standing).
- [ ] A fresh blind review of the corrected statement.
- [ ] Optional evidence repair (F6): replace the three legs of
      `evidence/main.py` that cannot fail and correct its docstring item 5.
- [ ] A `q = 5, 9` decrease kill, if one is wanted: the price sheet here is
      family-uniform, but the kill is the committed instance's.

**Next.** Part (v) is open: name the covered reading sets and prove the
off-`E` closure of L167's system here, then commission a fresh blind review of the
corrected statement. The F6 evidence repair and a `q = 5, 9` decrease kill are
optional. Consumer-side, the terminal-stale row
[[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302]] repoints its
residue-closure supply onto this row's clause (i) and re-verifies whole behind
its own recorded gates; this row stands at tier 0. Any citation of
this row stays inside its fences: the verdict does not enlarge the explicit
reader, multiplier, density, or finite-window fences.
