---
name: theory/wall/wallb/d4_d5/L249_affine_collapse
desc: |
  REFUTED AS STATED — the frozen BAR-verdict proof consumes the
  L204 exclusion ledger (tier 0 at filing, since refuted as
  stated). L249 (general affine collapse):
  every Syracuse-orbit label n_i mod m is a word-affine function
  of the initial label, so joint value-residue exceptional sets
  are (initial-label class) x (word data). The initial label
  cannot eat (exact 1/m CRT shares) and carries no sign (six
  identical censuses; twin = relabeling r -> -r): shapes s4 and
  s4b are dead. Map: Syracuse over shortcut T_{q,c}.
tags: []
sources: []
id: L249
statement: |
  Map convention: Syracuse aggregation Syr_{q,c}(n) = (q n + c)/2^a,
  a = v_2(q n + c), over the shortcut map T_{q,c}(n) = n/2 (n even),
  (q n + c)/2 (n odd); q odd, c = +-1; committed instance
  (q, c) = (3, +1), twin (3, -1); family axis q in {3, 5, 9}. Along
  an orbit n_0, n_1, ... write a_i for the i-th valuation and
  A_k = a_0 + ... + a_(k-1) (A_0 = 0).

  THEOREM (general affine collapse). Fix q odd >= 3, c = +-1, m odd
  >= 3, and a depth k >= 0. For every odd n_0 (either sign) and
  every i <= k: n_i 2^(A_i) = q^i n_0 + C_i with
  C_i = c sum_(j<i) q^(i-1-j) 2^(A_j) (exact integers; induction on
  i). Since m is odd, 2 is invertible mod m, so n_i mod m =
  (q^i (n_0 mod m) + C_i) inv_m(2^(A_i)): the label sequence mod m
  is a word-determined affine image of the initial label. Hence the
  entire joint sequence ((n_i mod m)_(i<=k), (a_i mod 2)_(i<k)) is a
  pointwise function of (n_0 mod m, exact word, c), and for EVERY
  predicate Phi on joint sequences the exceptional set
  E_c(Phi) = {n_0 odd : Phi} equals {n_0 odd : Psi_c(n_0 mod m,
  exact word)} for the substituted predicate Psi_c -- exact set
  equality at every finite depth. FENCE: all statements are at
  finite depth with explicit windows; no density claim about
  infinite-horizon statistics is made (an increasing union of
  finite-depth sets does not inherit per-depth density bounds).

  MEMORYLESS COROLLARY (q == 0 mod 3). At q in {3, 9}: q^i == 0
  mod 3 for i >= 1, so the affine map's n_0-coefficient dies and
  n_i == c (-1)^(a_(i-1)) mod 3 for i >= 1, never 0: past step 0
  the mod-3 label reads (c, previous nu-parity) alone. This is the
  registered sigma-variant reader of shape s4 -- and it is exactly
  why the reader dies: at q = 3 the label reads c precisely because
  it reads nothing dynamical. FAMILY LEG (corrected from the
  shape's specification): at q = 5 the label recurses --
  n_(i+1) == (c - n_i)(-1)^(a_i) mod 3, with c recoverable from
  consecutive labels as c == n_i + (-1)^(a_i) n_(i+1) mod 3 -- yet
  STILL collapses through the affine identity: memorylessness, not
  collapse, is the q == 0 mod 3 special feature. The collapse is
  FAMILY-UNIFORM and MODULUS-UNIFORM; the kill transports verbatim
  to q in {5, 9} and every odd m.

  BAR VERDICT (shapes s4 + s4b: BAR-FAIL). A door-4 candidate built
  from the joint reader must exhibit decrease off a small
  exceptional set. By the collapse it can consume only (a) word
  statistics -- whose inventories are (q, c)-independent with sign
  content NONE (the exclusion-ledger rows) -- and (b) the initial
  label n_0 mod m, for which three facts close the door:
  (i) CRT NON-EATING: every killer layer meets every initial-label
  class mod m in EXACT 1/m shares (each layer's w-parametrization
  is an AP with 2-power modulus, coprime to m) -- the initial label
  cannot eat; all eating is word-side at the committed ledger
  costs, where anomalous statistics DO eat cheaply (climb-anchor
  labels are CONSTANT == -c mod 3 past step 0; mod 5 they are
  2-periodic via x -> 4x + 3, maximally non-equidistributed).
  (ii) CENSUS c-INDEPENDENCE: the joint (n_0 mod 3, exact word)
  censuses over full residue windows are IDENTICAL for all six
  (q, c) -- every regular cell counts exactly 2^(N-A-1), c-free and
  q-free (each Syracuse word to depth M is one odd class mod
  2^(A+1): the word is the T-parity word 1 0^(a_0 - 1) ... 1 of
  length A + 1, and length-k T-words biject with classes mod 2^k).
  (iii) TWIN RELABELING: the conjugation s(x) = -x maps Syr_(3,-1)
  orbits of positives to Syr_(3,+1) orbits of negatives termwise
  with equal valuation words, so it acts on every residue alphabet
  as the FIXED RELABELING r -> -r mod m and on window constants as
  C_k -> -C_k. STEELMAN, answered: the memoryless identity is
  sign-DIAGNOSTIC (with c = +1 substituted it is true on the +1
  family, false on the twin) but a TAUTOLOGY of its own family --
  true on every orbit of that family INCLUDING any divergent one --
  so conditioning on it excludes nothing; a diagnostic sentence is
  not a decrease statement. THE KNIFE-EDGE, disclosed: MENTIONING c
  is not READING c. The operative test is whether some INTEGER-SIDE
  quantity (census, budget, validity domain, forced consequence)
  DIFFERS between the signs; here every such quantity is
  c-independent by (i)-(iii): SIGMA-BLIND in the operative sense,
  the reader's sigma-variance notational. Interval-restricted
  censuses are equal only up to a +-1 boundary term per cell edge
  -- a shift-unstable artifact no forcing statement can consume.

  s4b (general residue alphabets, registered and killed together):
  the collapse is modulus-uniform; the honest
  equidistribution-among-units target is negation-symmetric (the
  uniform distribution is invariant under r -> -r), so it
  transports verbatim; a biased target's truth set is an
  (initial-label x word) set with c-independent inventory, carried
  by the relabeling to the mirror-biased target -- the biased
  family is one word-level statement plus the relabeling. General
  grammar line: statement families closed under a fixed alphabet
  relabeling with c-independent censuses carry no consumable sign
  content -- the measure-side mirror of the relabeling-covariance
  no-go (L53).
status: refuted
tier: 0
depends_on:
  - L204
created: 2026-07-24T03:55:00Z
updated: 2026-10-07T20:38:32Z
---

# theory/wall/wallb/d4_d5/L249_affine_collapse

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L249_affine_collapse/_proof|_proof]]: Proof of L249: the affine collapse by induction, the label
transport and pointwise joint reconstruction, the memoryless
corollary with the corrected q = 5 family structure, the CRT
non-eating shares, the census identity with exact cell counts,
the twin relabeling, and why the registered reader (and every
residue-alphabet generalization) cannot support a decrease.

