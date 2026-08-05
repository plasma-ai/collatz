---
name: wall/foundations/L586_recorded_transport_pair_form/evidence/verify/component_report
title: Fresh-context audit of the D1-D3 and Theorem R lots
desc: Contract-complete verify-steward report on the two lots frozen at 000f274e3b86af8167b2a0700c6a80094d9da96b.
tags: []
sources:
  - https://doi.org/10.1017/CBO9780511721434
  - https://api.pageplace.de/preview/DT0400.9781107107939_A23693114/preview-9781107107939_A23693114.pdf
created: 2026-07-29T19:03:28Z
updated: 2026-07-29T19:03:28Z
---

# Fresh-context audit of the D1-D3 and Theorem R lots

**Outcome label: Partial result.** The mathematical cores of claims 1a--1e and
2a--2d survived independent derivation and adversarial tests. Claim 1f has a
direct logical counterexample and is refuted-as-stated. Two evidence-surface
findings are filed alongside the surviving claims: the frozen lot-1
reproducibility assertion cannot be rerun from the pinned bytes (its promised
checks live at author scratch paths with zero committed files), and claim 2c's
frozen N9 evidence paragraph is an unasserted print block. Both findings are
promotion-blocking material for the commissioning chain but do not falsify
the docket's exact claim statements, so the claim-level verdicts below are one
`refuted-as-stated` verdict (1f) and nine `refutation-failed` verdicts. These
are candidate audit verdicts only; this report makes no tier move.

## Header block

- Verify vehicle: `verify_d1d3_thmr`.
- Frozen source branch: `main.collatz.research`.
- Pinned commit:
  `000f274e3b86af8167b2a0700c6a80094d9da96b` (tree
  `7e40a55312bfb5cea5272d6f9f6b229111bbb993`).
- Lot 1 claim/proof artifact, read as a whole at the pin: the authoring
  cell's node-memory `obstruction_draft.md` (node branch
  `main.collatz.research.bt_d1_d3_cell`).
- Lot 1 definitional context, read at the pin:
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/_index.md`,
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/d1_d3_orbit_partition_enrichment/_index.md`,
  and
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/one_object_reduction/_index.md`.
- Lot 2 claim/proof pages, read at the pin:
  `math/g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/_index.md`
  and the D4 paragraphs of
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/one_object_reduction/_index.md`.

- Lot 2 code tree, read in full at the pin:
  `math/g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/`,
  including `_index.md`, `main.py`, `rv_check.py`, `sharpness_check.py`,
  `feasibility_check.py`, and `output/`.
- Every frozen byte above was extracted with
  `git archive 000f274e3b86af8167b2a0700c6a80094d9da96b <path>`,
  then read under the verify node's own scratch `tmp/pin/` extraction. No
  working-tree version of a frozen artifact was used.

## Independence

The four isolation facts were read from command output rather than inferred.

1. PREPARE printed a committed-clean worktree and no merge commit on this
   branch before the commissioner installed this node's seed, plan, and
   isolation record. EXECUTE again printed no `MERGE_HEAD` and no merge commit
   on the verify branch. The later in-node files are the commissioned write
   surface, not imported mathematical work.
2. PREPARE's first merge-base against `main.collatz.research` was the pin
   `000f274e3b86af8167b2a0700c6a80094d9da96b`. At EXECUTE and verdict filing it
   was `3b5c2fc68cd85e28d9f2913f9c52ddb52432450a`. The cause probe found only this
   node's own init/configuration commit; parent commit
   `8203df6c9e86466c302053be5a1cbbf84ba54166` is the outward merge whose second
   parent is that node commit. There is no other upstream commit on this
   branch, and the original pin remains an ancestor of both branches. Under
   the docket's pre-adjudication term this moved merge-base was recorded and
   proceeded through.
3. The pinned object resolved as type `commit` at both isolation checks.
4. All listed artifacts came from `git archive` of that pin. The extraction
   manifest recorded 18 paths and their SHA-256 hashes.

The subscription table printed `[]` at first PLAN and again at verdict filing.
The inbox metadata printed `[]` at both checks. No inbox body was opened, so
there are no inbox-arrival UUIDs to list. I did not subscribe, spawn, read a
feed, or consume another node's output.

The dependency check was made at verdict filing from the parent branch's
committed bytes using:

```sh
CURRENT_BRANCH=$(git branch --show-current)
git show "${CURRENT_BRANCH%.*}":math/lemmas.md
```

The relevant live rows were L146 and L147 (`proved`, tier 1, not stale), L260
and L315 (`proved`, tier 2, not stale), L66 (`proved`, tier 0), L333 (`proved`,
tier 1), L416 (`refuted`, tier 0), L526 (`open`), and L565 (`proved`, tier 0).
This merely records ledger standing; it promotes nothing.

Verification ordering within the batch was: 1a, 1b, 1d, and 1e independently;
1c after 1b; 1f last after 1a--1e. For lot 2, 2a, 2b, and 2d were checked
independently and 2c was checked after 2a. There is no citation cycle.

## Lot 1 claim 1a — (a)–(e)

**(a) Restatement.** For an affine germ on an action edge \(n\to m\), translate
the source to \(0\), apply only its rational slope, and translate \(0\) to the
target. These endpoint translations telescope along a path. Modulo such vertex
gauges, only multiplicative loop data remain; on a cyclic functional
component their generator is \(3^k/2^E\), whose exponents are unique.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — not applicable: the displayed
  affine identity is algebraic for every composable path.
- `induction that presupposes termination` — not applicable: finite path
  composition uses no orbit termination.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — not applicable.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — not applicable: all germs and endpoints are in \(\mathbb Z\) and
  \(\mathbb Q\).
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the proof is symbolic; the bounded harness is only adversarial
  corroboration.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — not applicable: this is a
  cocycle identity, not an axiom-extension classification.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: endpoint telescoping proves the path-uniform statement.
- **Consequence sentences are claim surfaces** — the “nothing more” sentence
  was attacked separately; on a unicyclic functional component the
  gauge-invariant multiplier representation is generated by its loop
  holonomy.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  inventory is every finite composable path; no unbounded-limit inference
  occurs.
- **Reproducibility notes are claims** — **finding**: the scope note promises an
  exact executable check and names author scratch homes, but
  `git ls-tree -r --name-only <pin>` over the authoring cell's `tmp` home
  printed no files. The promised check is absent from the frozen bytes.

- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — the frozen promised
  leg cannot be inspected because it is absent. The independent replacement
  rejects the endpoint mutation \(n_r\mapsto n_r+1\), but cannot repair the
  frozen note retroactively.

Under the neighboring disciplines, no orbit statistic is used, so
dedupe-before-testing is not applicable. Evidence-tests-its-own-clauses fails
on the frozen claim surface because its asserted executable leg is absent.

**(c) Weakest steps re-derived.**

1. If an edge germ is \(g(x)=qx+b\), \(g(n)=m\), and
   \(t_z(x)=x+z\), then
   \[
   g=t_m\circ \mu_q\circ t_n^{-1},\qquad
   \mu_q(x)=qx,
   \]
   because \(b=m-qn\).
2. Hence for a path \(n_0\to\cdots\to n_r\),
   all intermediate translations cancel:
   \(g_r\cdots g_1=t_{n_r}\mu_{q_r\cdots q_1}t_{n_0}^{-1}\).
3. Vertex-gauge changes kill tree-edge multipliers. The remaining loop
   multiplier is a product of powers of \(2\) and \(3\). Equality
   \(3^k2^{-E}=3^{k'}2^{-E'}\) gives
   \(3^{k-k'}=2^{E-E'}\), hence \(k=k'\), \(E=E'\).

**(d) Strongest attack.** I searched exact action paths for an endpoint
translation that failed to telescope and for two unequal exponent pairs with
the same multiplier. Neither exists. The independent `Fraction` computation
checked 2,000 paths of length 100 and rejected a planted wrong endpoint. The
mathematics survived; the frozen reproducibility assertion did not.

**(e) Dependency check.** No ledger theorem is consumed: the action germs and
the term “component” are definitional context, and the calculation above is
self-contained. L66 and L333 occur in surrounding motivation only. There is
therefore no external tier dependency to cure or cause the reproducibility
failure.

**Claim verdict: refutation-failed.** The pinned statement survived every
attack. Filed finding: the claim surface's promised exact executable evidence
is absent from the pinned committed bytes and cannot be rerun, so it carries
zero evidentiary weight — a promotion-blocking defect for the commissioning
chain to cure, not a falsification of the statement.

## Lot 1 claim 1b — (a)–(e)

**(a) Restatement.** A shortcut word with \(E\) steps and \(k\) odd letters
acts as
\[
T_c^E(n)=\frac{3^k n+c\rho_w}{2^E}.
\]
The word-defined integer \(\rho_w\) is positive exactly when an odd letter
occurs. Thus a nontrivial cyclic realizer satisfies
\((2^E-3^k)n=c\rho_w\), giving the claimed sign; an all-even periodic point is
only \(0\).

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: the recurrence covers every
  finite parity word.
- `induction that presupposes termination` — no: induction is on the fixed
  word length, not on eventual orbit behavior.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — not applicable:
  existence of a nontrivial cycle is never assumed or denied.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — no: the result is conditional on an integral cycle and is proved in
  integers.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  enumeration is corroboration, not proof.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: the recurrence is symbolic and uniform in \(w\).
- **Consequence sentences are claim surfaces** — the zero-cycle and sign
  consequences were separately checked and follow after excluding \(k=0\).
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  finite word length \(E\) is explicit.
- **Reproducibility notes are claims** — **finding**: the common scope note
  promises a frozen executable check, but its named scratch tree has no
  committed file at the pin.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — the frozen promised
  leg is absent; the independent orbit leg has assertion-sensitive cycle and
  sign inventories.

The neighboring dedupe rule is not used for a statistical claim: repeated
basins are memoized only to make exhaustive enumeration efficient.
Evidence-tests-its-own-clauses fails for the false frozen reproducibility note.

**(c) Weakest steps re-derived.**

1. Starting with \(\rho=0\), an even step leaves \(\rho\) fixed and an odd
   step at position \(j\) sends \(\rho\mapsto3\rho+2^j\). Every summand is
   positive, so \(\rho_w>0\) iff \(k\ge1\).
2. Closing the affine iterate gives
   \((2^E-3^k)n=c\rho_w\). Multiplicative independence excludes a zero
   denominator.
3. If \(k=0\), \(T_c^E(n)=n/2^E=n\), so \(n=0\). If \(k\ge1\), taking signs
   in the preceding equation yields
   \(\operatorname{sgn}n=\operatorname{sgn}c\,
   \operatorname{sgn}(2^E-3^k)\).

**(d) Strongest attack.** I tested negative bases, both signs of \(c\), the
all-even boundary, all cycles reached by every seed in
\([-10^6,10^6]\), and all rotations. No sign or zero exception appeared.
The symbolic equation also closes the cases beyond the search. Only the
frozen evidence promise failed.

**(e) Dependency check.** The derivation is self-contained. If L146/L147 are
instead treated as consumed because the artifact names the existing
additive-sign law, both live rows are `proved`, tier 1, and not stale; under
the no-consumption reading they are corroboration only. Thus both readings
pass (e).

**Claim verdict: refutation-failed.** The pinned statement survived every
attack. Filed finding: the frozen reproducibility assertion attached to this
leg cannot be rerun from the pinned bytes — promotion-blocking, not a
falsification of the statement.

## Lot 1 claim 1c — (a)–(e)

**(a) Restatement.** Once \(c\) and a cyclic parity word are fixed, the affine
cycle equation has at most one starting value. A realized primitive word
therefore identifies one numerical cycle and its whole preimage basin.
Rotating the word changes the starting phase, not the cycle; taking a word
power traverses that same cycle repeatedly.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: uniqueness is conditional on
  realization for every word.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — no: the proof neither
  asserts nor uses the absence of unknown cycles.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — no: a rational candidate is required to be an actual integral realizer.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the primitive-word proof is algebraic.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: uniqueness is from the exact denominator for arbitrary \(w\).
- **Consequence sentences are claim surfaces** — the formerly false
  unqualified bijection was corrected to primitive words in the frozen prose;
  the qualified statement was attacked and survives.
- **Sequence quantifiers carry inventory bounds in the claim text** — word
  length and the primitive restriction are explicit.
- **Reproducibility notes are claims** — **finding**: the scope note's named
  `lemma3_injectivity.py` and the containing author scratch homes are absent
  from the pinned tree.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — the promised author
  leg is unavailable; the independent leg checks shorter-period rejection and
  exact candidate recovery from every found rotation.

