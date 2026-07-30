---
name: report
desc: |
  Fresh-context adversarial verification of the frozen LOSSLAW, BARRIER,
  and STEPCL packages at d6730a8389c6c5a2ed91630ac87020819b422a71.
tags: []
sources: []
created: 2026-07-30T15:40:00Z
updated: 2026-07-30T14:33:44Z
---

# report

**Outcome label: Partial result.** All three package claims are
**refuted-as-stated**.  Most mathematical subclaims in LOSSLAW and every
mathematical subclaim targeted in STEPCL survived independent derivation; those
packages fall on specific statement/evidence surfaces identified below.
BARRIER has two substantive logical failures.

## Header block

- **Vehicle:** `verify_transport_bundles`, fresh-context verify steward.
- **Frozen branch:** `main.collatz.research`.
- **Frozen commit:** `d6730a8389c6c5a2ed91630ac87020819b422a71`.
- **Lot A claim page:**
  `math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index.md`.
- **Lot A code tree:**
  `math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/`.
- **Lot B claim page:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/_index.md`.
- **Lot B code tree:**
  `math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/`.
- **Lot C claim page:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index.md`.
- **Lot C code tree:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/`.
- **Frozen context pages read:** `math/g2_divergence/L568_coset_minimum_reduction/_index.md`;
  `math/g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break/_index.md`
  (the actual pinned dossier path);
  `math/g0_cycles/L337_necklace_gcd_package/_index.md`;
  `math/g2_divergence/b2/L34_ghost_ray_divergence/_index.md`;
  `math/g2_divergence/c2/L16_negation_transfer_isomorphism/_index.md`;
  and the L29, L261, L315, L328, L337, L419, L568, and L580 rows of
  `math/lemmas.md`.

- **Read method:** a fresh
  `git archive d6730a8389c6c5a2ed91630ac87020819b422a71` extraction, whose
  extracted tree object was
  `d57051970abb6f4f9cc2a1a40661e64996b24c0b`.  No claim artifact was
  read from a working tree.

- **Independent code:**
  `.fractal/main.collatz.research.verify_transport_bundles/memory/harness/`.
  It imports no frozen code and uses only exact integer arithmetic, except that
  Lot A uses exact `Fraction` values for rational equalities.

The literal statement/coverage findings are separately executable:

```sh
NODE=.fractal/main.collatz.research.verify_transport_bundles
PYTHONDONTWRITEBYTECODE=1 timeout 300 "$NODE/tmp/venv/bin/python" \
  "$NODE/memory/harness/frozen_surface_audit.py" \
  --archive-root "$NODE/tmp/pin"
