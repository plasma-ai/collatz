# Refuting-edge kill spot-audit

## Header

- **Audit vehicle:** `main.collatz.verify_kill_spotaudit`.
- **Commissioning branch:** `main.collatz`.
- **Auditing branch:** `main.collatz.verify_kill_spotaudit`.
- **Object audited:** five fleet verdicts of `refuted-as-stated`; this report
  audits each **kill**, not the underlying mathematical claim.
- **Rules read:** `wiki/anatomy.md`, `wiki/nodes/verify.md`,
  `wiki/approach_vetting.md`, the steward canon under `wiki/nodes/steward/`,
  `wiki/nodes/node_types.md`, `wiki/nodes/node_authoring.md`,
  `wiki/nodes/steps.md`, `helm/orders.md`, and `helm/chart.md`.

The five picks and all three docket pins below were fixed and written here
before any kill was audited:

| # | Front | Sample | Frozen docket pin | Committed report read |
|---|---|---|---|---|
| 1 | g1 | L611 | `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382` | `dfa411bbf2a5ae13bad82c7703b404aca5d49271:.fractal/main.collatz.g1.verify_supply_package/REPORT.md` |
| 2 | g1 | L612 | `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382` | same g1 report |
| 3 | g1 | L613 | `837cce4d04f7ea8f7e5a7578a0c5de1de2d27382` | same g1 report |
| 4 | g0 | L618 | `cc80536bce517002b68f5ef7319a0ccdbaa940da` | `42d65f4366d45736499f7c469a453643ab532b87:math/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/report.md` |
| 5 | g2p | L584 | `bfee10d38d829b5326df0e757213070aea9bde8d` | `50226448d37e831c855005480698a6a1ca3bf7a4:.fractal/main.collatz.g2p.verify_g2p_pool3/REPORT.md` |

The PLAN-supplied g0 report locator
`f32c97f3:.fractal/main.collatz.g0.verify_corner_pool3/REPORT.md` does not
resolve: the named commit contains the steward seed but no `REPORT.md`, and the
exact pathname has no commit on `HEAD` ancestry. The report was adopted at the
claim-local verifier home shown in row 4; that adopted report names the same
vehicle and its own frozen pin. This is a source-location correction, not a
verdict about L618.

The rooted frozen statement/proof paths are:

- L611:
  `math/g1_tower/L611_ess_uniform_count_import_row/_index.md` (no
  `_proof.md` exists at the pin).
- L612:
  `math/g1_tower/L612_low_low_hop_census/_index.md` and `_proof.md`.
- L613:
  `math/g1_tower/L613_pair_uniform_census_rate/_index.md` and `_proof.md`.
- L618:
  `math/g0_cycles/L618_depth_m_collapse_identity/_index.md` and `_proof.md`.
- L584:
  `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md`.

All were extracted with `git archive <docket-pin> -- <named-paths>` into
node-local scratch. The three docket pins each printed type `commit`.

## Independence

1. **Committed-clean/no-merge state.** PREPARE's
   `git status --short --branch` printed

   ```text
   ## main.collatz.verify_kill_spotaudit
   ?? .fractal/main.collatz.verify_kill_spotaudit/
   ```

   The sole untracked path is this audit vehicle's own seed. `MERGE_HEAD`
   printed `NONE`; `git log --merges main.collatz..HEAD --oneline` printed no
   row. The same output was reproduced immediately before this header was
   written.

2. **Invariant merge-base.** PREPARE and the pre-header recheck both printed

   ```text
   77fe4b8304f45bb94eb23b21da2a21d18b096cc3
   ```

   for `git merge-base HEAD main.collatz`. No merge, rebase, checkout, or
   upstream integration occurred.

3. **Resolving seed pin.** `git cat-file -t
   363fde285d4b853069cfe1c820ea5d7b50278498` printed `commit`. The docket pins
   in the table likewise each printed `commit`.