The neighboring statistical dedupe discipline is not implicated.
Evidence-tests-its-own-clauses fails because the specific claimed primitive
filter cannot be rerun from committed bytes.

**(c) Weakest steps re-derived.**

1. Claim 1b gives the sole candidate
   \(n=c\rho_w/(2^E-3^k)\); parity consistency and integrality are additional
   realization conditions, not silently inferred.
2. If \(w=v^m\) and an actual point \(x\) realizes it, the \(v\)-block affine
   map \(A(x)=ax+b\), \(a>0\), obeys \(A^m(x)=x\). If \(a\ne1\), its unique
   fixed point is also the unique fixed point of \(A^m\), so \(A(x)=x\). If
   \(a=1\), then \(A^m(x)=x\) forces \(b=0\); a block containing an odd step
   has nonzero signed displacement, so only the all-even zero case remains.
   Thus a proper word power means a shorter numerical period.
3. In a functional graph, every vertex in a component containing a cycle
   eventually enters that unique cycle. Hence the component is precisely the
   union of all iterated preimages of that cycle.

**(d) Strongest attack.** The frozen artifact itself records the natural
counterexample to the old wording: the \(-1\) loop realizes every power
\((1)^m\). That defeats an unqualified word/component bijection but not the
frozen primitive version. Integer-side enumeration recovered every power on
the same cycle and found no collision of primitive rotation classes. The
remaining failure is reproducibility, not this corrected theorem.

**(e) Dependency check.** Batch dependency 1b was verified first and its
mathematical content passed. No external theorem is needed. The live open row
L526 is only the surrounding target and is not consumed.

**Claim verdict: refutation-failed.** The corrected primitive theorem — the
pinned statement — survived every attack. Filed finding: the named exact check
(`lemma3_injectivity.py`) is absent from the pinned committed bytes and cannot
be rerun — promotion-blocking, not a falsification of the statement.

## Lot 1 claim 1d — (a)–(e)

**(a) Restatement.** The transported \(b\)- and \(c\)-edges are undirected
versions of actual shortcut-map arrows: \(2p\mapsto p\), and, on the proper
residue class, \(p\mapsto(3p+1)/2\). They never connect two functional
components. Restricted to components containing cycles, the whole transported
graph is therefore a disjoint union of word-determined components, so a
name-blind global invariant can only combine their component types.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: the residue restrictions of
  both class transpositions were checked explicitly.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — no: divergent
  components are expressly outside the cyclic scope.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — not applicable: these are integer residue-class identities.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the class formulas prove the universal identities.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: the calculations are by complete residue classes.
- **Consequence sentences are claim surfaces** — the global disjoint-union
  consequence was checked separately; it is valid only under the claim's
  explicit cyclic-component scope and with “transported edge” excluding the
  untransported \(a\)-generator.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  inventory is all transported edges and all cycle-bearing components; the
  divergent closure exclusion is explicit.
- **Reproducibility notes are claims** — **finding**: the scope note promises
  an exact check for this factorization, but no named author scratch script is
  committed at the pin.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — the frozen leg is
  absent. The independent generator leg fails if either residue formula is
  changed.

The dedupe-before-testing discipline is not applicable. The
evidence-tests-its-own-clauses discipline fails on the absent promised leg.

**(c) Weakest steps re-derived.**

1. For \(p\) odd, the class-transposition \(b=\tau_{1(2),2(4)}\) pairs
   \(p\) with \(2p\), and \(T_c(2p)=p\).
2. For \(p\equiv1\pmod4\),
   \(c_+(p)=2+6(p-1)/4=(3p+1)/2=T_+(p)\); the inverse side is the same
   undirected edge. The twin computation is identical after negation.
3. A functional-graph edge lies inside one connected component. Removing the
   untransported \(a\)-edges therefore leaves a coproduct of those components.
   Claims 1b--1c then identify each cyclic summand by its primitive rotation
   class.

**(d) Strongest attack.** I tested whether a class-transposition edge merely
looked like a shortcut edge after forgetting a residue restriction. Direct
symbolic substitution on both sides of each support class shows it is exactly
the same unordered pair. I also searched the independently enumerated
components for a transported edge crossing basin labels and found none, as
the functional-graph proof requires. The only failed surface is the promised
frozen executable check.

**(e) Dependency check.** The edge formulas are definitional. The
word/component conclusion uses batch claim 1c, checked earlier; its
mathematical core passed. No external ledger claim is consumed.

**Claim verdict: refutation-failed.** The factorization — the pinned
statement — survived every attack. Filed finding: its frozen reproducibility
assertion cannot be rerun from the pinned bytes — promotion-blocking, not a
falsification of the statement.

## Lot 1 claim 1e — (a)–(e)

**(a) Restatement.** Conjugation by \(N(n)=-n\) swaps \(T_+\) with \(T_-\).
It fixes the halving class-transposition, turns the \(+1\) mixed-modulus
transposition into the stated \(-1\) one, and leaves slopes unchanged. It
does not fix the fiber/order transposition \(a\), instead pairing even
integers with the preceding rather than following odd integer. The recorded
D1-to-D3 translation lists the partition, positive-end marking, and range
shift, not this \(a\)-edge.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: all conjugacies are complete
  residue-class identities.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — not applicable.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — no: \(N\) is an explicit bijection of \(\mathbb Z\).
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  residue algebra, rather than a finite sweep, proves the identities.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — not applicable under the
  literal, inventory-level meaning of “supplies.” A stronger claim that the
  three recorded objects cannot *define* \(a\) would require an entailment
  argument and is not established by negation alone.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: the conjugacy is uniform by congruence class.
- **Consequence sentences are claim surfaces** — the phrase “none supplies
  it” was attacked separately. It survives only as the literal statement of
  what the recorded translation transports; it must not be strengthened into
  a nondefinability theorem.
- **Sequence quantifiers carry inventory bounds in the claim text** — no
  sequence quantifier occurs.
- **Reproducibility notes are claims** — **finding**: the scope note asserts an
  exact executable check for this status, yet the named scratch code tree is
  absent at the pin.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — the promised frozen
  leg is missing. The independent leg rejects the false assertion
  \(NaN=a\), already at the pair \(\{0,1\}\).