```

Appending `--inject-fault` makes that audit fail on a deliberately nonexistent
eight-of-nine sentence.

## Independence

The four isolation facts were read from command output, not inferred.

1. **Committed-clean/no merge:** at PREPARE, tracked status was clean; the sole
   status entry was this node's pre-existing untracked seed directory,
   `.fractal/main.collatz.research.verify_transport_bundles/`.  There was no
   `MERGE_HEAD`, an exact conflict-marker search found no match, and
   `git log --merges main.collatz.research..HEAD` printed no merge commit.
2. **Merge-base:** the first-iteration baseline and the verdict-time merge-base
   are both
   `d6730a8389c6c5a2ed91630ac87020819b422a71`.  The parent ref moved outward to
   `89da162e0e860cd1f33198fa0d9eb0bb927b322a`, but no parent commit entered this
   worktree and the baseline did not move.
3. **Pin resolution:** `git cat-file -e` resolved
   `d6730a8389c6c5a2ed91630ac87020819b422a71` as a commit.
4. **Archive isolation:** the frozen files were extracted from that commit by
   `git archive`; all target reads and author-code reproductions used the
   extracted bytes.

At first PREPARE the subscription table contained two automatic entries to the
commissioning parent (subscription 164, public; 163, outbox).  Only feed
metadata was listed, with zero bodies consumed; both entries were removed.
The table was then empty, and no subscription was added.  Inbox metadata showed
zero arrivals, so the inbox-arrival UUID list is **empty**; no message body was
opened.  There was no KILL/STOP directive.

The commissioning chain authored all three frozen lots.  This verifier did not
consult it, did not build on the claims, and spawned no agent.  Author scripts
were rerun only as reproduction controls.  Every verdict-bearing computation
uses the separately written harness above.

## Lot A claim LOSSLAW — (a)–(e)

**(a) Restatement.**  Under the displayed conductor and coprimality
hypotheses, a guarded lifted residue at \(D\) has an integral carry which is
the canonical nonzero residue at \(D_p\), obeys the closed transport
congruence and exact drift, and yields the two asymmetric minimum bounds.
The same range/bound argument has the stated conductor-free floor; the
\(\gcd(e',D_p)\) hypothesis is redundant.  The guard reconciles the raw and
reduced carries, blocks an index-preserving second transport at natural
windows, and leaves the two stated permanent obstructions.

**Per-part findings.**

- **Clause 1:** survived.  Clearing inverses gives
  \[
  \epsilon 3^{K_p}e's_t\equiv
  -\sigma3^\beta2^t\pmod {D_p},
  \]
  which is exactly the displayed congruence.
- **Clause 2:** survived universally under the minimal floor hypotheses.
- **Clause 3:** survived by dividing
  \(Ds_t=y_tD_p-\sigma3^\beta2^t\) by \(DD_p\).
- **Clause 4:** survived for all 456 independently generated parameter
  windows (20,544 offsets).
- **Minimal-hypothesis floor:** survived an exhaustive box with 18,596
  antecedent tuples and the direct proof below.
- **Redundancy:** survived; the claimed implication is a one-prime
  contradiction from the step identity.
- **Reconciliation dictionary:** all three LIFT/COLL/CHAIN witness tuples were
  regenerated exactly.  The \(t=9\) witness is unguarded and the guarded
  witnesses have \(\lambda=0\).
- **Anti-telescope:** survived.  The recorded conductor bit lengths are
  \(1,3,4,13,23,41,59,76,143\), and none of the seven natural windows permits
  an index-preserving second step.
- **First permanent brick:** survived exactly:
  \(33363\cdot7153+2^4=47\cdot5077565\), predecessor sign-minima
  \(629,549\), and the false scalar substitution \(389708>33363\).
- **Second permanent brick:** its guarded \(0/7\) conclusion survives from the
  guard alone.  Its additional sentence, “Beta-indexed re-entry exists
  (36 cells at 2 of 7 pairs),” does **not**.  “One-sided predecessor
  representation” is not defined, no \(T\)-inventory for the 36 cells is
  specified, and exact search of the frozen tree finds no evidence leg for
  that count.  The only 36-cell check is STEPCL's different
  sign/beta/phase identity.  This is an unproved claim surface and an
  evidence-tests-its-own-clauses failure.
- **Phase-minimality note:** the seven phases and exact periods are true; the
  Lot C harness supplies independent prime-by-prime order certificates.
  Nevertheless, the frozen A tree contains no “order-minimality check” of the
  kind its lines 180–183 say established the claim.  That reproducibility
  statement is false at the pin.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not present in the universal algebra. Finite spine figures are fenced. |
| induction that presupposes termination | Not applicable; this is finite modular transport. |
| probabilistic or averaging heuristics presented as proofs | Not present. |
| circular use of a statement equivalent to Collatz | Not present. |
| exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | Not applicable. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | The four lemma clauses have proofs, not extrapolations.  The 36-cell consequence instead fails for absent definition/evidence. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not applicable. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Not found in the docketed lemma/floor.  Constants and quantifiers are explicit. |
| **Consequence sentences are claim surfaces** | **Failure:** the 36-cell “so beta is a state variable” surface has no defined inventory or test. |
| **Sequence quantifiers carry inventory bounds in the claim text** | The index-preserving anti-telescope does.  The 36-cell sentence does not. |
| **Reproducibility notes are claims** | **Failure:** no frozen check establishes either the 36-cell re-entry count or the asserted prime-by-prime phase-order check. |
| **Verdict words spelled in full** | Satisfied in this report. |
| **Certified-bracket functions fail loudly** | Not applicable; no bracket routine is used. |
| **A harness leg with no failing input is decoration** | Satisfied: `--inject-fault` changes \(389708\) and exits nonzero. |

The dedupe-before-testing discipline is not applicable.  The neighbouring
evidence-tests-its-own-clauses discipline fails exactly at the two frozen
reproducibility statements just identified.

**(c) Weakest steps re-derived.**

1. For the minimal floor, when \(\sigma=+1\),
   \(-1<s<z\); \(s=0\) would imply \(z\mid u\).  When \(\sigma=-1\),
   \(0<s<z+1\); \(s=z\) would again imply \(z\mid u\).  Thus
   \(1\le s\le z-1\), and solving \(yz=Ds+\sigma u\) gives both lower
   bounds.
2. If a prime \(p\mid D_p\) also divided \(e'\), then
   \(p\mid 2^ae_p\) and \(p\mid3^{K_p}e'\); the step identity would give
   \(p\mid e\), contrary to \(\gcd(D,D_p)=1\).
3. The \(j\)-th index-preserving application retains the same top offset,
   so its guard is \(2^T<D_{k-j+1}\).  For odd \(D_k>1\),
   \(2^{\lfloor\log_2D_k\rfloor}>D_k/2\); if
   \(D_k\ge2D_{k-1}\), the second guard fails.

**(d) Strongest attack.**  Counterexample searches attacked the canonical
range in a universal small box, the redundancy implication over bounded
exponent boxes, every guarded spine cell, and the scalar substitution.
Those mathematical attacks failed.  The successful attack was statement
reconstruction: neither the page nor either cited evidence tree defines and
tests the 36-cell inventory, and the claimed phase-order check is absent.
`memory/harness/frozen_surface_audit.py` checks both absences against the
extracted pin and has a failing mutation.

**(e) Dependency check.**  The live parent ledger bytes have SHA-256
`59bcfb46a0e32685d0663b2a4c145a804b31271b8352155b4c4ed6a4ce407b0d`.
L29(i) and L328 stand proved/tier 1; L260 and L261 stand proved/tier 2.
L419 is refuted/tier 0 context, not a premise.  L337 and L568 stand
proved/tier 0 and are treated only as named coordinate/settings rows because
the needed conductor identities were re-derived here.  Under the docket's
dual reading, L580 stands proved/tier 0: the standalone LOSSLAW algebra passes
given its named anchor coordinates, but (e) fails if L580 is treated as a
consumed premise.  The Bugeaud–Laurent 1996 and
Evertse–Schlickewei–Schmidt 2002 imports are not cited or consumed by the
frozen LOSSLAW target, so no specialization enters this proof.

STEPCL was checked before LOSSLAW's in-batch use of its shift formula.  There
is no citation cycle.

## Lot A — disjoint reproduction leg

The author route uses forward offsets and modular powers.  The independent
route enumerates the general floor directly, constructs each guarded window
from its right endpoint by modular halving, clears all inverse congruences,
and evaluates drift with `Fraction`.  These cannot share a forward-walk or
negative-modular-power bug.

Rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 timeout 300 \
  .fractal/main.collatz.research.verify_transport_bundles/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_transport_bundles/memory/harness/lot_a/verify_losslaw.py
```

