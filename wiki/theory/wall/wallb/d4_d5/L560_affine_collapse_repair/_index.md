---
name: theory/wall/wallb/d4_d5/L560_affine_collapse_repair
desc: |
  REFUTED AS STATED — statement (iv)'s sub-clause "the word<->class
  bijection is identical" is false: the six maps are pairwise
  distinct and the all-ones anchors differ already mod 4; every
  other clause survived verification. Successor to refuted L249;
  the one-clause narrowing is refiled as L571. L560: labels are
  word-affine, cannot eat, carry no sign; word-side eating priced
  by a self-contained AP sub-ledger. Map: shortcut T_{q,c}.
tags: []
sources: []
id: L560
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
  the K = 1 compound family is disjoint from all four; for every
  T >= t_min the four-family cost at depth >= T is exactly
  2^(1-T) + 2^(1-(K+T)) -- positive for every finite T, arbitrarily
  small as T grows -- which at T = t_min is
  d_total(K, m) = 2^-(K+m+6) (2 + 2^(1-K)); the K = 1 five-family cost
  at depth >= T is 3 * 2^-T + 2^-(T+2), which is 13/512 at T = 7.

  (iii) NON-EATING AND SURVIVAL. Every layer of (ii) is an AP
  base + step * w with step a power of two, so for odd M it meets
  every initial-label class in exact 1/M shares: cutting by the
  initial label removes a fixed 1/M proportion of every layer at every
  depth and can never remove a family; all eating power lies in the
  word coordinate. If E contains no AP-tail {x == a mod M, x >= x*}
  then A \ E is unbounded for every AP A; an AP-tail has natural
  density 1/M > 0, so every E of upper natural density 0 contains no
  AP-tail.

  (iv) SIGN AND FAMILY. Conjugation x -> -x carries v_2(x + 1)-layers
  to v_2(x - 1)-layers and the compound family {2z : v_2(3z + 1) =
  t + 1} to {2z : v_2(3z - 1) = t + 1}, bijectively, with residues
  negated and every modulus, density and total unchanged: the
  corrected compound row transports verbatim to (3, -1). Sign content:
  NONE in these word-defined budgets -- the equality of prices holds
  AFTER the sign-sensitive relabeling, not by ignoring the sign-site.
  For every q in {3, 5, 9} and c = +-1 the all-ones class mod 2^s is
  x == -c inv(q - 2) mod 2^s and the word<->class bijection is
  identical, so the price sheet is family-uniform; a q = 5, 9 decrease
  kill is NOT claimed.

  (v) VERDICT (BAR-FAIL for s4 and s4b, kill-only). At the committed
  instance (3, +1) and its twin (3, -1), for every template (K, m) in
  the grid and every E of UPPER NATURAL DENSITY 0: there is no MARF R,
  no delta > 0 and no n_0 with R(T^K x) - R(x) <= -delta for all
  x >= n_0 with x not in E. Consequently no statement of shape s4 (the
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
status: refuted
tier: 0
depends_on:
  - L167
created: 2026-07-27T14:10:38Z
updated: 2026-10-07T20:11:40Z
---

# theory/wall/wallb/d4_d5/L560_affine_collapse_repair

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_proof|_proof]]: Proof of L560: the affine collapse identity and label transport by
induction, the corrected self-contained exclusion sub-ledger
(scaling lemma, five killer layers, disjointness, deep-tail costs
inside their scope), AP-tail survival and the natural-density-zero
corollary, twin transport of every price, and the s4/s4b BAR
verdict at q = 3 off an upper-natural-density-zero exceptional set,
citing L167 (author-recorded, tier 0) for the Farkas closure only.

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/_index|evidence/]]: Machine evidence for L560: the affine identity and label transport
at members ~2^180 for all six (q, c) and odd M in {3, 5, 7, 9, 15},
pointwise joint reconstruction, the scaling lemma exhaustively,
every layer price by definition-scan over complete periods, the
parameter-versus-member regression on the compound K = 1 family, the
36 exclusion cells and the five-family census, twin transport, the
family-uniform bijection and anchors, exact CRT shares, and finite
AP-tail instances.

***