The neighboring dedupe rule is not applicable.
Evidence-tests-its-own-clauses fails on the absent promised leg.

**(c) Weakest steps re-derived.**

1. Directly,
   \(N T_c N(n)=n/2\) for even \(n\), while for odd \(n\) it is
   \((3n-c)/2=T_{-c}(n)\).
2. Negating the supports gives
   \(NbN=b\) and
   \(N\tau_{1(4),2(6)}N=\tau_{3(4),4(6)}\); conjugating affine germs by two
   maps of slope \(-1\) preserves their positive rational multiplier.
3. The \(a\)-pair \(\{2j,2j+1\}\) becomes
   \(\{-2j,-2j-1\}=\{2q,2q-1\}\), so
   \(NaN=\tau_{0(2),-1(2)}\ne a\).

**(d) Strongest attack.** Negation does **not** preserve the positive-end
marker: \(1\mapsto-1\). Therefore it is not an automorphism of the full marked
interface and cannot, by itself, prove that \(a\) is undefinable from that
interface. The frozen prose carefully calls it an isomorphism only after
unmarking and the exact docket can be read merely as an inventory statement,
so this attack does not falsify the mathematical identities in 1e. It does
show why no stronger “nondefinability” consequence may be silently imported.
The reproducibility-note attack does succeed.

**(e) Dependency check.** No ledger claim is consumed. L333 is mentioned in
the door's larger sign-site vetting program but not in these conjugacy
calculations. Its live tier-1 standing would pass in any event.

**Claim verdict: refutation-failed.** Every stated conjugacy and the literal
transport inventory — the pinned statement — survived every attack. Filed
finding: the artifact's associated exact-executable assertion is not
reproducible from its frozen bytes — promotion-blocking, not a falsification
of the statement. The stronger nondefinability reading is fenced in (b) and
(d) and must not be imported at grade time.

## Lot 1 claim 1f — (a)–(e)

**(a) Restatement.** The assembly says that, after forgetting integer names,
the cyclic recorded interface consists only of the realized cyclic-word
inventory and one bit distinguishing \(c=+1\) from \(c=-1\). It then concludes
that every invariant through this interface is determined by the component
partition.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no density quantifier occurs.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — no direct circularity
  was found; the statement is scoped to components already carrying a cycle.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — not applicable.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the claimed assembly is structural.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — **finding**: an
  isomorphism of the *unmarked* twin structures does not entail that every
  invariant of the marked recorded interface factors through the component
  partition.
- **Uniformity over an infinite family asserted from finitely many instances**
  — not applicable to the counterexample below.
- **Consequence sentences are claim surfaces** — **finding**: the word
  “consequently” is false under the door's own distinction between the
  component partition and the sign-site. The admitted global bit itself is a
  counterexample.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  cyclic-component scope is explicit; divergent closures are not silently
  included.
- **Reproducibility notes are claims** — the scope note does not exhibit a
  committed assembly check; more importantly, the assembly fails by an exact
  two-structure counterexample and needs no numeric reproduction.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — no frozen
  assembly-specific failing input is present. The independent twin comparison
  supplies one: swap \(c\) while retaining the same unmarked word components.

No ensemble statistic is used, so dedupe-before-testing is not applicable.
Evidence-tests-its-own-clauses fails: there is no leg that rejects the invalid
“consequently,” while the independent sign-bit mutation does.

**(c) Weakest steps re-derived.**

1. Negation bijects \(T_+\)-cycles with \(T_-\)-cycles without changing parity
   words. Hence the two twins have the same realized rotation classes and
   isomorphic unmarked component partitions.
2. By claim 1b, the positive-end mark on a cyclic component is determined by
   its word and \(c\). Thus the marked cyclic interface may indeed be encoded
   as “unmarked word components plus the bit \(c\).”
3. This encoding does **not** imply deletion of the bit. The projection
   \[
   I(\text{recorded interface})=\operatorname{sgn}(c)
   \]
   is an invariant factoring through exactly that encoding.

**(d) Strongest attack and counterexample.** Compare the \(c=+1\) and \(c=-1\)
integer systems under negation. Their realized cyclic-word sets and unmarked
component partitions agree exactly, as the artifact asserts. Yet the
interface invariant \(I=\operatorname{sgn}(c)\) takes \(+1\) and \(-1\).
Therefore \(I\) is not determined by the common component-word multiset.
Calling it “component-partition-determined” would be possible only by
redefining “component partition” to include the extra sign bit, contrary to
the D3 exclusion and to the preceding sentence that lists the bit separately.
The direct implication in 1f is false as written.

**(e) Dependency check.** The assembly depends internally on 1a--1e, all
verified first in this report and all passing (refutation-failed), so the
batch-internal citation rule is satisfied. The refutation of 1f rests entirely
on the explicit sign-bit counterexample in (d). L526 is only the target and is
not consumed; L315 is only program context.

**Claim verdict: refuted-as-stated.**

## Lot 1 — disjoint reproduction leg

The preserved leg is adopted at
`math/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/lot1_integer_orbits.py`.
Its bounded standalone rerun is:

```sh
python3 math/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/lot1_integer_orbits.py \
  --bound 1000000 --max-steps 20000 --germ-samples 2000 --path-length 100
```

The artifact's described route begins with parity words, evaluates
\(\rho_w\), solves a rational candidate base, and filters realizers. My route
begins with each integer seed in \([-10^6,10^6]\), follows \(T_c\) forward by
integer arithmetic, detects repeated states, and reads a word only after a
cycle is found. Candidate-word generation and integer-orbit discovery cannot
share an enumeration-direction bug. Germs are separately composed with
`Fraction`.

The printed run classified all 2,000,001 seeds for each sign, found five
cycles for each, and had maximum new-trail lengths 197 and 236. Every candidate
formula, sign, primitivity, power, negation, generator, and germ assertion
passed. An endpoint-\(+1\) mutation failed. These bounded data are not used as
proof of universal statements; the symbolic derivations above are.

The frozen author route cannot itself be rerun: the four named `tmp/` homes in
`obstruction_draft.md` contain zero committed paths at the pin. This is the
structural reason the independent leg does not count as a mere rerun.

## Lot 1 — verdicts