Negative control: append `--inject-fault`; the scalar certificate fails and
the process exits 1.

## Lot A — verdicts

- Four transport clauses: survived attack.
- Minimal floor, redundancy, reconciliation, anti-telescope: survived attack.
- Scalar permanent brick: survived attack.
- Anchored-brick \(0/7\) guard obstruction: survived attack.
- Anchored-brick 36-cell consequence and frozen order-check claim: fell.
- **LOSSLAW package verdict: refuted-as-stated.**

## Lot B claim BARRIER — (a)–(e)

**(a) Restatement.**  Nine differently typed no-go rows are claimed to share
the transported-refuter schema without sharing targets.  Exactly L34 and L16
are claimed to reach the full conjecture; five Type-C rows are claimed to have
empty candidate codomain.  The Type-M extension is then claimed to stop at
true affine integrality, while every fixed-modulus approximation admits an
explicit divergent ghost ray.

**Per-part findings.**

- **Typed factoring:** the nine transports and companions survived their
  stated scopes.  The targets remain distinct.
- **Two-of-nine table:** the two free upgrades, L34 and L16, survived.
- **Direction law:** its sufficient direction is sound, but “exactly when” is
  false without an extra hypothesis.  Let \(A\) admit a model \(M\) with
  \(\neg COL\land\neg Q\) and another model \(N\) with
  \(COL\land\neg Q\).  The same false companion \(M\) proves
  \(A\nvdash COL\), so the row upgrades, while
  \(A\cup\{COL\}\not\models Q\) by \(N\).  Consequencehood is sufficient,
  not necessary, for an independently COL-falsifying companion.
