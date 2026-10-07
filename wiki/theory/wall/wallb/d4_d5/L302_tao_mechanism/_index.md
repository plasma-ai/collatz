---
name: theory/wall/wallb/d4_d5/L302_tao_mechanism
desc: |
  STALE VERIFICATION — supply repointed onto tier-0 L571 (i); the repointed
  row was adjudicated refuted-as-stated (2026-07-31) and re-scoped
  in place (2026-10-07): M3's drift is stated as a mean, and
  sigma-blindness is stated as not proved, awaiting a
  joint-invariance bridge. Proved: M2, M5, partial-sum identity,
  multiplier sign. L302 (Tao-2019 mechanism classification): the
  strongest known measure-relaxed decrease, reconstructed as M1-M5;
  the family leg inverts drift fuel at q = 5. Source fence: binds to
  the reconstruction, not the paper. Map: Syracuse aggregation of
  T_{q,c}.
tags: []
sources: []
id: L302
statement: |
  Map convention: the shortcut map T_{q,c}(n) = n/2 for n even,
  (q n + c)/2 for n odd, q odd, c = +-1; Syracuse aggregation on odd
  n: Syr_{q,c}(n) = (q n + c)/2^a(n) with a(n) = v_2(q n + c) -- one
  Syracuse step is one odd step plus its full even run. Committed
  instance (q, c) = (3, +1), twin (3, -1); L_q = log2 q.

  SOURCE FENCE (part of the claim surface). The external theorem is
  [std] arXiv:1909.03562 (T. Tao, "Almost all orbits of the Collatz
  map attain almost bounded values", Forum Math. Pi 10 (2022)),
  cited from memory and not re-read for this page. What this claim
  classifies is the mechanism RECONSTRUCTION M1-M5 below, which is
  self-contained and auditable without the paper; if the
  reconstruction misstates the paper, the classification binds to
  the reconstruction. A line-by-line audit of the published argument
  is NOT claimed.

  Statement classified: for any f with f(N) -> infinity,
  Col_min(N) <= f(N) for almost all N in LOGARITHMIC density -- the
  strongest known measure-relaxed decrease for the 3x+1 map, with a
  VALUE-DEFINED exceptional set (orbit-value statistics, not parity
  words).

  Reconstruction (the object classified). M1 (aggregation): as
  above. M2 (nu2 law): over odd n in (0, 2^(A+2)), the counts of
  a(n) = i are EXACTLY 2^(A+1-i) for i = 1..A -- the geometric law
  is an exact census fact at every finite level, and the six tables
  for (q, c) in {3, 5, 9} x {+-1} are IDENTICAL (machine, level
  A = 18); underlying identity: a(n) = i iff n lies in ONE odd
  residue class mod 2^(i+1). M3 (drift): E[a] = 2 exactly under
  M2's law, so the multiplier-and-valuation part of log2(Syr(n)/n)
  has mean L_q - 2; the step identity's term log2(1 + c/(q n)) is
  not dropped exactly and no limiting drift equality is claimed;
  the fuel is the NEGATIVE drift L_3 - 2 < 0. M4 (propagation):
  the offsets of iterated Syracuse maps equidistribute mod 3^k well
  enough to propagate the drift along a first-passage argument below a
  slowly-shrinking barrier; consumed here as a BLACK BOX at
  mechanism level with DECLARED INPUTS: nu2 statistics, value
  magnitudes, 3-adic offsets. M5 (conjugation input):
  q(-n) + 1 = -(q n - 1) as integers, so v_2(q n - 1) =
  v_2(q(-n) + 1) -- the twin's nu2 data IS the original's under
  x -> -x.

  Two-leg verdict. FAMILY LEG (q in {5, 9}): PASSES at mechanism
  level -- sign(L_q - 2) = sign(q - 4) by integer power comparison
  (witness 5 > 2^2), so at q = 5 the drift fuel INVERTS and the
  first-passage direction reverses; the mechanism does not
  transport. Honest phrasing, load-bearing: this is mechanism-fuel
  inversion; the 5x+1 analog STATEMENT is expected-false, NOT
  disproven. SIGMA LEG (twin 3x-1): each declared input transports
  to the twin as a marginal -- M2's law is (q, c)-independent (exact
  census equality), M3 reads only the multiplier, M5 is the
  conjugation identity, and M4's declared inputs are each
  twin-identical as marginals; sigma-blindness at mechanism level is
  NOT proved: it awaits a joint-invariance bridge, since a joint
  reader such as sum_j |x_j| chi_3(r_j) (x_j the values, r_j their
  offsets mod 3, chi_3 the nontrivial character mod 3) changes sign
  under negation while every named marginal is preserved. That the
  reconstruction transports VERBATIM is NOT proved either: it awaits
  the same bridge. The drift port sign(q - 4) is a MULTIPLIER port
  (family content), never a sign port.

  What is NOT decided (the honest residue). Whether the full
  argument's exceptional-set STRUCTURE -- the value-defined
  barriers, the f(N)-threshold sets, the fine 3-adic offset
  statistics -- admits a sigma-variant refinement is not answered
  here, and would not be answered by mechanism-level blindness even
  once proved: M4's offset statistics live mod 3^k, and mod-3 value
  data coupled to nu-parity is exactly where a sigma reader could
  live. The terminal residue conclusion is NOT proved: that a
  sigma-variant refinement, if one exists, must read order-coupled
  value data not present in this reconstruction -- size refinements
  transporting by the same magnitude arguments, residue-alphabet
  refinements collapsing to word data plus an initial label --
  awaits the same joint-invariance bridge; the finite-depth affine
  collapse (L571 (i)) supplies the residue-alphabet collapse only at
  finite depth with explicit windows.