**Significance.** The repaired terminal row of door 4. Its predecessor L249
established the collapse — the joint value-residue reader is word data plus one
initial label — but filed its BAR verdict on top of an imported price sheet, and
that import was the row's undoing: the exclusion ledger it consumed stood at
tier 0, and one of the rows it consumed is false as displayed. The compound
`K = 1` family is a set of even starts `x = 2z`, and its price had been recorded
at the modulus and density of the *parameter* `z` — one factor of two per depth,
and one factor of two in the union. This row keeps the collapse, proves the
exclusion prices it needs from the definitions instead of importing them, states
the corrected compound price, and carries an explicit exceptional-set quantifier
(upper natural density `0`) where its predecessor said only "small". What
survives is the same kill; what changes is that nothing false or unwarranted
holds it up.

**The sign-site.** The `+1` of `3x + 1` enters these budgets exactly twice: as
the carry condition `v_2(x + 1) = t` that fixes the CLIMB residue `-1`, and as
`3z + 1 = 2^(t+1) w` that fixes `z_t` for JUMP_X and the compound family. The
twin engages both — `v_2(x - 1)` and `3z - 1` — and the price sheet is unchanged
because negation is a bijection of each layer onto its mirror with the residues
negated and the moduli fixed. "No sign content" is that proved equality, never a
sign-blind heuristic.

**Dependency roles.**
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167 supplies the
imported certificate system and Farkas closure]], including the `K = 1`
compound closure that uses the fifth family — L167 states that family by its
parameter congruence `z == -inv(3) mod 2^(t+1)` and asserts no density for
it, so nothing imported here carries the defective price; the affine identity
and transport, the entire corrected price sheet, non-eating and survival, and
the verdict are proved in `_proof.md`.

**How to verify.** Read `_proof.md` in order: Lemma 4 (scaling) is the pivot —
every price in Lemma 5 is one application of it, and the corrected compound row
is the case `k = 1`. Then run `evidence/main.py` (exit 0 = green; `--quick` for
the reduced ranges). The evidence carries a standing regression that asserts the
parameter price and the member price *separately* for the compound family, so a
future edit that conflates them turns the suite red rather than passing quietly.

**Standing.** **REFUTED AS STATED.** Statement (iv) asserts "the word<->class
bijection is identical" across the six `(q, c)`, and the proof commits to the
strong reading (Lemma 8(a), final sentence: "literally the same map for all six
`(q, c)`"); that is false. Each map is a bijection — Lemma 8(a)'s
well-definedness and injectivity argument is correct — but the six maps are
pairwise distinct: `word(1)` at `s = 2` is `(1, 0)` under `(3, +1)` and `(1, 1)`
under `(5, +1)`, and the displayed sentence's own anchor
formula `-c inv(q - 2) mod 2^s` sends the all-ones word to classes that differ
already mod 4, so the sentence refutes itself. The evidence module's
cross-`(q, c)` comparison was a dead branch that can never fire once
bijectivity holds, so the suite ran green while the clause was false. Verdict from independent
fresh-context whole-row verification at the pin frozen for the review of
2026-07-27 (charged to refute; report and keeper harness adopted at
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/_index|evidence/verify/]]);
clauses (i), (ii), (iii), (v) and the remainder of (iv) survived that attack.
That pin is not in this repository's history; the pages it froze are
preserved as plain files under `evidence/assets/frozen_subject/`.
Family-uniformity of the price sheet is rescuable from per-`(q, c)` bijectivity
alone, and the one-clause narrowing is refiled as
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]]. This row's
statement, proof, and evidence bytes are frozen apart from the dated tier-gloss
correction below; the id stays refuted as
stated, permanently, like its predecessor L249. Correction (2026-10-07): the
statement's two glosses on L167 read "cited at tier 1", the standing recorded
as of 2026-09-17T18:18:48Z, and now read "cited at tier 0", L167's ledger tier
since it was lowered on 2026-09-17T20:31:07Z; the frozen copy under
`evidence/assets/frozen_subject/` keeps the reviewed wording.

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
- [x] The s4/s4b BAR verdict with an explicit upper-natural-density-zero
      quantifier, at `q = 3` and its twin.
- [x] Independent whole-statement verification: **refuted as stated** at
      statement (iv)'s bijection-identity sub-clause (fresh-context reviewer,
      reviewed on 2026-07-27; report and keeper harness adopted at
      `evidence/verify/`). Clauses (i), (ii), (iii), (v) and the remainder of
      (iv) survived.
- [x] Terminal for this id: the one-clause narrowing is refiled as
      [[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]]; a `q = 5, 9`
      decrease kill was never claimed and moves, if wanted, with the successor.

**Next.** Nothing on this id. The narrowed successor
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]] carries the row's
surviving content and its own verification obligation.
