---
name: wall/wallb/d4_d5/L204_exclusion_ledger
desc: |
  L204 (exclusion ledger + density-0 robustness): exact
  union-over-depth densities of the four killer families of L167 at
  every template (K, m), K in 1..12, m in {0, 2, 4} -- disjoint,
  total 2^-(K+m+6)(2 + 2^(1-K)) -- and the theorem that any
  exceptional set escaping the kill's four-inequality system must
  contain an AP-tail, so the L167 kill holds verbatim off every set
  of density 0, in natural, logarithmic, and Banach density alike.
  Proved; map: shortcut T_{q,c}, committed instance q = 3, c = +1.
tags: []
sources: []
id: L204
statement: |
  Map convention: the shortcut map T_{q,c}(n) = n/2 for n even,
  (q n + c)/2 for n odd, with q odd and c = +-1; the committed
  Collatz instance is (q, c) = (3, +1) and the twin is (3, -1);
  L_q = log2 q. "Density" unqualified means natural density; the
  logarithmic and Banach variants are named explicitly. An AP-tail
  is a set {x : x == a mod M, x >= x*}. MARF and the four killer
  families CLIMB, DESC, JUMP_X1, JUMP_X with their inequality
  system (C1)-(C4) are those of L167 (cited as a bare id; its
  claim folder carries the kill this row extends). Then, at
  (3, +1): (i) EXCLUSION LEDGER (exact). For a template (K, m)
  with K in {1..12}, m in {0, 2, 4}, put t_min = K + m + 6. The
  depth-t CLIMB layer {2^t (2w + 1) - 1 : w >= 0} =
  {x : nu2(x + 1) = t} is the single residue class 2^t - 1 mod
  2^(t+1), of density 2^-(t+1) at every fixed depth; the union
  over t >= t_min is {x == -1 mod 2^(t_min)}, of density exactly
  2^-(K+m+6). The DESC union {x == 0 mod 2^(t_min)} has density
  2^-(K+m+6). The JUMP_X1 union {2^K y : y == -1 mod 2^(t_min)}
  has density 2^-(2K+m+6). The JUMP_X layer at depth t is
  {2^(K-1) z : z == z_t mod 2^(t+2)} with
  z_t = (2^(t+1) r_t - 1)/3 and r_t = 1 for t odd, 5 for t even,
  of exact per-layer density 2^-(K+t+1); its union over
  t >= t_min has density 2^-(2K+m+6). The four unions are
  pairwise disjoint, so containing all four families entirely
  costs exactly d_total(K, m) = 2^-(K+m+6) (2 + 2^(1-K));
  containing only the layers of depth >= T (any T >= t_min) costs
  exactly 2^(1-T) + 2^(1-(K+T)) -- positive for every finite T,
  arbitrarily small as T grows. At K = 1 the compound EVEN3X1
  family ({2z : 3z + 1 = 2^(t+1) w, w odd}, one residue class mod
  2^(t+2) per depth, union density 2^-(t_min+1)) has the same
  AP-layer structure, so every clause of this row covers the
  compound K = 1 certificate verbatim. (ii) THEOREM (density-0
  robustness). Let E be ANY set of positive integers containing
  no AP-tail. Then no MARF R, no delta > 0 and no n0 admit
  R(T^K x) - R(x) <= -delta for all x >= n0 with x not in E: the
  four inequalities (C1)-(C4) still hold and the same Farkas
  combination closes. (iii) COROLLARY. An AP-tail has lower
  natural density 1/M > 0, and residue-class tails have
  logarithmic and Banach densities equal to their natural
  density; hence every E of upper natural density 0 -- or
  logarithmic density 0, or Banach density 0 -- contains no
  AP-tail, and the L167 kill holds verbatim off every density-0
  exceptional set, in all three density notions. (iv)
  POSITIVE-BUDGET FRONTIER (both directions). Necessary: any E
  escaping the four-inequality system contains an AP-tail, hence
  has positive lower density; if it breaks only the direction
  inequalities (C3)/(C4) from depth T0(E) on, its lower density
  is >= 2 * 2^-(K+T0(E)). There is NO uniform positive floor over
  escape strategies: the infimum over escaping E of the density
  is 0, approached by deep-tail schedules, never attained.
  Constructive: valid relaxed certificates off positive-budget
  sets exist (the Terras certificate family, at budget
  eps_3(K)); the minimal budget of a valid relaxed MARF
  certificate at fixed K is not claimed here -- it is an open
  quantity in (0, eps_3(K)]. VERDICT STRUCTURE (two legs, both
  kill-only). SIGMA leg: every object in this row -- the
  killer-family layers, their AP structure, the ledger densities,
  and the theorem's hypothesis class -- is word/AP-defined, and
  word inventories are (q, c)-independent; the twin conjugation
  x -> -x carries nu2(x+1)-layers to nu2(x-1)-layers with
  identical densities, so the row transports verbatim to (3, -1).
  Sign content: NONE in word-defined budgets. K1 leg: the anchor
  and layer structure is family-uniform -- at every q in
  {3, 5, 9} the all-ones class mod 2^s is
  x == -(q - 2)^(-1) mod 2^s with the same 2-power density
  profile, and the climb log-gain K(L_q - 1) > 0 is exact -- so
  the ledger arithmetic reads the multiplier only through L_q and
  the sign of nothing. Consequently the shapes s1a (decrease
  valid above n0 off a natural-density-0 set) and s2-literal (the
  logarithmic/Banach-density-0 variants) FAIL the door's bar:
  the kill reasserts verbatim [map: shortcut T_{q,c}; committed
  instance (3, +1)]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T02:30:00Z