status: proved
standing: stale
tier: 0
depends_on:
  - L571
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T22:12:09Z
---

# theory/wall/wallb/d4_d5/L302_tao_mechanism

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/_proof|_proof]]: Proof of L302: the one-odd-class identity behind the exact
geometric nu2 law and its (q, c)-free census counts, the E[a] = 2
partial-sum identity giving the mean L_q - 2 of the
multiplier-and-valuation part, the conjugation identity, the
black-box reading of the propagation core, and the two-leg
classification -- fuel inversion at q = 5 on the family leg,
twin-identical declared inputs on the sigma leg, with
sigma-blindness not proved.

[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/_index|evidence/]]: Machine evidence for L302: the one-odd-class identity behind the
nu2 law by enumeration for all six (q, c), the exact geometric
census at level 18 with all six tables identical, the conjugation
identity at q in {3, 5, 9}, the drift-port signs by integer power
comparison, and the exact E[a] = 2 partial-sum identity.

***

**Significance.** The external benchmark of the measure-relaxed
decrease program: the strongest known theorem of the door's shape --
decrease demanded almost everywhere rather than everywhere -- placed
on the program's own axes. The bar frame it is measured against is
the exclusion ledger
([[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]], refuted as
stated in clause (i)'s compound-member price and consumed by no proof site
here): door 4 asks whether a measure statement can carry sign-of-c
content, and this claim's answer for the strongest available mechanism --
it cannot, at mechanism level, because every ingredient it reads is
twin-identical -- awaits the M4 joint-invariance bridge named under
Verification record below and carries no warrant until it is supplied. That
makes Tao-2019 (mechanism) an instance of the program's recurring pattern:
the drift discriminator sign(L_q - 2) = sign(q - 4) is a multiplier port
shared with the Terras instrument
([[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205]]) and with
gf1's margin arithmetic (L174/L180) -- three instruments, one port,
no sign content. The residue it leaves open -- whether the
exceptional-set structure itself could host a sigma reader -- is the
question the door's terminal row
([[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]], the
repaired affine collapse, tier 0) bears on within its finite-depth and
witnessed-inventory fences; the terminal residue conclusion awaits the same
joint-invariance bridge, and the residue is held open at the
sigma_variant_refinement door (Scope below).

**Conventions.** "Density" for the classified statement is
logarithmic, as the statement itself demands; everywhere else
density facts are exact census facts at finite level, and every
machine-checked quantity is decided in integer or Fraction
arithmetic (display decimals never enter a verdict). The
reconstruction fixes level A = 18 as the committed census level; the
one-odd-class identity behind the nu2 law makes the census counts a
theorem for every level, so A = 18 is a committed instance, not a
boundary of validity.

**Scope and what is NOT claimed.** The source fence is part of the claim: the
classification binds to the reconstruction M1-M5, not to the published text, and
no line-by-line audit of the paper is claimed
([[../library/tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|the analytic shelf
holds the Tao 2019 primary text, the binding source for retiring this fence]] --
reference-only; nothing from the paper is consumed). The paper's map Col
(3N + 1 on odd N, N/2 on even N) is the corpus's charter map, not this card's
shortcut T_{q,c} and its Syracuse aggregation. The
[[../library/tao_2019_almost_all_orbits/theorem_1_3|Theorem 1.3 extraction]]
(arXiv:1909.03562v7, page 3) states the conclusion with strict
Col_min(N) < f(N); the statement's `<=` is the weaker form the abstract on
page 1 prints. The statement's "strongest known" predates the library's
[[../library/mazur_2026_natural_density_log_time/theorem_1_1|Mazur Theorem 1.1
card]] (claims checked, proof not verified), which states a natural-density,
logarithmic-time strengthening of the same conclusion. The family leg proves
fuel inversion at q = 5, not falsity of the 5x+1 analog statement.
Mechanism-level sigma-blindness
does not decide whether the full argument's exceptional-set structure admits a
sigma-variant refinement -- that residue is stated in the claim and held open at
the
[[research/wall/wallb/d4_d5/tao_mechanism_l302/doors/sigma_variant_refinement/_index|sigma_variant_refinement]]
door. M4 is consumed as a black box: nothing here re-proves or audits the
Fourier/first-passage core, and the classification reads only its declared
inputs.