4. **Archive extraction.** PREPARE's `git archive
   363fde285d4b853069cfe1c820ea5d7b50278498` extraction succeeded and its tar
   inventory began with committed `.fractal/` paths. For this docket, separate
   bounded `git archive` commands at the three docket pins printed an
   eight-file inventory consisting exactly of the statement/proof paths listed
   above; no sampled statement was read from a working tree.

5. **Subscriptions and sealed inbox.** PREPARE found two auto-wired
   `main.collatz` subscriptions, but the inbox printed `0 unread (0 total)` and
   the feed was never listed or read. `fractal radio unsub
   --node=main.collatz` printed `Removed 2 subscriptions.` Thereafter
   `fractal radio subs --json` printed `[]`. At EXECUTE start and immediately
   before this header, the inbox again printed `0 unread (0 total)` and `[]`;
   there are no arrival UUIDs.

For path resolution only, a bounded `git ls-tree` query was run on the exact
committed g0 report-home directory after the PLAN-supplied `REPORT.md` failed
to resolve. It printed filenames, including plan and memory filenames, but no
contents from any plan, memory, scratch file, or author narrative were opened
or read. All substantive verifier reads remain confined to the three committed
reports and their permitted harnesses.

## Sample 1 — L611

### (a) Restatement

At pin `837cce4d...`, L611 has no dynamical map. It is a pure Diophantine
import with two separately quantified assertions. First, for every
algebraically closed characteristic-zero field \(K\), every \(n\geq1\), every
finite-rank-\(r\) subgroup \(\Gamma\leq(K^\times)^n\), and every tuple of
nonzero coefficients \(a_1,\ldots,a_n\), the number of
\(x\in\Gamma\) satisfying
\[
 \sum_{i=1}^n a_i x_i=1
\]
and having every nonempty left-hand subsum nonzero is at most
\[
 A(n,r)=\exp\!\bigl((6n)^{3n}(r+1)\bigr),
\]
uniformly in the coefficients. Second, for every finitely generated
extension \(F/\mathbb Q\), finitely generated \(G\leq F^\times\), and
nonzero weighted coefficients, the Evertse--Győry precursor supplies a
coefficient-uniform qualitative bound \(C_1(n,G)\) for nondegenerate
solutions in \(G^n\), not generally explicit for \(n>2\). Substitution
\(n=r=2W+1\) yields
\[
 B_W=\exp\!\bigl((6(2W+1))^{3(2W+1)}(2W+2)\bigr),
 \qquad B_1=\exp(4\cdot18^9).
\]
Neither import locates or height-bounds a solution.

The audited kill is narrower than this mathematical import but is part of the
frozen claim surface. The card additionally says that an authenticated 2004
Evertse carrier prints the *same* nondegeneracy convention and that no formula
or hypothesis discrepancy remains. The steward's kill says this consequence
sentence is false: the carrier's displayed definition indexes subsums by
\(\{1,\ldots,r\}\), whereas ESS and L611 index them by
\(\{1,\ldots,n\}\). It expressly preserves the main import and specialization.

### (b) Checklist verdicts and named checks

**Named check (a), refuting witness runs — pass.** I independently downloaded
the exact carrier PDF from the report's arXiv-v1 URL. Its SHA-256 printed

```text
faff4f8864c9a045a5abb3048818c6d282276564e5430f2fb62c703de061b827
```

matching the steward's authenticated pin. Running `pdftotext -layout` and the
bounded exact-file query

```sh
rg -n -C 5 'non-empty subset I|non-degenerate if' \
  .fractal/main.collatz.verify_kill_spotaudit/tmp/execute/sources/l611/evertse_2004_layout.txt
```

printed equation (1.3) with “non-empty subset \(I\) of
\(\{1,\ldots,r\}\),” while a later displayed condition printed
\(\{1,\ldots,n\}\). Thus the reported contradiction is in the authenticated
bytes, not inferred from an exit code.

**Named check (b), frozen-statement match — pass.** The frozen quantifiers are
exactly those restated above. There is no \(T\), \(C\), or Syracuse map and no
parity clock: the card says `[map: none consumed -- pure Diophantine import
row]`. The kill does not substitute a dynamical convention or attack a
stronger count theorem. It attacks an additional frozen card sentence that the
commissioned report explicitly included in its “filed subjects.” Under
`wiki/nodes/verify.md`, consequence sentences are independently auditable
claim surfaces. The \(r/n\) discrepancy therefore hits the frozen subject
actually adjudicated; it is not a counterexample to ESS and the report does
not sell it as one.

**Named check (c), cited-clause fidelity — pass.** The steward says:
“the card says that the authenticated Evertse 2004 carrier gives ‘the same
... nondegeneracy convention’ and concludes that no hypothesis discrepancy
remains.” The frozen card actually says:

> “The Evertse 2004 self-citation carrier gives the same formula and
> nondegeneracy convention.”

and, after comparing field conventions,

> “No formula or hypothesis discrepancy remains.”

The citation therefore says exactly what the kill says it says. The carrier
source then prints \(r\) at that definition, so the comparison is clause
faithful.

**Audit checklist, item by item (applied to the kill):**

- **“Almost all” upgraded to “all”: not applicable.** The kill is one literal
  source/card comparison, not a density or genericity claim.
- **Induction presupposing termination: not applicable.** No induction or
  orbit termination occurs.
- **Probabilistic/averaging heuristic as proof: not applicable.** The witness
  is a byte identity plus finite exact subset arithmetic.
- **Circular use of a Collatz-equivalent statement: not applicable.** The
  killed clause is bibliographic fidelity in a Diophantine import.
- **Exceptional set dropped: not applicable.** No exceptional-set inference
  carries the kill.
- **2-adic conjugacy misuse: not applicable.** No 2-adic model appears.
- **Finite verification overclaimed: cleared.** The finite
  \((n,r)=(3,1)\) tuple below witnesses that the two printed definitions differ;
  it is not offered as a proof or disproof of the universal ESS bound.
- **Relaxed/averaged convergence substituted for an orbit: not applicable.**
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system classification is used.
- **Infinite-family uniformity from finite instances: not applicable.** The
  kill is literal source fidelity, not extrapolation.
- **Consequence sentence as claim surface: cleared.** This is exactly the
  checklist rule under which the frozen “same convention” consequence is
  audited.
- **Sequence inventory bound omitted: not applicable.** No sequence
  quantifier occurs in the kill.
- **Reproducibility note as claim: cleared.** Both the source URL and its
  digest were reproduced, and the cited text printed.
- **Verdict words spelled in full: cleared.** The steward filed
  `refuted-as-stated`; this report uses both required vocabularies in full.
- **Certified bracket fails loudly: not applicable.** No numerical enclosure
  or capped iteration is used.
- **Harness with no failing input: cleared.** The independent leg's
  `repair-index` input repairs \(r\) to \(n\), prints
  `FAIL carrier_prints_rank_index` and `RESULT FAIL`.

The two pointed-elsewhere disciplines do not bite: there is no orbit ensemble
to deduplicate, and the killed source-fidelity clause has both a positive
source-byte test and the `repair-index` red control.

### (c) Weakest steps re-derived

1. **The carrier bytes are the cited carrier.** The PDF digest reproduced the
   report's pin. Independently, the arXiv-v1 TeX-source gzip had SHA-256
   `554cffc9e86129ff0384eef4bad6a15159c0d6e6f8ff39b3de6c075862edf781`.
   Its literal TeX first defines nondegeneracy using the rank endpoint \(r\)
   and later uses the variable endpoint \(n\).
2. **The difference is semantic, not only typographical.** Let \(n=3\),
   \(r=1\), and let the three exact terms \(a_i x_i\) be
   \((1,-1,1)\). Their total is \(1\). The printed \(r\)-indexed condition
   checks only subset \(\{1\}\) and accepts; the \(n\)-indexed condition
   rejects because subsets \(\{1,2\}\) and \(\{2,3\}\) sum to zero. These
   terms can occur at the identity element of a rank-one subgroup, so the
   index conventions are genuinely inequivalent on the stated domain.
3. **The kill's scope is the whole frozen card.** The commissioned report's
   header includes “all notes on the pinned cards” in its filed subject, and
   the canonical checklist independently exposes consequence sentences.
   Hence restricting “as stated” post hoc to the YAML theorem block would
   change the adjudicated object.

### (d) Strongest attack and disjoint reproduction

The strongest attack on the kill was that \(r\) is an obvious source typo, the
intended convention is forced by an \(n\)-term sum, and the YAML `statement:`
itself uses \(n\); on that repaired reading the mathematical import survives.
That attack does **not** refute the kill actually filed. The steward explicitly
called the \(r\) a typo, preserved ESS, and killed only the frozen card's
literal claim of source identity and absence of discrepancy. A true intended
theorem cannot make a false literal source-fidelity sentence true.

The mandatory disjoint leg is
`harness/l611/kill_audit.py`. The steward extracted rendered PDF text; this
leg authenticates and parses the arXiv TeX source instead, then exhaustively
checks the exact separating tuple. The routes do not share PDF layout or
text-extraction bug classes. Exact rerun:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l611/kill_audit.py \
  --repo . \
  --source-gzip \
  .fractal/main.collatz.verify_kill_spotaudit/tmp/execute/sources/l611/evertse_2004_source
```