| Claim | Candidate verdict | Mathematical/evidentiary reason |
|---|---|---|
| 1a | **refutation-failed** | Algebra survives; filed finding: frozen exact-check assertion unreproducible from the pin (promotion-blocking). |
| 1b | **refutation-failed** | Sign law survives; filed finding: frozen exact-check assertion unreproducible from the pin (promotion-blocking). |
| 1c | **refutation-failed** | Primitive bijection survives; filed finding: its named exact check absent from the pin (promotion-blocking). |
| 1d | **refutation-failed** | Factorization survives; filed finding: frozen exact-check assertion unreproducible from the pin (promotion-blocking). |
| 1e | **refutation-failed** | Conjugacies survive on the literal reading; filed finding: frozen exact-check assertion unreproducible from the pin (promotion-blocking). |
| 1f | **refuted-as-stated** | The admitted global sign bit is a factoring invariant not determined by the common component partition. |

## Lot 2 claim 2a — (a)–(e)

**(a) Restatement.** A summable positive weight of regular-variation index
\(-\rho\) cannot have a fixed deficit below duplication. If \(\rho<1\),
Potter's lower bound already makes its series divergent. If \(\rho\ge1\),
slow variation at the two fixed scale ratios makes the branch ratio converge
to
\[
F(\rho)=2^{-\rho}+(3/2)^\rho,
\]
which equals \(2\) at \(\rho=1\) and exceeds \(2\) for \(\rho>1\).

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: “eventually” is retained
  throughout, and the gated subsequence is the exact quantified inventory.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — not applicable: this
  is a deterministic weight theorem independent of orbit termination.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — no: the integer gate \(x\equiv2\pmod3\) is retained.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the parent page fences finite samples and proves the theorem analytically.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — no: convergence is of the exact two-branch point ratio, and the
  conclusion is only about that ratio.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: BGT's uniform convergence theorem supplies the required compact-ratio
  uniformity.
- **Consequence sentences are claim surfaces** — the nonsummability, sign of
  \(F-2\), and boundary no-deficit conclusions were attacked separately and
  follow.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  inventory is all sufficiently large gated integers; no finite sample is
  substituted.
- **Reproducibility notes are claims** — the frozen evidence driver was rerun
  from committed bytes and printed all advertised RV-suite sentinels. Its
  finite samples are described as samples, not as the universal proof.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — the author's exact logarithm
  enclosures assert their tail bounds; no cap-return path was found. My proof
  does not depend on them.
- **A harness leg with no failing input is decoration** — the RV evidence has
  both \(R<2\) and \(R>2\) test families; the independent leg also checks a
  false convexity/sign mutation by exact comparisons.

No statistical orbit ensemble is used, so dedupe-before-testing is not
applicable. The evidence clauses are correctly fenced from the analytic
universal proof and have inputs that turn red.

**(c) Weakest steps re-derived.**

1. If \(\rho<1\), choose \(\eta>0\) with \(\rho+\eta<1\). Potter's theorem
   for the slowly varying \(L\), used in its lower direction, gives
   \(L(x)\ge Cx^{-\eta}\) eventually. After slightly increasing \(\eta\) or
   retaining \(C>0\),
   \(w(x)\ge Cx^{-(\rho+\eta)}\), so \(\sum_xw(x)=\infty\).
2. On gated \(x\), \(y_x/x=2/3-1/(3x)\to2/3\). The uniform convergence
   theorem for \(L\) on a compact neighborhood of \(2\) and \(2/3\) gives
   \(L(2x)/L(x)\to1\) and \(L(y_x)/L(x)\to1\). Hence
   \(R_w(x)\to2^{-\rho}+(3/2)^\rho\).