- **Empty codomain:** the frozen page contradicts itself.  Its description,
  Type-C table, and consequence count say **five**:
  L26/L27, L38/L62, L167, L175, L19.  Sections 2a and 5(6) say **seven** by
  adding L5 and L118.  Those additions do not have empty candidate domains:
  L5 supplies equal-real solutions, and L118 realizes every cylinder at every
  scale.  Their conclusions fail; their candidate domains are inhabited.
- **Type-M closure:** survived.  The balanced-branching bijection is exact;
  dropping (Nd) gives images \([3,1,1,3]\), an all-odd growing orbit, and an
  order-\(N\) Ax3 violation.  For each fixed \(k\), the greedy parity-control
  construction gives an all-odd ray satisfying Ax4/Ax5\(_k\) and Ax2 with
  \(C_1=2^k+1\).

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not found; finite tree censuses are expressly fenced. |
| induction that presupposes termination | Not present.  The ray induction constructs every next term. |
| probabilistic or averaging heuristics presented as proofs | Not present in the target conclusions. |
| circular use of a statement equivalent to Collatz | **Failure in the claimed iff law:** entailment is sufficient, but the necessity direction ignores companions that independently falsify `COL`. |
| exceptional sets dropped from density arguments | Not found; L62's conditional prong is retained. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | The page explicitly leaves the positive-integer realization as the Collatz-species problem; no misuse found. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | Finite prefix/census evidence is fenced; the universal Type-M steps have algebraic proofs. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not applicable. |
| **Model-class transport instead of entailment** | The positive two-row classification does check entailment, but the universal “exactly when” necessity is overclaimed as above. |
| **Uniformity over an infinite family asserted from finitely many instances** | Not found in the Type-M theorem; \(C_1=2^k+1\) is explicitly \(k\)-dependent. |
| **Consequence sentences are claim surfaces** | **Failure:** “seven (empty codomain)” contradicts the five-row classification and misclassifies inhabited L5/L118 domains. |
| **Sequence quantifiers carry inventory bounds in the claim text** | The finite-\(k\) ray theorem quantifies one fixed \(k\) at a time and states its changing constant. |
| **Reproducibility notes are claims** | **Failure:** the author script says “all exact-integer, no floats” but uses `span**0.5`.  It does not change the recorded outcome, but the note is false. |
| **Verdict words spelled in full** | Satisfied in this report. |
| **Certified-bracket functions fail loudly** | Not applicable. |
| **A harness leg with no failing input is decoration** | Satisfied: the injected 7-to-10 cycle-edge mutation fails and exits 1. |