[[theory/wall/wallb/d4_d5/L249_affine_collapse/evidence/_index|evidence/]]: Machine evidence for L249: the exact collapse identity and label
transport at members ~2^180 for all six (q, c) and all odd moduli
in {3, 5, 7, 9, 15}, the memoryless corollary exhaustively,
pointwise joint reconstruction and predicate set equality, anchor
and four-family label responses with hard-asserted coverage,
exact 1/m CRT shares, the six-way census identity (one sha256,
cells 2^(N-A-1)), the twin relabeling, and the window constant
negation.

***

**Significance.** The terminal row of door 4: the row that killed
the door's last two shapes (s4, the orbit-value joint reader; s4b,
its general-residue-alphabet extension) and closed the program. The
shape specification demanded a reader of VALUE data outside the
cylinder + v_2 + |n| grammar, and named the joint statistic
(n_i mod 3, a_i mod 2) -- a genuinely sigma-variant datum on its
face. The collapse theorem shows the reader's residue coordinate is
word data plus one initial label: nothing dynamical survives at any
finite depth, for any odd modulus, in any family member. What
killed the shape is not pairing symmetry (the registered
obituary-scope guess) but the map's own affine structure over
congruence alphabets. The verdict arithmetic benches against the
exclusion ledger
([[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]]): killer
layers meet every initial-label class in exact 1/m shares, so the
label coordinate adds zero eating power to the committed word-side
costs. The two shape post-mortems feeding this row's specification
are the Tao-mechanism residue
([[theory/wall/wallb/d4_d5/L302_tao_mechanism/_index|L302]]) and the
valuation-window design rule
([[theory/wall/wallb/d4_d5/L303_valuation_windows/_index|L303]]).