updated: 2026-07-24T12:23:33Z
---

# wall/wallb/d4_d5/L204_exclusion_ledger

[[wall/wallb/d4_d5/_index|..]]

[[wall/wallb/d4_d5/L204_exclusion_ledger/_proof|_proof]]: Proof of L204: the
layer identities and exact ledger by direct congruence computation, disjointness
by nu2 separation, the robustness theorem by AP-tail survival (an AP minus a
no-AP-tail set is unbounded in every layer, so the realization hypothesis of the
recession reduction (P7 of L167's proof) survives and the same Farkas
combination closes), the three-notion density corollary, and the positive-budget
frontier both ways.

[[wall/wallb/d4_d5/L204_exclusion_ledger/doors/_index|doors/]]: Doors of L204:
the open minimal-budget question -- the true minimum density of a valid relaxed
MARF certificate at fixed K, bracketed in (0, eps_3(K)] between the ledger floor
and the Terras family's realized budget.

[[wall/wallb/d4_d5/L204_exclusion_ledger/evidence/_index|evidence/]]: Machine
evidence for L204: word<->class bijection for all six (q, c) at K <= 12,
killer-family replays at members ~2^186, realization-class enumerations,
disjointness, the exact 36-row ledger with deep-tail costs, AP-tail positivity
in natural and logarithmic form, the growing-threshold non-escape, general-q
anchors with twin transport, and the Farkas sign facts.

***

**Significance.** The duty-1 verdict of the measure-relaxed decrease
program (door 4 of the wallb build): the one theorem that prices every
attempt to buy a decrease certificate by throwing away a "negligible"
exceptional set. The kill of record, L167 (cited as a bare id; the MARF
class, the four killer families CLIMB/DESC/JUMP_X1/JUMP_X, and the
recession reduction -- P7 of its proof page -- are its terrain), refutes
every MARF decrease
certificate valid everywhere above a threshold n0. The natural
relaxation -- demand validity only off an exceptional set E of density
0 -- is what this row closes: the killer families are arithmetic
progressions layer by layer, an AP survives the removal of any set
containing no AP-tail, and AP-tails carry positive lower density in
every density notion the relaxation could name. The exclusion ledger
makes the price sheet exact: what it costs, family by family and depth
by depth, for an exceptional set to actually contain the objects that
force the kill. Everything above the ledger floor is genuinely open
terrain -- and the constructive half of that frontier is realized by
the Terras certificate family of
[[wall/wallb/d4_d5/L205_terras_instrument/_index|L205]], the door's
measure instrument, at budget eps_3(K).

**Conventions.** The four killer families and their inequality system
(C1)-(C4) are consumed exactly as L167 states them; this page re-derives
the realization sets as explicit residue classes (the density-bearing
facts) but adds no new family. Depth means the nu2-layer index t; a
layer is one residue class; a family union is a union of layers from
t_min = K + m + 6 up. The seed phrase "density 0 at every depth" for
the layers is the limit statement -- per-depth densities 2^-(t+1) are
positive at every fixed depth and tend to 0 as t grows -- never a
per-depth fact. General finite anchor sets U ride L167's blocks note
unchanged (the scale-independent case; the windows used are the same
four families). The word<->class bijection (length-K parity words
biject with residue classes mod 2^K) is machine-verified for all six
(q, c) in {3, 5, 9} x {+1, -1} at K <= 12 in this row's evidence. No
display decimal participates in any arithmetic; decimals appear only in
annotations marked "display".

**Scope and what is NOT claimed.** No uniform positive budget floor over escape
strategies is claimed: the infimum of escaping densities is 0 (deep-tail
schedules approach it; clause (iv) shows it is never attained). The minimal
valid budget at fixed K is open in (0, eps_3(K)] -- the
[[wall/wallb/d4_d5/L204_exclusion_ledger/doors/minimal_budget/_index|minimal_budget]]
door holds that question. The two dead shapes this row buries are door-shapes
only: s1a died because the anchor family (and every killer layer) is an AP whose
tail no density-0 set contains -- the realization hypothesis of the recession
reduction (P7 of L167's proof) survives the relaxation and the linear
combination closes, so everywhere-above-n0 validity is not the binding
hypothesis at density 0; s2-literal died the same death because killer layers
are residue classes, whose logarithmic and Banach densities coincide with their
natural density. That coincidence was computed, not assumed: sparsity does not
differ across the three notions on AP-structured sets, and any difference would
require non-AP exceptional structure the kill families never need. A replacement
shape must read a positive-density budget, or value-defined structure outside
the word grammar, or leave the linear class.

**The named failed escape** (recorded so nobody retries it):
growing-threshold sets E_g = {x : nu2(x + 1) >= g(x)} with
g -> infinity DO have density 0 -- and do NOT escape. At every fixed
depth t such a set contains only the bounded prefix
{x in layer t : g(x) <= t} of the layer, while the kill consumes the
layer's unbounded tail. Exclusion-by-growing-threshold spends its
budget on exactly the wrong end of each layer.

**How to verify.** [_proof.md](_proof.md) carries the ledger derivation
and the robustness theorem; the layer identities are one-line and the
theorem is elementary. `evidence/main.py` replays the four families at
grid scale (members ~2^186), enumerates the realization-class
identities, checks disjointness, recomputes all 36 ledger rows and the
closed forms in exact rational arithmetic, instance-checks the AP-tail
positivity lemma in natural and logarithmic form, exhibits the
growing-threshold non-escape, verifies the word<->class bijection for
all six (q, c), and checks the general-q anchors with the twin
transport -- exit 0 = green.

**Area frame.** [[wall/_index|The wall chapter's exceptional-set
pricing: door 4's escape coordinate — validity off a "negligible" set —
is priced exactly, layer by layer, and the density-0 relaxation dies
because the killer families are APs whose tails no density-0 set
contains; what stays open is only the positive-budget frontier this
ledger brackets]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. Machine evidence green in quick and full modes,
exact arithmetic throughout. The claim descends from a row of the
prior corpus that survived two independent adversarial audits, both
charged to refute it and both failing: a fresh-context door-program
verification (the theorem's quantifier attacked directly
-- a hunt for a density-0 set eating realizations without containing
an AP-tail -- plus independent AP recounts and disjointness on
[1, 2^22), with the underlying kill certificates re-verified through
the canonical checker), and a second independent re-verification
(contrapositive re-derived, the Farkas closure re-checked
against the kill's own weights, the JUMP_X layer parametrization
re-derived from first principles, verdict confirmed). Two of those
audits' non-blocking observations are folded into this page: the
bijection-coverage phrasing now states exactly what the evidence here
enforces (all six (q, c) at K <= 12, in one leg), and the dependency
posture is explicit -- the kill this row extends is consumed as L167's
statement, reproduced in this row's evidence at the family level, with
the canonical certificate checker never imported at build time. The
two-leg verdict structure (K1 family leg and SIGMA wall leg, run
together, both kill-only) is stated as content in the statement's
verdict clause; it is the door's standing discipline, and this row's
SIGMA disclosure -- sign content NONE in word-defined budgets -- is
what routes any sign-consuming successor shape toward exceptional-set
structure rather than budget arithmetic.

## Roadmap

- [x] Proved: the exact 36-row exclusion ledger (disjoint unions,
  total 2^-(K+m+6)(2 + 2^(1-K))), the density-0 robustness theorem,
  and the three-notion corollary -- the shapes s1a and s2-literal
  fail the door's bar, the kill reasserting verbatim.
- [x] Positive-budget frontier delivered both ways: every escaping E
  contains an AP-tail (positive lower density, no uniform floor,
  infimum 0 never attained); validity is realized constructively at
  eps_3(K) by L205's Terras family.
- [x] Evidence leg green: word<->class bijection at all six (q, c),
  family replays at ~2^186, the full ledger in exact rationals, the
  growing-threshold non-escape, twin transport.
- [x] Descends from a row that survived two independent adversarial
  audits (both failing to refute; non-blocking observations folded
  in) -- history that does not transfer as tier.
- [ ]
  [[wall/wallb/d4_d5/L204_exclusion_ledger/doors/minimal_budget/_index|minimal_budget]]
  -- the true minimal budget of a VALID relaxed certificate at fixed K, open in
  (0, eps_3(K)].
- [ ] Tier re-grade: filed tier 0; the door program reads this row
  as its duty-1 verdict.

**Next:**

1. Area verification ceremony -- the frontier clause and the ledger
   are consumed by the door's verdict structure, and the two frozen
   audits (quantifier hunt, contrapositive re-derivation) script the
   attack.
2. Push minimal_budget from the construction side: a valid
   certificate below eps_3(K) via heavier-tailed exceptional classes
   than the o-count cut H_3(K), priced by the same
   squared-inequality validity test.
3. Alternatively the lower-bound side: a proof that VALIDITY forces
   budget >= f(K) -- it must engage which classes a MARF can afford
   to keep, since family-containment pricing bottoms out at 0.