The dedupe-before-testing discipline is not applicable to the targeted
portfolio counts.  The evidence-tests-its-own-clauses discipline catches the
five/seven contradiction directly in the independent harness.

**(c) Weakest steps re-derived.**

1. The free bridge uses only soundness:
   \(M\models A\land\neg Q\) and
   \(A\cup\{COL\}\models Q\) imply \(M\models\neg COL\).  This proves the
   sufficient direction, not the converse.
2. Under (Nd), an injection from the \(2^j\) odd residues modulo
   \(2^{j+1}\) to the \(2^j\) residues modulo \(2^j\) is bijective; exactly
   \(2^{j-1}\) images are odd.
3. An added \(2^k\) at stage \(i+1\) propagates after \(j\) further odd
   steps as \(3^j2^{k-j}\).  It is even for \(j<k\) and odd at \(j=k\);
   hence one of the two choices controls exactly the next undetermined
   parity and makes the greedy induction causal.

**(d) Strongest attack.**  The strongest attack succeeded: the claimed
empty-codomain cardinality was extracted independently from all three page
locations and compared with the row semantics.  It yielded the direct
five-versus-seven contradiction and inhabited witnesses for both added rows.
Attempts to break balanced branching, the drop-(Nd) example, or the
finite-modulus ray failed.  The frozen-surface audit reads the competing
sentences and the inhabited-domain witnesses directly from the pinned page.

**(e) Dependency check.**  At verdict filing, L5, L16, L19, L26, L27,
L33, L34, L35, L38, L49, L62, L96–L101, L118, L146, and L167 stand
proved/tier 1; L175 and L315 stand proved/tier 2; L29(i) and L328 stand
proved/tier 1.  No cited carrying row has a stale mark.  L568 and L580
stand proved/tier 0.  They can support only the page's expressly
conditional/classification reading; if L580's boundary instrument is treated
as load-bearing, (e) fails at the current tier.  The core contradiction and
Type-M derivation do not consume it.  The two named BL96/ESS02 imports do not
occur on the frozen BARRIER page and are not consumed.

## Lot B — disjoint reproduction leg

The author route walks backward-tree censuses and enumerates offset tuples.
The independent route constructs the three closed \(T_{-1}\) cycles directly,
enumerates distinct induced residue maps rather than offset tuples, walks the
drop-(Nd) and finite-\(k\) rays forward, and compares the literal five- and
seven-row sets.  It therefore cannot share the author's tree-parent,
duplicate-offset, or prose-count bug classes.

Rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 timeout 300 \
  .fractal/main.collatz.research.verify_transport_bundles/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_transport_bundles/memory/harness/lot_b/verify_barrier.py