Printed output read:

```text
PASS source_digest: sha256=554cffc9e86129ff0384eef4bad6a15159c0d6e6f8ff39b3de6c075862edf781
PASS card_claims_literal_agreement: card says same convention and no discrepancy remains
PASS carrier_prints_rank_index: TeX has non-empty I subset {1,...,r}
PASS carrier_later_prints_n_index: TeX later has non-empty I subset {1,...,n}
PASS exact_definition_separation: n=3, rank=1, terms=(1, -1, 1), total=1, carrier_accepts=True, pinned_accepts=False, zero_subsets=[(1, 2), (2, 3)]
checks=6/6
RESULT PASS
```

The input that makes this leg fail is `--mutation repair-index`; it repairs the
first \(r\) to \(n\). That run printed:

```text
FAIL carrier_prints_rank_index: TeX has non-empty I subset {1,...,r}
checks=5/6
RESULT FAIL
```

### (e) Dependency check

The kill consumes the frozen L611 card, the authenticated external carrier,
and the audit rule that consequence sentences are claim surfaces. It consumes
no corpus claim as a mathematical premise. The frozen card has
`depends_on: []`. The sanctioned verdict-time read
`git show main.collatz:math/lemmas.md` shows live L611 as
`proved | 0`, with no stale mark and no dependency column entry. This live
owner-pen state does not alter the audit of the prior frozen sentence. Part
(e) is therefore satisfied vacuously for the kill-as-claim; the external
primary source is not a ledger row.

### Verdict

**`kill-sound`.** The source byte, exact frozen clause, and adjudicated scope
all match. My attack on the kill failed, so the contract verdict on the
kill-as-claim is **`refutation-failed`**. The surviving core is the ESS/E-G
count import and \(B_W\) specialization; the killed surface is only the
carrier-fidelity consequence.

## Sample 2 — L612

### (a) Restatement

Fix a divergent positive shortcut-\(T\) orbit and list its anchors in
all-anchor order \(k=0,1,\ldots\), with odd mantissa \(m_k\). For all integers
\(M,K\geq1\), put
\[
 q_M=\left\lceil M/2\right\rceil,\qquad
 B_W=\exp\!\bigl((6(2W+1))^{3(2W+1)}(2W+2)\bigr),
\]
\[
 C_M(K)=q_M^2\sum_{W=1}^K B_W .
\]
Clause (a) says that for each \(W\geq1\), no more than
\(q_M^2B_W\) ordered whole-orbit anchor pairs \((k,k+W)\) have both
mantissas at most \(M\), and hence at most \(C_M(K)\) such pairs have
separation between \(1\) and \(K\). Clause (b) carries that global exception
budget into **every** length-\(N\) anchor window, uniformly in its start:
\[
 \#\{k:m_k\leq M\}\leq
 \left\lceil\frac{N}{K+1}\right\rceil+C_M(K).
\]
For every \(0<\epsilon\leq1\), its displayed sufficient modulus is
\[
 K_\epsilon=\lceil2/\epsilon\rceil,\qquad
 N_\epsilon=\left\lceil
 \frac{2(C_M(K_\epsilon)+1)}{\epsilon}\right\rceil,
\]
after which every window has low-bank fraction strictly below \(\epsilon\).
Clause (c), conditionally on infinitely many low-bank anchors, says no more
than \(C_M(K)\) of the first \(R\) consecutive return gaps are at most \(K\);
the corresponding quantile threshold tends to infinity. Nothing asserts a
last exception, height, onset, moving bank, or pd-substream transfer.