3. \(F''(\rho)=(\log2)^2 2^{-\rho}
   +(\log(3/2))^2(3/2)^\rho>0\).
   With \(F(0)=F(1)=2\) and
   \(F'(1)=\tfrac12\log(27/16)>0\), strict convexity gives
   \(F<2\) exactly for \(0<\rho<1\) and \(F>2\) for \(\rho>1\).
   Thus no \(\rho\ge1\) permits \(R_w\le2-\varepsilon\) eventually.

**(d) Strongest attack.** I checked whether Potter had been used in the wrong
direction, whether the varying scale \(y_x/x\) escaped the UCT compact set,
and whether strict convexity alone was insufficient to locate the second
crossing. The lower Potter estimate, compact containment, and positive
\(F'(1)\) close those three risks. Exact checks gave \(F(1)=2\),
\(F(2)=5/2\), and positive \(F''\); no counterexample survived.

**(e) Dependency check.** The only imported results are BGT Theorems 1.2.1
and 1.5.6(i), not corpus claims. I checked their statements in the publisher
preview of Bingham--Goldie--Teugels, *Regular Variation*, and the pinned DOI
resolves to the Cambridge book record. Both the measurable/Baire hypothesis
and the positive slow-variation setting used here fit the cited theorems.
No tier-0 ledger claim is consumed. L260 identifies tube words elsewhere but
is unnecessary for 2a.

**Claim verdict: refutation-failed.**

## Lot 2 claim 2b — (a)–(e)

**(a) Restatement.** At index one, a positive, slowly changing logarithmic
derivative \(\delta=-xL'/L\) makes the exact gated ratio eventually exceed
\(2\), with first-order coefficient
\[
K=\frac32\log\frac32-\frac12\log2>0.
\]
The local ratio regularity of \(\delta\) is essential: a smooth normalized
slowly varying \(L\) with an oscillatory \(\delta\) can instead make the gated
ratio cross \(2\) infinitely often in both directions.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: eventual strictness and
  infinite subsequences are separately and explicitly quantified.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — not applicable.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — no: real asymptotics are specialized back to gated integers, and nearest
  gated integers preserve the phase limits.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the six high-precision signs are a reproduction leg, while the subsequence
  assertion follows from a periodic coefficient.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — no: the exact inequality using \(y_x<2x/3\) transfers the proxy
  sign to the actual gated ratio.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: the local-ratio hypothesis is uniform on \(c\in[2/3,2]\), and the
  oscillatory conclusion uses analytic phase recurrence, not six samples.
- **Consequence sentences are claim surfaces** — the exact strictness,
  logarithmic example, failure under normalized variation alone, and
  infinite crossing consequences were each attacked.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  scale interval and the gated-integer inventory are explicit.
- **Reproducibility notes are claims** — the frozen coefficient certificate
  reran successfully; its evidence page correctly distinguishes exact
  coefficient certification from the analytic prose proof.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — the frozen trigonometric
  coefficient routine uses asserted rational remainder bounds. The independent
  special-function leg uses 100 decimal digits and asserts margins far larger
  than its error scale rather than presenting an iteration cap as a bracket.
- **A harness leg with no failing input is decoration** — the independent
  routine requires three signs on each side of \(2\); swapping either expected
  side fails.

No orbit statistics occur. Evidence-tests-its-own-clauses passes for the
finite coefficient claim; the universal asymptotic claim is supplied by the
explicit derivation below.

**(c) Weakest steps re-derived.**

1. Local ratio regularity gives, uniformly for fixed
   \(c\in[2/3,2]\),
   \[
   \log\frac{L(cx)}{L(x)}
      =-\int_1^c\frac{\delta(tx)}t\,dt
      =-\delta(x)\log c+o(\delta(x)).
   \]
   Consequently the proxy using \(2x\) and \(2x/3\) equals
   \(2+K\delta(x)+o(\delta(x))\).
2. Since \(\delta>0\), \(L\) is strictly decreasing. Since
   \(y_x=(2x-1)/3<2x/3\),
   \[
   \frac12\frac{L(2x)}{L(x)}
   +\frac{x}{y_x}\frac{L(y_x)}{L(x)}
   >
   \frac12\frac{L(2x)}{L(x)}
   +\frac32\frac{L(2x/3)}{L(x)}.
   \]
   The proxy is \(>2\) eventually because \(K>0\). This proves exact
   strictness without needing \(\delta(x)\gg1/x\).
3. For
   \(\delta(x)=\frac a{\log x}(1+\frac12\cos(4\log x+\phi))\),
   integration gives
   \(L(x)\sim C(\log x)^{-a}\); hence \(x^{-1}L(x)\) is summable for
   \(a>1\). Its first-order coefficient is a nonconstant continuous
   \(2\pi\)-periodic phase function. The exact coefficient inequality in the
   frozen suite puts its amplitude above its mean, so it assumes both signs.
   Choosing real phase points tending to infinity and then the nearest
   integers \(2\bmod3\) changes \(\log x\) by \(o(1)\), producing both
   infinite gated subsequences.

**(d) Strongest attack.** The displayed expansion contains an unsigned
\(O(1/x)\), and the hypotheses do not state \(\delta\gg1/x\). Comparing those
two errors would be invalid. The artifact avoids exactly this trap: monotonicity
puts the *actual* odd term strictly above the fixed-\(2/3\) proxy, whose
positive \(\delta K+o(\delta)\) sign is decisive. I also evaluated the
oscillatory \(L\) from its `Ci`/`Si` primitive at 100 digits on three phase
subsequences per side; the smallest absolute margin was above
\(7.4\times10^{-4}\). No attack survived.

**(e) Dependency check.** Claim 2a supplies only the regular-variation
setting and was verified first; the second-order derivation itself is direct.
No outside corpus claim is consumed.

**Claim verdict: refutation-failed.**

## Lot 2 claim 2c — (a)–(e)

**(a) Restatement.** For the mass-pushforward \(P\) of the shortcut map and
any positive summable seed \(\mu\), the Neumann-type series
\[
w=\sum_{k\ge0}\lambda^{-k}P^k\mu,\qquad 1<\lambda<2,
\]
has finite total mass, obeys \(Pw=\lambda(w-\mu)\le\lambda w\), and therefore
gives a strict two-preimage bound. Claim 2a then excludes regular variation
for every such weight.

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: positivity, summability, and
  the pointwise inequality are quantified for every \(\mu\) and
  \(1<\lambda<2\) and follow from exact identities.
- `induction that presupposes termination` — not applicable.
- `probabilistic or averaging heuristics presented as proofs` — no:
  pushforward mass conservation is exact, not heuristic.
- `circular use of a statement equivalent to Collatz` — no: a deterministic
  map preserves total pushforward mass regardless of its orbit behavior.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — not applicable.
- `finite verification (~2^71) cited as more than base-case coverage` — the
  prose proof is symbolic; the finite truncation in my harness is only a
  mutation-sensitive reproduction.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — no: convergence is in \(\ell^1\) for the exact pushforward, and the
  pointwise conclusion follows by a legal bounded positive-operator
  interchange.
- **Model-class transport instead of entailment** — not applicable.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: the norm series is bounded geometrically for arbitrary \(\mu\).
- **Consequence sentences are claim surfaces** — the exact norm, pointwise
  resolvent identity, strict deficit, and non-RV consequence were attacked
  separately and are mathematically correct.
- **Sequence quantifiers carry inventory bounds in the claim text** — the
  infinite sum carries the explicit range \(k\ge0\) and the convergence
  hypothesis \(\lambda>1\).
- **Reproducibility notes are claims** — **finding**: the evidence home runs
  `sharpness_check.py`, whose N9 output prints the resolvent norm and
  pointwise equations, yet no assertion checks either formula.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable.
- **A harness leg with no failing input is decoration** — **finding**: after
  changing the printed norm from the true
  \(\lambda/(\lambda-1)\) to the false \(\lambda/(\lambda+1)\), the frozen
  script still printed `ALL EXACT ASSERTIONS PASSED`. Thus its N9 resolvent
  paragraph is decoration, not an evidence leg.

The neighboring dedupe discipline is not applicable. Under
evidence-tests-its-own-clauses, this claim fails: the frozen code has no leg
that goes red when its displayed norm identity is false. The independent
harness adds such a leg but does not retroactively repair the pinned package.

**(c) Weakest steps re-derived.**

1. Every positive integer has one shortcut image, so Tonelli's theorem gives
   \(\lVert P\nu\rVert_1=\lVert\nu\rVert_1\) for every nonnegative
   \(\nu\in\ell^1\). Therefore
   \[
   \lVert w\rVert_1
   =\lVert\mu\rVert_1\sum_{k\ge0}\lambda^{-k}
   =\lVert\mu\rVert_1\frac{\lambda}{\lambda-1}.
   \]
2. Positivity permits termwise pushforward in \(\ell^1\):
   \[
   Pw=\sum_{k\ge0}\lambda^{-k}P^{k+1}\mu
      =\lambda\sum_{j\ge1}\lambda^{-j}P^j\mu
      =\lambda(w-\mu)\le\lambda w.
   \]
3. At a gated \(x\), \((Pw)(x)=w(2x)+w((2x-1)/3)\), so
   \(R_w(x)\le\lambda=2-(2-\lambda)\). Claim 2a, verified first, says a
   positive summable regularly varying weight cannot have this fixed deficit.

**(d) Strongest attack.** I looked for mass lost at the inverse-branch gate,
an illegal exchange of \(P\) with the series, or a wrong geometric factor.
The pushforward counts each domain point once, positivity justifies Tonelli,
and the factor is exactly \(\lambda/(\lambda-1)\). A 41-term
exact-`Fraction` truncation checked the finite-tail identity and rejected a
duplicated-image mutation. The theorem survived. The evidence mutation above,
preserved in the steward's harness leg `frozen_surface_audit.py`, proves
that the frozen harness does not watch this theorem.

**(e) Dependency check.** Batch claim 2a was verified first and passed.
No corpus ledger claim is otherwise consumed. The surrounding L416 row is
live `refuted`, tier 0, but it is a parent route label rather than a premise;
L565 is likewise not used. Treating either as load-bearing would fail (e), so
the proof above deliberately and validly does not consume them.

**Claim verdict: refutation-failed.** The mathematical corollary — the pinned
statement — is correct and survived every attack. Filed finding: the frozen
evidence package violates the evidence-tests-its-own-clauses and no-decoration
rules (the N9 paragraph is an unasserted print block, mutation-insensitive) —
promotion-blocking until an assertion leg exists, not a falsification of the
statement.

## Lot 2 claim 2d — (a)–(e)

**(a) Restatement.** Let \(\gamma=2^\theta\). On an ancestor-closed subset
\(\mathcal P\) of a binary rooted tree, a nonnegative node gauge can satisfy
both
\[
\sum_{v\in\operatorname{Ch}(u)}c(v)\le\lambda c(u)
\quad\text{and}\quad
c(u)\ge c(r)(\lambda/\gamma)^{|u|}
\ \ (u\in\mathcal P)
\]
for one, hence every, \(\lambda>0\) exactly when every finite antichain
\(A\subseteq\mathcal P\) has
\(\sum_{u\in A}\gamma^{-|u|}\le1\).

**(b) Checklist verdicts.**

- `"almost all" quietly upgraded to "all"` — no: the criterion quantifies
  explicitly over every finite antichain, and the constructed gauge covers
  every node.
- `induction that presupposes termination` — no: necessity uses finite
  antichain pushing; sufficiency uses a supremum over finite antichains, not
  termination of an infinite descent.
- `probabilistic or averaging heuristics presented as proofs` — not
  applicable.
- `circular use of a statement equivalent to Collatz` — no: the theorem is an
  abstract tree duality and does not assume the target tube count.
- `exceptional sets dropped from density arguments` — not applicable.
- `2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers`
  — not applicable to the abstract theorem; the tube-tree application retains
  its stated binary inventory.
- `finite verification (~2^71) cited as more than base-case coverage` — no:
  the finite examples witness strictness only; the equivalence has a symbolic
  proof.
- `convergence of a relaxed or averaged system standing in for the actual
  orbit` — not applicable.
- **Model-class transport instead of entailment** — no: necessity and
  sufficiency classify existence by an explicit equivalent inequality, with
  both entailments proved.
- **Uniformity over an infinite family asserted from finitely many instances**
  — no: \(\lambda\) cancels algebraically, and the antichain supremum constructs
  a gauge for arbitrary \(\lambda>0\).
- **Consequence sentences are claim surfaces** — conservation of difficulty,
  both strictness witnesses, and caterpillar separation were individually
  recomputed.
- **Sequence quantifiers carry inventory bounds in the claim text** — yes:
  “finite antichain” is explicit; the supremum is over that inventory.
- **Reproducibility notes are claims** — the frozen driver reran and reproduced
  all stated rational masses, node counts, and three-\(\lambda\) construction
  sentinels.
- **Verdict words spelled in full** — satisfied below.
- **Certified-bracket functions fail loudly** — not applicable to the exact
  rational DP. In the independent SMT leg every call has a 30-second limit and
  `unknown`, including timeout, raises rather than becoming a certificate.
- **A harness leg with no failing input is decoration** — the frozen suite has
  feasible and infeasible families. The independent leg additionally rejects
  a root inserted into a nontrivial antichain and obtains both `sat` and
  `unsat` outcomes.

No statistical significance claim is made, so dedupe-before-testing is not
applicable. The finite consequence clauses each have mutation-sensitive
evidence; the universal theorem is proved below.

**(c) Weakest steps re-derived.**

1. Normalize
   \(g(u)=c(u)/(c(r)(\lambda/\gamma)^{|u|})\). The floor says
   \(g\ge1\) on \(\mathcal P\), while sub-duplication becomes
   \(\sum_{\operatorname{Ch}(u)}g(v)\le\gamma g(u)\).
   Thus \(m(u)=\gamma^{-|u|}g(u)\) is a tree supermeasure. Pushing any
   finite antichain upward gives
   \(\sum_{u\in A}\gamma^{-|u|}\le m(r)=1\). Ancestor-closure is not used.
2. Conversely define
   \[
   S(u)=\sup_A\sum_{v\in A}\gamma^{-(|v|-|u|)},
   \]
   over finite antichains of \(\mathcal P\) below \(u\). Ancestor-closure
   makes every such antichain either \(\{u\}\) or a union of child-subtree
   antichains, hence
   \[
   S(u)=\max\!\left(1,\gamma^{-1}
          \sum_{v\in\operatorname{Ch}(u)}S(v)\right).
   \]
   The global packing hypothesis gives \(S(r)=1\) and finiteness below.
3. For any \(\lambda>0\), set
   \(c_\lambda(u)=(\lambda/\gamma)^{|u|}S(u)\) on \(\mathcal P\), with
   zero on branches outside it. Since \(S\ge1\), the floor holds; the
   recursion gives the child-sum inequality. This proves both sufficiency
   and \(\lambda\)-independence.

**(d) Strongest attack.** I attacked the exchange of supremum with the sum
over children, possible infinite antichains, omitted non-property descendants,
and hidden dependence on \(\lambda\). Binary branching is finite, the
definition takes only finite antichains, ancestor-closure removes descendants
below a missing property node, and normalization cancels \(\lambda\) exactly.
A route sharing no DP recurrence with the author used generic Z3 constraints:
it was satisfiable for the caterpillar at
\(\lambda=11/10,3/2,19/10\), and unsatisfiable for the strictness family.
No attack survived.

**(e) Dependency check.** The abstract equivalence is self-contained. Under
the application reading, L260 is used to identify the Collatz word levels as
a binary residue-tube tree; its live row is `proved`, tier 2, and not stale.
Under the abstract-only reading it is definitional context. Both readings pass.
L416/L565 are program context and are not premises. The finite consequences
are proved within this claim and do not cite another claim in the batch.

**Claim verdict: refutation-failed.**

## Lot 2 — disjoint reproduction leg

The preserved leg is adopted at
`math/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/lot2_independent.py`;
dependencies are pinned in the adjacent `assets/requirements.txt`. Its
bounded standalone rerun, with those requirements installed, is:

```sh
python3 math/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/lot2_independent.py \
  --smt-timeout-ms 30000 --dps 100 --resolvent-terms 40
```

The frozen-evidence attacks are separately preserved, bounded, in the
steward's harness leg `frozen_surface_audit.py`, which ran in the verify
node and is not among the adopted per-lot legs. That script itself extracts both source files by `git archive` at the pin,
checks the absent lot-1 tree, performs the lot-2 false-norm mutation in
node-local scratch, and requires the false line and green author sentinel to
appear together.

The frozen author route grows property trees forward, computes the bespoke
bottom-up \(S\)-recurrence, and extracts maximizing antichains; its oscillatory
certificate uses rational Taylor enclosures. My route generates congruence
levels directly from residue formulas, synthesizes the \(1,1,2,3,5,6\)
family rather than importing it, asks a generic SMT solver for exact
antichain/content certificates without implementing \(S\), proves the
caterpillar bound by an infinite geometric sum, evaluates the smooth witness
from a `Ci`/`Si` primitive at 100 digits, and checks a truncated resolvent with
`Fraction`. The enumeration direction, optimization primitive, construction
source, and analytic primitive are all different, so the routes cannot share
the named bug classes.

The run produced:

- exact \(F(1)=2\), \(F(2)=5/2\), and a positive second derivative;
- three oscillatory gated values above and three below \(2\);
- a mutation-sensitive 41-term resolvent identity;
- a newly synthesized seven-node antichain of mass \(316/243\);
- the directly generated 46-node congruence antichain of mass
  \(5344744/4782969\);
- caterpillar indicator failure first at level 11 and a geometric packing
  bound below \(1\); and
- generic content constraints `sat` at three \(\lambda\)'s for the caterpillar
  and `unsat` for the strictness family.

The top-level rerun for both lots was the steward's harness driver
`main.py`, executed in the verify node under `ulimit -t 600`; the two
adopted per-lot legs above rerun individually with the pinned arguments. It
printed `ALL INDEPENDENT LOTS PASSED`. Integer, rational, SMT, and
high-precision disciplines and every failing input are recorded in the
steward's harness `README.md` in its node memory.

## Lot 2 — verdicts

| Claim | Candidate verdict | Mathematical/evidentiary reason |
|---|---|---|
| 2a | **refutation-failed** | Potter, UCT, and the convexity boundary survive. |
| 2b | **refutation-failed** | Exact monotonicity closes the unsigned-error risk; the oscillatory fence survives. |
| 2c | **refutation-failed** | The theorem is correct; filed finding: its frozen N9 evidence is mutation-insensitive decoration (promotion-blocking). |
| 2d | **refutation-failed** | Both directions and all exact consequences survive disjoint reproduction. |

## Attacks that failed

- Reversing the Potter inequality in 2a did not work: the lower-direction
  theorem gives precisely the nonsummability comparison needed.
- Letting \(y_x/x\) vary rather than remain \(2/3\) did not break UCT; the
  ratios stay in a fixed compact neighborhood.
- Trying to let the unsigned \(O(1/x)\) dominate \(\delta(x)\) in 2b exposed a
  real proof hazard but not an error: the strict comparison with the
  \(2x/3\) proxy bypasses that comparison entirely.
- The old, unqualified word/component bijection is false because a primitive
  word's powers are realized on the same cycle. The frozen claim had already
  inserted the primitive qualifier, and the affine-period argument validates
  it.
- Negation does not preserve the marked positive end, so it cannot serve as a
  same-marked-interface automorphism. This blocks any stronger
  nondefinability gloss on 1e but does not falsify its literal transport
  inventory. It *does* help expose the invalid loss of the separately admitted
  global bit in 1f.
- Searching for a \(\lambda\)-dependent obstruction in 2d failed because the
  normalization removes \(\lambda\) algebraically before either implication.
- Mutating the independent harnesses did make them fail: wrong germ endpoint,
  duplicated resolvent image, ancestor-related “antichain,” reversed
  oscillatory sign, and unexpected SMT `unknown` are all rejected. Thus their
  successful outputs are not pass-by-construction.

## Verdict summary

The strongest verified mathematical result is mixed:

1. The exact algebra and analysis behind 1a--1e, 2a, 2b, 2c, and 2d survived
   independent proof; those nine claims are refutation-failed.
2. Filed finding on 1a--1e (promotion-blocking, not statement-falsifying):
   the frozen claim surface's scope note asserts executable evidence that is
   absent from the pinned committed tree and cannot be rerun; the artifact
   itself marks those paths as node scratch, so the staged verification state
   carries zero evidentiary weight at the pin.
3. Claim 1f is mathematically refuted as written: the invariant
   \(I=\operatorname{sgn}(c)\) factors through the recorded global bit while
   the twin component-word partitions agree.
4. Filed finding on 2c (promotion-blocking, not statement-falsifying): the
   frozen evidence's printed N9 formula can be made false without changing
   the success sentinel — no assertion leg watches the displayed identities.

Final per-claim candidate verdicts:

- 1a — **refutation-failed**
- 1b — **refutation-failed**
- 1c — **refutation-failed**
- 1d — **refutation-failed**
- 1e — **refutation-failed**
- 1f — **refuted-as-stated**
- 2a — **refutation-failed**
- 2b — **refutation-failed**
- 2c — **refutation-failed**
- 2d — **refutation-failed**

No claim has been promoted, and no conclusion about the Collatz conjecture is
drawn.