```

Negative control: append `--inject-fault`; the mutated \(T_{-1}\) cycle fails
and the process exits 1.

## Lot B — verdicts

- Typed nine-row factoring: survived attack at the fenced row scopes.
- Two-of-nine reach classification: survived as a portfolio count.
- Universal “exactly when” direction law: fell on its necessity direction.
- Five-row empty-codomain classification: correct; the page's competing
  seven-row version is false.
- Type-M closure and finite-modulus survivor: survived attack.
- **BARRIER package verdict: refuted-as-stated.**

## Lot C claim STEPCL — (a)–(e)

**(a) Restatement.**  Consecutive conductor errors satisfy the exact bilinear
step identity.  For a unimodular fan, the twist is a pure \(2\)-power on a
straight step and \(-2^a3^{-S}\) on a turn.  The signed \(q\le2\) condition
fails at the seven displayed deep conductors, while allowing a \(3\)-index
makes closure automatic.  The orientation, beta index, and phase then obey
the two closed formulas at every admissible fan step, and the seven recorded
beta-zero phases are canonical modulo exact periods.

**Per-part findings.**

- **Step identity:** survived on all eight recorded steps and algebraically:
  expanding \(2^a(2^{A_p}-3^{K_p})+
  3^{K_p}(2^a-3^c)\) gives \(2^A-3^K\).
- **Fan closed form:** survived on 558 Bezout-generated modes.
- **PROJ:** survived the proof and 1,239 divisor-first adversarial cases.
- **Seven-conductor refutation:** all nine local witnesses were regenerated:
  \(q=8,5,3,6,6,3,3,6,3\) at the displayed divisors.  Each prescribed
  \((A,K)\) was certified on the Stern–Brocot path by a target-directed
  ancestor reconstruction.
- **Explicit turn:** \(x\bmod2593=886\), and BSGS found neither \(x\) nor
  \(-x\) in \(\langle2\rangle\); the 6791 check agrees.
- **BETA-CL and transport:** survived on 8,928 sign/beta cells generated from
  Bezout neighbours.
- **Phase minimality:** all factorisations multiply back, their factors pass
  complete trial-primality checks, local orders combine to the seven exact
  periods, every prime cofactor test is nontrivial, and every phase lies in
  \([0,\operatorname{ord}_D(2))\) and realizes the transported base up to the
  recorded sign.
- **Frozen evidence surfaces:** the page says `evidence/main.py` covers “the
  C1/C2 refutation witnesses,” but that file covers only 2593 and 6791 at the
  one explicit C2 turn.  The separate census covers the other six
  conductors.  More importantly, the evidence-scope sentence says the
  conductor factorizations and phase orders are checked for primality and
  minimality, but neither frozen script performs those checks.  The
  independent harness establishes the arithmetic; it also proves that the
  frozen coverage claims are false as written.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not found in the algebraic formulas. |
| induction that presupposes termination | Not applicable. |
| probabilistic or averaging heuristics presented as proofs | Not present. |
| circular use of a statement equivalent to Collatz | Not present. |
| exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | Not applicable. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | The seven failures are exactly seven finite statements; universal fan/BETA laws have proofs. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not applicable. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Not found; the closed forms are symbolic identities. |
| **Consequence sentences are claim surfaces** | The claimed 40-divisibility and beta absorption both survived. |
| **Sequence quantifiers carry inventory bounds in the claim text** | C1 is an explicit seven-element list; the arbitrary-depth transport law states its fan hypotheses. |
| **Reproducibility notes are claims** | **Failure:** `main.py` does not cover all C1 witnesses, and no frozen script performs the claimed phase-order minimality checks. |
| **Verdict words spelled in full** | Satisfied in this report. |
| **Certified-bracket functions fail loudly** | Not applicable. |
| **A harness leg with no failing input is decoration** | Satisfied: replacing \(q_{2593}=8\) by 7 produces a named failure and exit 1. |

The dedupe-before-testing discipline is not applicable.  The
evidence-tests-its-own-clauses discipline fails at the two frozen coverage
notes, even though the independent leg verifies the underlying arithmetic.

**(c) Weakest steps re-derived.**

1. If \(u=r+nv\), reduction of \(3^{nK}\) to \(2^{nA}\) modulo
   \(D=|E(v)|\) gives \(E(u)\equiv2^{nA}E(r)\).  If \(u+r=nv\), then
   \(3^SE(u)\equiv-2^aE(r)\).  These are the two fan formulas.
2. Reduction \((\mathbb Z/D)^\times\to(\mathbb Z/m)^\times\) is
   surjective for \(m\mid D\), sends \(\langle2\rangle_D\) onto
   \(\langle2\rangle_m\), and therefore induces a quotient homomorphism;
   the order of \(3H_m\) divides that of \(3H_D\).
3. Substituting the turn inverse
   \(x^{-1}=-2^{-a}3^S\) into
   \(gD_{pp}=-\sigma\epsilon\eta3^{\beta-K_p}x^{-1}\), and replacing
   \(3^{-K_p}\) by \(2^{-A_p}\), gives
   \(\sigma'=+\sigma\epsilon\eta\),
   \(\beta'=\beta+S\), phase \(-(A_p+a)\).  The straight formula follows
   identically with \(x^{-1}=2^{-nA_p}\) and the surviving minus sign.

**(d) Strongest attack.**  The deepest mathematical attack avoided the
author's path generator and subgroup enumeration: it reconstructed each target
from its prescribed rational, used exact power signs to audit every ancestor,
and used factor/order certificates plus BSGS for membership.  All mathematical
targets survived.  The successful attack was instead the mandatory
reproducibility audit: the claimed script coverage is objectively broader than
the code.  The frozen-surface audit checks the target page and both frozen
source files directly.

**(e) Dependency check.**  STEPCL's displayed algebra is self-contained in
this report.  L568 stands proved/tier 0 as the home setting and L337 stands
proved/tier 0 as the named general identity; neither is silently consumed,
because the exact step and fan identities were re-derived.  If L337 is treated
as a load-bearing citation rather than a named setting, the current-tier
reading fails (e); the standalone reading passes.  No L580, BL96, or ESS02
specialization is consumed.

## Lot C — disjoint reproduction leg

The author route generates one Stern–Brocot path forward, enumerates
\(\langle2\rangle\) by repeated doubling, sweeps conductors first, and scans
coordinate boxes.  The independent route reconstructs each prescribed
target's ancestor path, computes orders by factor/cofactor certificates and
membership by baby-step giant-step, enumerates divisor/cofactor pairs first,
and generates fans from Bezout neighbours.  These routes do not share the
author's path-state, subgroup-list, conductor-sweep, or coordinate-box bug
classes.

Rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 timeout 300 \
  .fractal/main.collatz.research.verify_transport_bundles/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_transport_bundles/memory/harness/lot_c/verify_stepcl.py
```