The steward filed two kinds of kill. First, it read the frozen significance
sentence saying the density display “first bites” near
\(\exp(4\cdot18^9)\) as a claim about the displayed
\((K_\epsilon,N_\epsilon)\), for which \(\epsilon=1\) already invokes
\(B_2\), not \(B_1\). Second, report-contract part (e) fails: L580 is an
external tier-0 load-bearing premise and batch-internal L611 did not pass
before L612 was graded.

### (b) Checklist verdicts and named checks

**Named check (a), refuting witness runs — arithmetic pass, semantic
qualification.** I extracted the steward's `verify_l612.py` byte-for-byte:
both the committed blob and copy printed
`1e4c357e1aaffb6152ffe974db20166479e1706f`. Its standing command printed
12/12 and:

```text
PASS  pinned_card_density_scale_refutation  K_1=2, budget_span=2, log_B1=793437161472, log_B2=86093442000000000000000; N_1 > 2*exp(log_B2), contradicting the card's exp(log_B1) note
RESULT PASS
```

The byte-faithful `--mutation shrink-modulus` run printed:

```text
FAIL  pinned_card_density_scale_refutation  K_1=2, budget_span=1, log_B1=793437161472, log_B2=86093442000000000000000; N_1 > 2*exp(log_B2), contradicting the card's exp(log_B1) note
checks: 11/12
RESULT FAIL
```

Thus the witness runs and its integer arithmetic is correct. Its final word
“contradicting,” however, assumes that the card's informal “first bites”
sentence refers uniquely to the displayed sufficient \(N_\epsilon\).
That semantic strengthening is not forced; check (c) below records it. The
independent dependency kill requires no such reading and survives.

**Named check (b), frozen-statement match — pass for the dependency kill.**
The map is L379's positive shortcut
\[
 T(x)=\begin{cases}(3x+1)/2,&x\ \text{odd},\\x/2,&x\ \text{even},
 \end{cases}
\]
and an anchor is an odd value reached after the even halvings (or the initial
odd point), indexed in all-anchor order. There is no parity-word convention in
the killed consequence; no \(C\)-clock, Syracuse accelerated clock, or
before/after parity switch enters either the scale arithmetic or part (e).
The frozen proof explicitly consumes L580's bridge and L611's ESS count, and
the frozen metadata declares `[L29, L379, L580, L611]`. The decisive
dependency attack therefore hits the exact frozen proof scope.

**Named check (c), cited-clause fidelity — mixed.** For the numerical ground,
the steward paraphrases the card as saying “the **displayed density modulus**
first bites” at the \(B_1\) scale. The frozen card actually says:

> “\(C_M(1)\approx\exp(7.9\times10^{11})\) and the density display first
> bites at \(N\gtrsim\exp(7.9\times10^{11})\) anchors.”