**How to verify.** [_proof.md](_proof.md) derives the reconstruction's
exact facts (the one-odd-class identity and the census counts, the
E[a] = 2 identity, the conjugation identity, the drift-port signs)
and assembles the two-leg verdict from them.
[evidence/main.py](evidence/main.py) checks every machine fact:
the one-odd-class identity by enumeration for all six (q, c), the
level-18 census with all six tables identical, the conjugation
identity at q in {3, 5, 9}, the drift-port signs by integer power
comparison, and the exact partial-sum identity behind E[a] = 2.

**Area frame.** [[theory/wall/_index|The wall chapter's external benchmark
placed on the program's own axes: the strongest known measure-relaxed
decrease is reconstructed and classified — its drift fuel inverts at
q = 5 through the shared multiplier port, while its mechanism-level
sigma-blindness awaits the M4 joint-invariance bridge — with the source
fence kept loud and the one open residue routed into the exceptional-set
structure, not the mechanism]].

**Standing.** **STALE VERIFICATION.** The whole-row
verification on record was graded against a statement whose final
consequence sentence consumed the refuted-as-stated
[[theory/wall/wallb/d4_d5/L249_affine_collapse/_index|L249]] to close the
exceptional-set residue, so that verification chain is invalid even though
the M1–M5 reconstruction fragments remain separately supported. The supply
is repointed onto L571's clause (i) (next paragraph), but no fresh whole-row
verification has been graded against the repointed statement: the row
remains author-recorded at status `proved`, tier 0, and may not be newly
cited until that pass lands.  Stale does not by itself assert that the
proposition is false; the later adjudication of the repointed row as
refuted-as-stated, and what survives it, is under Verification record below.
On 2026-10-07 the statement was re-scoped in place on the owner's review
ruling: M3's drift is stated as the mean L_q - 2 of the
multiplier-and-valuation part of log2(Syr(n)/n), with no limiting drift
equality claimed, and the sigma leg's mechanism-level blindness, its
"transports VERBATIM" and the terminal residue conclusion are stated as not
proved, awaiting a joint-invariance bridge; status stays `proved` at tier 0
on the surviving fragments (M2's census, M5, the partial-sum identity, the
multiplier-sign discriminator and the family leg's fuel inversion at q = 5).

The repair's shape was fixed by reconciliation audit and the repoint is
landed. What the residue closure and the M4 interface consume is the
finite-depth affine-collapse package: the depth-`i` affine identity with
its sign-linear window constant `C_i` (linear in `c`, hence negating
under the twin) and the label transport that carries residue alphabets
across it. The supply is
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]] clause (i),
which carries the package, proved at tier 0. The whole L571 statement as
then pinned survived independent fresh-context adversarial verification
(the batch verification's L571 section of its report of 2026-07-30, retained as
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/report|the
verification report kept under L571's evidence/verify/]];
refutation-failed, fenced to the pinned statement's witnessed inventory),
but a later refutation review found clauses (ii) and (iv) refuted as stated
on one sentence each (both corrected) and moved clause (v) to L571's open
part, and L571 now stands at tier 0; clause (i) was not among its findings.
L571's clause-(i)
fence, finite depth with explicit windows and no infinite-horizon
density claim, covers exactly what this row consumes. No proof site on
this row consumes
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]]'s false
compound-member price — its former `depends_on` edge was decorative,
which the corpus law forbids, and is dropped — so this row does not
inherit that defect. The
predecessors [[theory/wall/wallb/d4_d5/L249_affine_collapse/_index|L249]] and
[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/_index|L560]] remain
refuted as stated and supply nothing here. The repoint alone does not
lift `standing: stale`: a fresh whole-row verification of this row must
be graded first — gated on the upstream verification of this row's
supply rows, sequenced behind the L195/L196/L200 verification pass
(the roadmap records
the gate). Until that graded pass, the cards and ledger state the
truth, and the remaining chain is named.

**Verification record.** The repointed whole row was adjudicated
**refuted-as-stated** on the report of the later batch fresh-context
verification (the report of 2026-07-31;
[[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/report|its retained report]])
— the verdict binds to the frozen, self-contained M1–M5
reconstruction and its repointed supply, never to the cited external
paper — and this record repairs the row's account to its surviving
strength. Survives: M2's exact census (the one-odd-class identity,
six identical tables), M5's conjugation identity, the geometric
partial-sum identity `sum_{i<=K} i 2^-i = 2 - (K + 2) 2^-K`, and the
multiplier-sign result `sign(L_q - 2) = sign(q - 4)`. Gaps, as the
report names them:

- **M3.** The exact step identity is `log2(Syr(n)/n) = log2 q - a(n)
  + log2(1 + c/(q n))`; M2 fixes the distribution of `a(n)`, not the
  last term, and over every finite positive-odd census the product of
  the omitted factors is strictly greater than 1 at `c = +1` and
  strictly inside `(0, 1)` at `c = -1` — the correction cannot be
  dropped exactly. A limiting formulation could repair the drift
  statement; the frozen row neither states nor proves one.
- **M4.** Declaring the input types (nu2 statistics, value
  magnitudes, 3-adic offsets) does not entail that every joint reader
  of their data commutes with negation: two cells with valuation
  multiset `(1, 1)`, magnitudes `(8, 1)` and uniform unit offsets
  `(1, 2)` mod 3 negate to offsets `(2, 1)` — every named marginal
  preserved — while the admitted joint reader
  `R = sum_j |x_j| chi_3(r_j)` (`chi_3(1) = 1`, `chi_3(2) = -1`)
  changes from 7 to -7. The repointed supply, L571 clause (i), proves
  fixed finite windows only and expressly disclaims infinite-horizon
  density, so no quantified interface theorem closes M4's propagation
  gap. The sigma-leg consequence sentences — "M4's declared inputs
  carry no sign(c) reader", "the reconstruction transports verbatim",
  and the terminal residue conclusion — await that joint-invariance
  bridge and carry no warrant until it is supplied.

The stale marker stays; nothing in this record lifts it. The author
evidence gate remains green but carries no leg for the load-bearing
M4 clause or for the actual logarithmic-ratio equality — recorded so
that no green run is read as covering them.

**Source-fence pricing.** An abstract-level literature check corroborated
the reconstruction against the paper's stated theorem and mechanism; the
source fence survives that corroboration because a line-by-line audit
remains un-claimed.

## Roadmap

- [x] Supply chain re-established: the corrected successor
  [[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]] survived
  independent whole-statement verification (fenced to its witnessed
  inventory; L571 has since dropped to tier 0, with clause (i) intact) and
  the repoint onto its clause (i) is applied
  at every supply site (statement, proof, doors).
- [ ] Fresh whole-row verification graded — only that pass lifts
  `standing: stale`; until it lands this row may not be newly cited.
  Explicit gate: the pass remains gated on the upstream verification
  of this row's supply rows, sequenced behind the L195/L196/L200
  verification pass (the unverified
  roots under the d2_d3 lifts), which has not landed.
- [x] Repoint record adjudicated refuted-as-stated by the later batch
  fresh-context verification ([[theory/wall/wallb/d4_d5/L302_tao_mechanism/evidence/verify/report|its retained report]]); repairs
  applied: the record re-scoped to the surviving legs with the M3/M4
  gaps stated (the verification record above), the decorative L204
  dependency edge dropped, the stale marker kept.
- [x] Proved and audit-surviving: M2's one-odd-class identity and the
  level-18 census with all six tables identical, the exact partial-sum
  identity behind E[a] = 2, the conjugation identity M5, and the
  multiplier-sign discriminator behind the family leg's fuel inversion
  at q = 5.
- [ ] The M3 drift equality as an exact statement of the actual
  logarithmic ratio, and the sigma leg's M4 entailment (the
  joint-invariance bridge): named gaps under the verification record;
  the sigma-blindness verdict awaits them.
- [x] Evidence green: every machine fact re-checked in integer or
  Fraction arithmetic; the census counts a theorem at every level
  via the one-odd-class identity.
- [x] Source fence carried on-row: the classification binds to the
  reconstruction, not the published text; corroborated at abstract
  level by prior verification without claiming a line-by-line
  audit.
- [ ]
  [[research/wall/wallb/d4_d5/tao_mechanism_l302/doors/sigma_variant_refinement/_index|sigma_variant_refinement]]
  open: whether the full argument's exceptional-set structure (value barriers,
  f(N)-thresholds, fine 3-adic offset statistics) admits a sigma-variant
  refinement -- undecided by mechanism-level blindness.
- [ ] Tier 0: author-recorded on this tree; the prior dual-verifier
  provenance is recorded but confers no tier here.

**Next:**

1. Push the sigma-variant question where the door points: a
   candidate must read order-coupled value data outside the
   cylinder + v_2 + |n| grammar and survive the affine collapse
   (L571); constructing one or proving none exists closes the door.
2. A line-by-line audit of the published argument would bind the
   classification to the paper and retire the source fence -- not
   claimed, deliberately.
3. Independent fresh-context verification on this tree to re-earn
   the tier.

## Research

Approaches and exploratory work concerning L302 are collected in
[[research/wall/wallb/d4_d5/tao_mechanism_l302/_index|its research collection]].