Negative control: append `--inject-fault`; the \(q_{2593}\) check fails and the
process exits 1.

## Lot C — verdicts

- Step identity, fan closed form, PROJ: survived attack.
- Seven deep quotient witnesses and explicit signed-closure failure: survived
  attack.
- BETA-CL and both transport laws: survived attack.
- Phase and exact-period arithmetic: survived independent attack.
- Frozen main-script coverage and order-minimality coverage claims: fell.
- **STEPCL package verdict: refuted-as-stated.**

## Attacks that failed

- No counterexample to LOSSLAW's four transport clauses was found in 20,544
  guarded offsets or in the universal 18,596-tuple floor box.
- No exception to LOSSLAW's redundancy implication, anti-telescope, or exact
  scalar brick was found.
- No failure of BARRIER's row typing, two-row reach count, balanced branching,
  drop-(Nd) example, or fixed-modulus survivor was found.
- No failure of STEPCL's algebraic identities, nine local quotient orders,
  seven path positions, explicit deep turn, BETA-CL, transport shifts, exact
  periods, or phase representatives was found.
- The legacy STEPCL certificate also survived:
  \(x=374237426643346734\),
  \(\operatorname{ord}_{44835377399}(2)=22417688699\),
  \(x^{\operatorname{ord}}=-1\), and
  \(2^{1926357457633994}\equiv-x\pmod{420491770248316829}\).

## Verdict summary

| Lot | Claim verdict | Decisive finding |
| --- | --- | --- |
| A — LOSSLAW | **refuted-as-stated** | The permanent-brick 36-cell consequence is undefined and untested; the asserted frozen phase-order check is absent. |
| B — BARRIER | **refuted-as-stated** | Five and seven empty codomains are both asserted; L5/L118 are inhabited.  The direction-law necessity is also false without an extra hypothesis. |
| C — STEPCL | **refuted-as-stated** | The mathematics survived, but the frozen script-coverage and order-minimality coverage statements are false. |

These are candidate verdicts only.  Any tier action belongs to the
commissioning parent and countersigning root.