**Conventions.** "Density" unqualified is natural density; every
verdict quantity is decided in exact integer arithmetic (no
floats). Words are Syracuse valuation words (a_0, ..., a_(k-1));
parity words are T-parity words; the two are interconvertible (one
Syracuse step of valuation a = one odd T-step + a - 1 even
T-steps). The registered-shape provenance is part of this row's
committed surface: the s4 specification demanded, kill-only, (1) a
bar/duty-1 run with the anchor test first and the exclusion ledger
computed, (2) a SIGMA leg exhibiting a statement that actually
consumes c (-1)^a (not mod-3 data entering through symmetric
functionals), (3) a family leg stating the exact q = 5 statement
and showing it fails or degenerates, and (4) the census pattern for
any certificate-emitting form. The verdict discharges all four: the
anchor responses are computed exactly, the SIGMA leg finds every
consumable quantity c-independent, the family leg lands as the
corrected family-uniformity disclosure, and the row emits no
certificates.

**Scope and what is NOT claimed.** All collapse statements are at
finite depth with explicit windows; no density claim is made about
infinite-horizon joint statistics -- they are pointwise functions
of (n_0 mod m, full word, c) by the same identity, but any density
assertion about them would need its own tail argument, and none is
made. The census cell law 2^(N-A-1) is an INITIAL-label x word
inventory over full residue windows, not an along-orbit frequency
law: no along-orbit equidistribution of labels is claimed anywhere
on this page (the climb anchor's constant mod-3 label shows how
false such a law would be on thin sets). Interval-restricted
censuses match only up to boundary terms; no statement consumes
them. The kill is of door-4 shapes (measure-relaxed decrease off a
small exceptional set); diagnostic uses of the memoryless identity
-- as a family fingerprint -- remain true and remain useless for
decrease.

**How to verify.** [_proof.md](_proof.md) carries the induction, the
transport algebra, the corollary and its family structure, the CRT
shares argument, the census cell law, the relabeling argument for
s4b, and the verdict logic. [evidence/main.py](evidence/main.py)
checks every load-bearing numeric: the exact identity and label
transport at members ~2^180 (all six (q, c), all m in
{3, 5, 7, 9, 15}), the memoryless corollary exhaustively to 2^16
with the q = 5 recurrence and c-recovery, pointwise reconstruction
and predicate-level set equality, the anchor label responses (mod-3
constancy, mod-5 2-periodicity, twin negation and conjugation
pairing) and the four-family responses with >= 3 odd iterates
hard-asserted per member, general-q anchors at members ~2^188, the
exact 1/m CRT shares, the six-way census identity with exact cell
counts and one sha256, the twin relabeling, and the window constant
negation.

**Area frame.** [[theory/wall/_index|The wall chapter's door-closing brick
for door 4: the map's own affine structure over congruence alphabets
collapses every joint value-residue reader to word data plus one
non-eating initial label — the terminal row that killed the last two
registered shapes, with the knife-edge disclosed: MENTIONING c is not
READING c]].

**Standing.** **REFUTED AS STATED.** The consuming site is the frozen
proof's BAR-entailment passage (`_proof.md` Section 3, paragraph (a),
the word-eating ledger): its claim that every committed ledger cost is
priced exactly by L204 is load-bearing for the filed terminal verdict.
L204 stood at tier 0 at verdict filing and has since been refuted as
stated at its clause (i) compound EVEN3X1 price. On 2026-10-07 a further
defect was noted in the same paragraph (a) and left in the frozen text: its
parenthetical "the word<->class bijection is the same for all six (q, c)" is
false, since the six maps are per-family bijections that are pairwise distinct
(valuation 1 is the class 3 mod 4 under (3, +1) and 1 mod 4 under (3, -1)), as
L560's refutation records; the count-level claims (cell counts 2^(N-A-1),
identical censuses) are unaffected.

This is a proof-standing refutation: it is not a counterexample to the
proposition.  The general affine identity, label transport, backward word
solve, regular-cell census, and twin relabeling survived as proper fragments.
The full frozen row nevertheless cannot retain `proved` standing because
whole-statement fidelity includes its consequence sentences and load-bearing
imported steps.  No repaired theorem is filed under this id; the replacement
chain minted its own claims: the self-contained restoration
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]] (itself refuted
as stated) and its one-clause narrowing
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]].

## Roadmap

- [x] Contract-complete verification outcome booked: refuted as stated at
  the frozen pin of 2026-07-26 by the grade of the second independent
  verifier's report, recorded on
  [[theory/wall/wallb/d4_d5/L249_affine_collapse/evidence/verify/_index|evidence/verify/]].
- [x] The exact unproved load-bearing premises and consuming sites are
  recorded above; the bar was not rewritten.
- [x] No repair is carried under this immutable claim id.  The replacement
  theorems carry their own ids and evidence:
  [[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]] (refuted as
  stated in turn) and its one-clause narrowing
  [[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]].

**Next.** Nothing on this id -- the refutation is terminal. The successor
chain runs through [[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]]
to [[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]], which
carries the row's surviving content.