It does not say “the prescribed \(N_\epsilon\).” Indeed, setting \(K=1\) in
the theorem's preceding window bound gives
\[
 \frac{\#\{m_k\leq M\}}N
 \leq\frac12+\frac{C_M(1)+1}{N},
\]
so for fixed \(M\), a first nontrivial strict-\(<1\) density consequence
really does occur on the \(B_1\) scale. The report silently strengthens an
informal phrase; its numerical ground should not be reused as a standalone
kill. For the decisive ground, clause fidelity passes: the frozen metadata
literally says `depends_on: [L29, L379, L580, L611]`, and proof steps 1 and 5
explicitly cite L580 and L611 for bridge/nondegeneracy and ESS counting.

**Audit checklist, item by item (applied to the kill):**

- **“Almost all” upgraded to “all”: not applicable.** The decisive ground is
  dependency standing.
- **Induction presupposing termination: not applicable.**
- **Probabilistic/averaging heuristic as proof: not applicable.** All tested
  scale and tier facts are exact.
- **Circular Collatz-equivalent premise: not applicable.** The statement is
  conditional on a divergent orbit; the kill does not infer termination.
- **Exceptional set dropped: not applicable to the kill.** The report attacks
  a modulus note and premise grades, not a density derivation.
- **2-adic conjugacy misuse: not applicable.**
- **Finite verification overclaimed: cleared.** The scale comparison is
  symbolic; the tier failure is a complete ledger read.
- **Relaxed/averaged convergence substituted: not applicable.**
- **Model-class transport instead of entailment: not applicable.**
- **Infinite-family uniformity from finite instances: cleared.** The decisive
  tier facts are row-wide. The numerical computation uses the quantified
  endpoint \(\epsilon=1\), not extrapolation.
- **Consequence sentences as claim surfaces: finding.** The steward was right
  that the sentence is auditable but over-strengthened its ambiguous
  “first bites” wording. This flaw is non-load-bearing because part (e)
  independently fails.
- **Sequence inventory bounds: cleared.** The report retains
  \(0<\epsilon\leq1\), fixed \(M\), and all-anchor windows. No inventory drift
  supports the dependency ground.
- **Reproducibility notes as claims: cleared.** The committed witness's blob,
  standing output, and named red input reproduced.
- **Verdict words spelled in full: cleared.** The steward uses
  `refuted-as-stated`.
- **Certified bracket fails loudly: not applicable.** Exponentials are never
  numerically enclosed.
- **Harness with no failing input: cleared.** Besides the steward mutation,
  my disjoint leg fails on both `repair-scale` and
  `promote-dependencies`.

There is no ensemble significance computation to deduplicate. The disjoint
leg watches both asserted grounds; repairing either produces a named red
control.

### (c) Weakest steps re-derived

1. **Exact displayed scale.** At \(\epsilon=1\),
   \(K_\epsilon=\lceil2\rceil=2\), so
   \(C_M(2)=q_M^2(B_1+B_2)>B_2\) and
   \(N_1>2\exp(6\cdot30^{15})\), where
   \(6\cdot30^{15}=86093442000000000000000\). This confirms the steward's
   arithmetic about the *prescribed* modulus.
2. **The cited prose does not uniquely name that modulus.** The exact
   \(K=1\) consequence above proves that an unqualified “first bite” can occur
   near \(C_M(1)\). Thus the arithmetic does not by itself falsify the exact
   sentence quoted from the frozen card. This is the earliest unsupported
   implication in the steward's numerical ground.
3. **Part (e) independently fails.** The frozen ledger gives L29 and L379
   tier 1, but L580 and L611 tier 0, all without stale marks. L580 is outside
   the batch; L611 was adjudicated first and did not pass. The verify contract
   makes either load-bearing failure fatal, regardless of the survival of
   particular mathematical fragments.

### (d) Strongest attack and disjoint reproduction

The strongest attack **succeeded against one rationale**: the report's
“displayed modulus” wording is stronger than the frozen “density display”
sentence, and the \(K=1\) theorem bound supplies a coherent \(B_1\)-scale
reading. This exposes an overclaimed auxiliary refutation.

The strongest attack on the **verdict** failed. The proof expressly imports
L580 and L611; at the docket L580 was external tier 0 and L611 failed earlier
in this same ordered batch. Either violates contract part (e). No map or
asymptotic interpretation changes those facts.

The mandatory disjoint leg is `harness/l612/kill_audit.py`. Unlike the
steward's anchor-chain, rank-certificate, and 131,064-window enumeration, it
parses only the frozen formulas, ledger tail fields, and report ordering; it
never generates an orbit or evaluates an exponential. Exact rerun:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l612/kill_audit.py \
  --repo .
```

Printed output read:

```text
PASS displayed_K_formula: epsilon=1 gives K_epsilon=2
PASS displayed_C_formula: included widths=(1, 2)
PASS exact_exponents: log_B1=793437161472, log_B2=86093442000000000000000
PASS displayed_modulus_scale_contradiction: q_M>=1, so C_M(2)>exp(log_B2) and N_1>2*exp(86093442000000000000000); advertised_log=793437161472
PASS declared_dependencies: L580 and L611 are load-bearing declared premises
PASS dependency_contract_failure: L580=('proved', '0', ''), L611=('proved', '0', ''), L611_batch_failed=True
checks=9/9
RESULT PASS
```

The input `--mutation repair-scale` printed two failures and `RESULT FAIL`.
More importantly for the verdict carrier, `--mutation promote-dependencies`
changes L580/L611 to tier 1 and the L611 batch outcome to passing; it printed:

```text
FAIL dependency_contract_failure: L580=('proved', '1', ''), L611=('proved', '1', ''), L611_batch_failed=False
checks=8/9
RESULT FAIL
```

### (e) Dependency check

At the docket pin, and again in the sanctioned live parent-branch ledger read:

```text
L29   proved  tier 1  no standing mark
L379  proved  tier 1  no standing mark
L580  proved  tier 0  no standing mark
L611  proved  tier 0  no standing mark
L612  proved  tier 0  no standing mark
```

L29 and L379 satisfy part (e). L580 does not: its bridge identity,
nondegeneracy, ratio recovery, and visit-once assembly are cited rather than
proved, and it is an external tier-0 premise. L611 is batch-internal but the
batch rule admits it only if it passes first; Sample 1 confirms the pinned
L611 row was correctly adjudicated `refuted-as-stated`. The current owner-pen
L611 and L612 rows are again `proved | 0`, but that live repair does not
retroactively pass the frozen batch and itself remains below tier 1.

### Verdict

**`kill-sound`**, on the independent part-(e) grounds. The steward's
numerical “displayed modulus” rationale overreads the exact frozen prose and is
not sound as a standalone kill; that defect should be corrected in any durable
reuse of the report. It does not change the row adjudication because two
load-bearing citations fail the explicit contract. My attack on the overall
kill therefore failed, so the contract verdict on the kill-as-claim is
**`refutation-failed`**.

## Sample 3 — L613

### (a) Restatement

At pin `837cce4d...`, the setting is L379's positive shortcut-\(T\) map,
with anchors \(x=2^d m-1\), \(d=v_2(x+1)\geq1\), odd \(m\), and anchors
indexed in all-anchor order. Put
\[
 B_W=\exp\!\bigl((6(2W+1))^{3(2W+1)}(2W+2)\bigr),\qquad
 B_1=\exp(4\cdot18^9).
\]

The frozen statement has six parts. For every \(W\geq1\) and every ordered
pair \(a,b\) of odd positive integers, (a) bounds by \(B_W\) all positive
exponent words satisfying L580(b)'s endpoint bridge with
\((m_0,m_W)=(a,b)\). It consequently bounds the corresponding source depths
without an orbit hypothesis, and, for every odd \(a\) and every
\(M,W\geq1\), bounds depths landing at mantissa at most \(M\) by
\(\lceil M/2\rceil B_W\). On every divergent positive \(T\)-orbit, (b)
bounds the total number of all-anchor occurrences of every span-\(W\)
ordered pair by \(B_W\), using divergence only through L29(i)'s
pairwise-distinctness.

For every \(W,N\geq1\) and starting index \(t\), (c) says that the number
\(D\) of distinct mantissas in
\(m_t,\ldots,m_{t+N+W-1}\) satisfies
\[
 N\leq D^2B_W,\qquad D\geq\sqrt{N/B_1}.
\]
Clause (d) specializes to \(W=1\): every \(N+1\)-anchor window has a
mantissa at least
\[
 2\left\lceil\sqrt{N/B_1}\right\rceil-1.
\]
Clause (e) says that for every \(D,B\geq1\) a
\(D^2B+1\)-letter word over \(D\) symbols realizes every ordered pair
exactly \(B\) times. It concludes that pair multiplicity alone cannot force
a faster record rate, an onset index, or rarity of a mantissa; this no-go is
explicitly fenced to that currency and not to mechanisms carrying more
orbit structure.

Finally, (f) gives
\(\log B_1=793437161472\), displays an approximate binary logarithm, and
says (d) forces a mantissa exceeding \(M\) “only once”
\[
 \log_2N\geq\log_2B_1+
 2\log_2\!\left(\frac{M+1}{2}\right)
 \tag{L613-f}
\]
for every \(M\) in
\(\{3,31,10^3,10^6,10^{12}\}\). The scope fence is counts and rates only:
no height, location, moving bank, pd-substream transfer, or recurrence
claim.

The steward's decisive kill is that (L613-f) is not the exact threshold
claimed for even \(M\). It separately identifies a finite-to-infinite gap in
the proof of two appended no-go consequences, false evidence-surface notes,
one decorative author check, and three failed load-bearing dependency edges.
It preserves the orbit-free census, orbit census, diversity/record bounds,
and finite square-root sharpness conditional on repaired carriers.

### (b) Checklist verdicts and named checks

**Named check (a), refuting witness runs — pass.** The steward witness was
copied byte-for-byte from the committed report tree; both Git and local blobs
printed
`b9f7f49ba1af20619ac96a7282126fd4b75362ee`. After reading all 821 lines, I
ran:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l613/steward_witness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128
```

The printed output included:

```text
PASS  finite_extremal_blocks_have_fresh_symbol_infinite_extensions  delay=0:prefix_pairs=109:max=2; delay=17:prefix_pairs=126:max=2; delay=101:prefix_pairs=210:max=2
PASS  pair_bound_does_not_force_a_fixed_symbol_rare  prefix length 1000, pair multiplicity 1, fixed-symbol density 500/1000
PASS  pinned_even_M_threshold_is_only_sufficient  M=1000:gap=2001/4; M=1000000:gap=2000001/4; M=1000000000000:gap=2000000000001/4
arithmetic: Python int and fractions.Fraction only
checks: 24/24
RESULT PASS
```

The `--break force-faster` input printed
`FAIL extremal_word_blocks_any_faster_record_force`, `checks: 23/24`, and
`RESULT FAIL`. I also reran the frozen author driver from its archived bytes.
It printed fourteen PASS rows, zero FAIL rows, `FAILURES: none`, and produced
a byte-identical copy of its frozen JSON. I read these printed artifacts, not
the process exit statuses.

**Named check (b), frozen-statement match — pass.** The frozen map is
\[
 T(x)=\begin{cases}(3x+1)/2,&x\ \text{odd},\\x/2,&x\ \text{even},
 \end{cases}
\]
and the clock is all-anchor order after the intervening even halvings. There
is no \(C\)-clock, fully accelerated Syracuse clock, parity word, or
before/after parity convention in the price calculation. The refutation
uses the exact record display (d), exact integer \(M=1000\) from the frozen
inventory, and the exact “only once” assertion in (f). It does not assume a
different orbit map or fabricate a divergent orbit: the killed surface is
the claimed numerical consequence of display (d), and its algebraic
threshold is wrong independently of whether a divergent orbit exists.

**Named check (c), cited-clause fidelity — pass.** The steward says:
“Clause (f)'s ‘only once’ and the proof's ‘i.e. as soon as’ identify a false
threshold for every even \(M\).” The frozen card actually says:

> “Display (d) forces a mantissa exceeding `M` only once
> `log_2 N >= log_2 B_1 + 2*log_2((M+1)/2)`.”

The frozen proof says:

> “Display (d) forces a mantissa exceeding \(M\) as soon as
> \(2\lceil\sqrt{N/B_1}\rceil-1>M\), i.e. as soon as” the same logarithmic
> threshold.

The quoted clauses, inequality direction, strict word “exceeding,” and
inventory therefore match the report exactly.

**Audit checklist, item by item (applied to the kill):**

- **“Almost all” upgraded to “all”: not applicable.** The decisive witness is
  exact integer parity, not a density upgrade.
- **Induction presupposing termination: not applicable.** No induction is
  used.
- **Probabilistic/averaging heuristic as proof: not applicable.** All
  threshold arithmetic is in integers and `Fraction`.
- **Circular use of a Collatz-equivalent statement: not applicable.** The
  kill audits a conditional display and does not infer termination.
- **Exceptional set dropped: not applicable.** No exceptional-set argument
  supports the kill.
- **2-adic conjugacy misuse: cleared.** The kill uses only the displayed
  real square root and integer ceiling; it does not transport a 2-adic
  statement.
- **Finite verification overclaimed: cleared.** One exact even inventory
  value refutes the universal consequence sentence. The finite Eulerian and
  anchor runs are corroboration, not the carrier of that refutation.
- **Relaxed/averaged convergence substituted: not applicable.**
- **Model-class transport instead of entailment: not applicable.** The
  secondary finding is specifically a missing finite-to-infinite
  construction, not a transported certificate.
- **Infinite-family uniformity from finite instances: cleared.** The parity
  derivation works for every even \(M\); \(M=1000\) is already a named frozen
  input. The steward's fresh-symbol extensions are not used to extrapolate
  an orbit theorem.
- **Consequence sentences as claim surfaces: cleared for the kill.** The
  exact (f) sentence is false as written, and `wiki/nodes/verify.md`
  expressly makes it auditable.
- **Sequence inventory bounds: cleared.** The kill keeps \(N\) integral,
  \(M=1000\), and the \(N+1\) all-anchor window. It does not replace
  \(N+W\), \(W\), or the finite alphabet.
- **Reproducibility notes as claims: finding confirmed.** The archived run
  prints fourteen checks although the evidence index says thirteen, and
  source lines 402/408 use `math.log`/`math.log2` despite the “exact”
  description.
- **Verdict words spelled in full: cleared.** The steward filed
  `refuted-as-stated`.
- **Certified bracket fails loudly: not applicable to the decisive kill.**
  The threshold leg evaluates no logarithm. The steward's separate price
  enclosure is rational and checks its ordering.
- **Harness with no failing input: finding confirmed.** The author check
  `Cp_vertical_family_low_landings_are_few` computes at most `DMAX` hits
  from exactly `DMAX` sampled depths and tests only
  `max_vertical <= DMAX`; it cannot fail even when every sampled depth is
  counted. The kill-audit legs below do have named red inputs.

The neighboring ensemble/deduplication discipline is not applicable; no
statistical claim carries the kill. The evidence-must-test-its-own-clauses
discipline fails exactly at the decorative vertical check and inaccurate
check-count/exactness notes, as the steward reported.

### (c) Weakest steps re-derived

1. **Exact even-\(M\) threshold.** Put \(x=N/B_1\) and \(M=2h\). Since
   \(\lceil\sqrt{x}\rceil\) is integral,
   \[
   2\lceil\sqrt{x}\rceil-1>2h
   \iff \lceil\sqrt{x}\rceil\geq h+1
   \iff \sqrt{x}>h
   \iff x>h^2.
   \]
   The frozen formula instead waits until
   \(x\geq(h+\tfrac12)^2\). For the frozen input \(M=1000\),
   the exact lower square is \(250000\), the advertised square is
   \(1002001/4\), and their gap is \(2001/4\).
   Because \(B_1>1\), the open interval
   \[
   \left(250000B_1,\ \frac{1002001}{4}B_1\right)
   \]
   has length greater than one and contains an integer \(N\). At that \(N\),
   display (d) already forces a record at least \(1001\), strictly before
   (L613-f). This is a direct contradiction to “only once.”
2. **The secondary finite-to-infinite proof gap.** The frozen proof
   constructs only a finite Eulerian word and then infers, from rotations,
   no onset and no rarity for an infinite sequence under a global pair cap.
   A finite rotation is not such a sequence: over a fixed finite alphabet,
   an infinite sequence repeats some adjacent pair infinitely often.
   The conclusions are repairable in limited, explicit forms by surrounding
   a finite block with never-reused symbols and by the sequence
   \(a,b_1,a,b_2,\ldots\) with fresh \(b_i\), but those constructions and a
   precise onset predicate are absent from the frozen proof. The steward
   correctly labels a proof gap rather than a counterexample to the repaired
   conclusions.
3. **Independent surfaces and dependencies.** The frozen driver really
   prints fourteen PASS rows and regenerates its JSON byte-for-byte, but the
   frozen evidence page says thirteen. Its price display really calls binary
   floating `math.log` and `math.log2`, and the vertical check is the
   tautological bounded-sample guard described above. Separately, L29 and
   L379 are tier 1, while L580, L611, and L612 are tier 0; L611 and L612
   also failed earlier in this ordered docket. Thus all three cited evidence
   defects and all three independent part-(e) failures rederive, though none
   is needed for the false threshold.

### (d) Strongest attack and disjoint reproduction

The strongest attempted rescue was to read (L613-f) merely as a convenient
sufficient threshold. On that reading the even-\(M\) formula is true: waiting
until \((h+\tfrac12)^2B_1\) certainly makes the displayed record exceed
\(2h\). But that is not the frozen sentence. The card says “only once,” and
the proof inserts “i.e.” between the exact ceiling inequality and the
logarithmic display. Treating the latter as merely sufficient deletes the
killed necessity/equivalence claim rather than defending it. The
integer-\(N\) objection also fails because the exact counterexample interval
has length \(B_1(2001/4)>1\).

The mandatory structurally disjoint leg is
`harness/l613/kill_audit.py`. It uses the parity equivalence above and parses
only the frozen ledger/report ordering. Unlike the steward witness, it
generates no anchors or exponent words, enumerates no windows, and constructs
no Eulerian or de Bruijn word. Exact rerun:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l613/kill_audit.py \
  --repo .
```

Printed output read:

```text
PASS frozen_card_loaded: pin=837cce4d04f7ea8f7e5a7578a0c5de1de2d27382
PASS map_and_clock_fence: positive shortcut T; all-anchor index; no C/Syracuse clock
PASS killed_card_clause_present: card says only once at the displayed ((M+1)/2)^2 threshold
PASS proof_clause_present: proof repeats the threshold as an i.e./as-soon-as equivalence
PASS even_M_is_in_inventory: even_inventory=(1000, 1000000, 1000000000000)
PASS exact_even_threshold: M=1000, h=500; the record lower bound exceeds M exactly when N/B1>250000
PASS advertised_even_threshold_overstates: actual_square=250000; advertised_square=1002001/4
PASS counterexample_interval_width_gt_one: scaled gap=2001/4; absolute interval width=B1*2001/4>1, so an integer N lies strictly between the thresholds
PASS declared_dependencies: L580, L611, and L612 are declared load-bearing inputs
PASS dependency_contract_failure: L580=('proved', '0', ''), L611=('proved', '0', ''), L612=('proved', '0', ''), L611_failed=True, L612_failed=True
python=3.13.12
arithmetic=exact integers and fractions.Fraction; B1 never evaluated
route=parity threshold plus frozen ledger/report parsing; no orbit, word, Eulerian, or window enumeration
checks=10/10
RESULT PASS
```

The named failing input that repairs the killed clause is:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l613/kill_audit.py \
  --repo . --mutation repair-even-threshold
```

It printed:

```text
FAIL advertised_even_threshold_overstates: actual_square=250000; advertised_square=250000
FAIL counterexample_interval_width_gt_one: scaled gap=0; absolute interval width=B1*0>1, so an integer N lies strictly between the thresholds
checks=8/10
RESULT FAIL
```

A second input,
`--mutation promote-dependencies`, repairs all three tested tier/batch
inputs. It printed:

```text
FAIL dependency_contract_failure: L580=('proved', '1', ''), L611=('proved', '1', ''), L612=('proved', '1', ''), L611_failed=False, L612_failed=False
checks=9/10
RESULT FAIL
```

### (e) Dependency check

The frozen metadata declares exactly
`depends_on: [L29, L379, L580, L611, L612]`. The frozen docket ledger and
the sanctioned live read `git show main.collatz:math/lemmas.md` agree:

```text
L29   proved  tier 1  no standing mark
L379  proved  tier 1  no standing mark
L580  proved  tier 0  no standing mark
L611  proved  tier 0  no standing mark
L612  proved  tier 0  no standing mark
L613  proved  tier 0  no standing mark
```

L29 carries pairwise distinctness and L379 carries the positive-\(T\)
anchor map; both satisfy the external threshold. L580's endpoint bridge is
load-bearing, external to this batch, and tier 0, so it fails. L611 supplies
coefficient-uniform ESS, while L612 supplies normalization, fixed rank,
nondegeneracy transfer, and visit-once assembly; both are load-bearing tier-0
rows, and Samples 1 and 2 confirm that neither earlier row passed this
ordered batch. Thus part (e) fails at all three edges. The live L613 row is
still `proved | 0`; owner-pen motion has not promoted it. The threshold kill
is elementary and independent of these failed edges, so repairing the
dependency contract would not repair the frozen sentence.

### Verdict

**`kill-sound`.** The exact even-\(M\) witness runs, hits the frozen map,
clock, inventory, inequality, and clause, and the steward quotes that clause
faithfully. The false threshold alone sustains the filed
`refuted-as-stated` adjudication; the proof, evidence, and dependency defects
are independent additional grounds. My strongest attack on the kill failed,
so the contract verdict on the kill-as-claim is
**`refutation-failed`**. Conditional on repaired dependency carriers, the
pair counts, diversity and record laws, finite Eulerian sharpness, and
square-root ceiling remain surviving core.

## Sample 4 — L618

### (a) Restatement

PENDING (iteration 69.2).

### (b) Checklist verdicts and named checks

PENDING (iteration 69.2).

### (c) Weakest steps re-derived

PENDING (iteration 69.2).

### (d) Strongest attack and disjoint reproduction

PENDING (iteration 69.2).

### (e) Dependency check

PENDING (iteration 69.2).

### Verdict

PENDING (iteration 69.2).

## Sample 5 — L584

### (a) Restatement

PENDING (iteration 69.2).

### (b) Checklist verdicts and named checks

PENDING (iteration 69.2).

### (c) Weakest steps re-derived

PENDING (iteration 69.2).

### (d) Strongest attack and disjoint reproduction

PENDING (iteration 69.2).

### (e) Dependency check

PENDING (iteration 69.2).

### Verdict

PENDING (iteration 69.2).

## Empirical false-kill rate

PENDING until all five samples have verdicts.
