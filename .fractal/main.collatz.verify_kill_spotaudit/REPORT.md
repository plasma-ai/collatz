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

### Iteration 69.2 isolation re-check

PREPARE re-ran the same controls before the final two samples, and I re-read
their printed values from `tmp/prepare_notes.md`:

1. `git status` printed `nothing to commit, working tree clean` before PLAN
   wrote this iteration's node-local artifacts.  `MERGE_HEAD` printed `NONE`,
   and `git log --merges main.collatz..HEAD --oneline` printed no row.
2. `git merge-base HEAD main.collatz` again printed
   `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, a literal match with the
   first-iteration isolation record.  The sole intervening commit
   `0a700a29` was this node's own outward work; no upstream bytes entered.
3. `git cat-file` confirmed seed pin
   `363fde285d4b853069cfe1c820ea5d7b50278498` still resolves as a commit.
   A fresh `git archive` at that pin extracted, with its tar inventory
   beginning at committed `.fractal/` paths.
4. `fractal radio subs` printed only its header (zero subscriptions), while
   `fractal radio messages --json` printed `0 unread (0 total)` and `[]`.
   No inbox body or feed was consumed.

For Samples 4 and 5, separate path-bounded archives at
`cc80536bce517002b68f5ef7319a0ccdbaa940da` and
`bfee10d38d829b5326df0e757213070aea9bde8d` produced respectively seven and
eight frozen claim files.  The sampled statements were read only from those
extracts.  No merge, subscription, or inbox read occurred during either audit.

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
[... 1 additional PASS line ...]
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
[... 3 additional PASS lines ...]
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

At pin `cc80536b...`, words are the positive-integer exponent words for the
exact odd-step map \(x\mapsto(3x+1)/2^e\).  On the standard
continued-fraction ladder for \(\log_2 3\), write
\[
 s_j=s_{j-1}^{a_j}s_{j-2},\quad
 (|s_j|,E(s_j))=(q_j,p_j),\quad
 \rho_j=\rho(s_j),\quad D_j=2^{p_j}-3^{q_j}.
\]
For
\[
 H_n=\sum_{t=0}^{a_n-1}
 3^{(a_n-1-t)q_{n-1}}2^{tp_{n-1}},\qquad
 A_n=3^{q_{n-2}}H_n,\qquad B_n=2^{a_np_{n-1}},
\]
and every pair of integers \(0\le r<j\), define
\[
 K_{r,r}=0,\qquad K_{r,r+1}=1,\qquad
 K_{r,n}=A_nK_{r,n-1}+B_nK_{r,n-2}.
\]

The frozen statement has four universal clauses.  First,
\[
 \rho_jD_r-\rho_rD_j
 =(-1)^{r+1}2^{p_{r+1}+p_r-2}K_{r,j};
\]
the depth-one case is identified with L337(N2)'s adjacent Wronskian,
the depth-two case with L576's W2S identity, and the proof is
inverse-free.  Second, \(K_{r,j}\) is the weighted matching sum on the path
\(\{r+2,\ldots,j\}\), with unmatched-vertex weights \(A_n\) and
matched-edge weights \(B_n\); expanding the \(H_n\) gives a \(2,3\)-monomial
sum with every coefficient equal to one.  Third,
\[
 \gcd(K_{r,j},D_j)=\gcd(D_r,D_j),
\]
with the non-coprime instance
\(\gcd(K_{4,11},D_{11})=\gcd(D_4,D_{11})=23\) and L372(iii)'s claimed
uniqueness through \(j=16\).  Fourth, for every \(j\ge3\),
\[
 K_{j-3,j}
 =3^{q_{j-2}+q_{j-3}}H_jH_{j-1}+2^{a_jp_{j-1}},
\]
which is odd and prime to \(3\).  No Archimedean smallness is claimed:
at \((r,j)=(11,14)\), the two displayed bit lengths are respectively
\(16{,}609{,}676\) and \(16{,}785{,}897\).

The frozen metadata declares `depends_on: [L337, L375]`, and the proof
expressly imports L337(N2) as the adjacent Wronskian used in the determinant
argument.  The steward's kill is a whole-row verification-contract kill:
at its verdict ledger L337 was proved only at tier 0, so part (e) failed.
The separate L372 sentence was also absent from `depends_on`.  The steward
did not claim that any displayed identity was mathematically false.

### (b) Checklist verdicts and named checks

**Named check (a), refuting witness runs — pass.** I copied the steward's
verifier from the committed claim-local report home.  The committed and local
Git blob ids both printed
`e39cccb16e915f1ef30da29d44572bdf71975781`.  After reading the script, I ran:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l618/steward_witness/main.py \
  --repo-root . \
  --out-dir .fractal/main.collatz.verify_kill_spotaudit/tmp/execute/l618/steward_run
```

The printed artifact contained eighteen earlier exact-mathematical PASS lines,
then:

```text
[... 18 earlier exact-mathematical PASS lines ...]
PASS  Surface attack exhibits tier-0 load-bearing L337(N2): L337=proved|0; depends=depends_on: [L337, L375]
PASS  Surface attack exhibits depends_on omission for statement-used L372: L372=proved|1; depends=depends_on: [L337, L375]
PASS  Surface attack confirms L375 is tier 2 and unstaled ledger has no marker: L375=proved|2
SURFACE ATTACK EXHIBITED: L337(N2) is load-bearing at live tier 0; the statement also consumes L372(iii) while depends_on omits L372.
PASS  Leg F frozen author evidence exits 0 and prints ALL 16 CHECKS PASSED: returncode=0
PASS  Leg F regenerated report is byte-identical to committed output: sha256=d921fb8a517d1ee772c5aafa764c606716d59e928d400d7b135cdf5203d6d029; python=3.13.12
ALL INDEPENDENT L618 LEGS PASS
```

Thus the actual witness runs and prints the claimed contract contradiction;
the result was read from `tmp/execute/l618/steward_stdout.txt`, not inferred
from its exit status.

**Named check (b), frozen-statement match — pass.** The frozen quantifier is
every finite ladder pair \(0\le r<j\), under exact
\((3x+1)/2^e\) odd steps.  There is no shortcut-\(T\), \(C\), fully
accelerated Syracuse, or parity-before/after clock to reinterpret.  The kill
does not attack a different recurrence or a universal-coprimality strawman.
It audits the proof and dependency metadata attached to exactly this frozen
four-clause package.  Although the same recurrence makes a short
self-contained Wronskian repair possible, that repair is not the frozen
proof's declared dependency surface.

**Named check (c), cited-clause fidelity — pass.** The steward characterizes
the defect as follows:

> “The frozen proof nevertheless imports L337(N2) as its load-bearing
> adjacent Wronskian while the sanctioned live ledger places L337 at tier 0.”

The frozen proof actually says:

> “Imports: L337(N2) (tier 0 claim; ... ) — the adjacent Wronskian”

and, in the determinant proof,

> “The adjacent Wronskian at level \(r+1\) — L337(N2)'s claim statement ... —
> is” the displayed closed form.

The frozen card separately says both
`depends_on: [L337, L375]` and that the exception is governed by
“L372(iii) Theorem CG's uniqueness.”  The report therefore quotes and
characterizes both frozen clauses faithfully.

**Audit checklist, item by item (applied to the kill):**

- **“Almost all” upgraded to “all”: not applicable.** The decisive join is
  one explicit proof import against one ledger row.
- **Induction presupposing termination: not applicable.** The kill uses no
  orbit induction.
- **Probabilistic/averaging heuristic as proof: not applicable.** Its
  predicates are committed-byte and integer-tier predicates.
- **Circular use of a Collatz-equivalent statement: not applicable.** Part
  (e), not Collatz convergence, carries the contradiction.
- **Exceptional set dropped: not applicable.** The \((4,11,23)\) exception is
  retained, and no density argument carries the kill.
- **2-adic conjugacy misuse: not applicable.** No shift-to-integer transport
  occurs.
- **Finite verification overclaimed: cleared.** The witness's 91-pair sweep
  corroborates the identities, but the kill is the universal report-contract
  rule applied to an explicit premise, not an extrapolation from those pairs.
- **Relaxed/averaged convergence substituted: not applicable.**
- **Model-class transport instead of entailment: not applicable.** The tier
  field is read literally.
- **Infinite-family uniformity from finite instances: cleared.** No finite
  calculation is used to infer L337's tier or the existence of its import.
- **Consequence sentences as claim surfaces: cleared.** The L372 uniqueness
  consequence is correctly treated as a substantive statement use; the
  independent L337 part-(e) failure already suffices.
- **Sequence inventory bounds: cleared.** The frozen inventory is precisely
  the standard ladder and all finite pairs \(0\le r<j\).
- **Reproducibility notes as claims: cleared for the kill.** The copied
  witness bound to the pin, printed the exact tiers, and reproduced the frozen
  author output digest.
- **Verdict words spelled in full: cleared.** The steward filed
  `refuted-as-stated`.
- **Certified bracket fails loudly: not applicable.** No numerical enclosure
  carries the kill.
- **Harness with no failing input: cleared.** Promoting the tested L337 row to
  tier 1 or removing the explicit import makes the disjoint leg print
  `RESULT FAIL`.

The neighboring merged-orbit discipline is not applicable.  The
evidence-tests-its-own-clauses discipline is met by the two named red inputs
below.

### (c) Weakest steps re-derived

1. **Why L337(N2) is load-bearing in the frozen proof.**  Iterating
   \(v_n=A_nv_{n-1}+B_nv_{n-2}\), with
   \(v_n=(\rho_n,D_n)\), gives
   \(v_j=K_{r,j}v_{r+1}+L_{r,j}v_r\).  Hence
   \[
   \det(v_j,v_r)=K_{r,j}\det(v_{r+1},v_r).
   \]
   The frozen proof obtains the claimed power of two by inserting the next
   displayed formula, which it expressly calls “L337(N2)'s claim
   statement.”  Without that plank, its written argument has not supplied
   the closed form needed for clause (i).
2. **The exact ledger join.**  In the steward's pinned verdict ledger,
   L337 is `proved | 0`, L372 is `proved | 1`, and L375 is
   `proved | 2`; there is no stale marker.  The verify contract requires
   every consumed premise to stand at tier at least 1.  Thus the explicit
   L337(N2) use fails part (e), independently of whether N2 is in fact true.
3. **The strongest self-containment rescue does not alter the frozen
   surface.**  From \(W_r=\det(v_{r+1},v_r)\), the same recurrence gives
   \(W_r=-B_{r+1}W_{r-1}\), while the definitions give
   \(v_0=(1,-1)\), \(v_1=(1,1)\), and \(W_0=-2\).  Induction then proves
   \[
   W_r=(-1)^{r+1}2^{p_{r+1}+p_r-2}.
   \]
   This is a valid repair shape and explains why the mathematical identity
   survived.  It is not written as the source of the frozen proof's
   Wronskian; the frozen proof instead cites L337(N2).  A proof that could be
   repaired is still a proof whose declared load-bearing tier-0 premise fails
   the commissioned contract.  Separately, the card uses L372(iii) while
   omitting L372 from the metadata.

### (d) Strongest attack and disjoint reproduction

The strongest attack was precisely the self-containment rescue above: perhaps
the recurrence and base data make the L337 label mere lineage.  It fails
against the frozen wording and metadata.  The proof calls N2 an import and
“claim statement,” uses it at the determinant's decisive equality, and
declares L337 in `depends_on`.  Treating the missing induction as already
present would audit a repaired proof rather than the frozen one.

The mandatory structurally disjoint leg is
`harness/l618/kill_audit.py`.  The steward reconstructs continued fractions,
large \(\rho\)-values, matching expansions, bit counts, and gcds before its
surface test.  This leg evaluates none of those objects; it independently
joins the frozen card/proof, the report's exact verdict-time ledger commit,
and the committed steward characterization.  Exact rerun:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l618/kill_audit.py \
  --repo .
```

Printed output read:

```text
PASS frozen_card_and_pin: pin=cc80536bce517002b68f5ef7319a0ccdbaa940da
PASS map_and_clock_fence: exact odd-step map; finite ladder-pair quantifier; no T-clock swap
PASS frozen_proof_imports_l337_n2: adjacent Wronskian is introduced as L337(N2)'s claim statement
PASS verdict_ledger_tiers: L337=('proved', '0'); L372=('proved', '1'); L375=('proved', '2')
PASS dependency_contract_failure: explicit_import=1; L337_tier=0
PASS l372_statement_use_omitted_from_frontmatter: statement_use=1; depends_on: [L337, L375]
PASS steward_characterization_matches: report names the same import, tier, and omitted-dependency line
python=3.13.12
route=three-commit textual join; no continued fractions, rho, continuants, matchings, bit counts, or gcd computation
checks=7/7
RESULT PASS
```

The named failing input
`--mutation promote-l337` changes the exact premise that carries part (e).
It printed:

```text
FAIL verdict_ledger_tiers: L337=('proved', '1'); L372=('proved', '1'); L375=('proved', '2')
FAIL dependency_contract_failure: explicit_import=1; L337_tier=1
checks=5/7
RESULT FAIL
```

The separate `--mutation remove-import` input printed
`FAIL frozen_proof_imports_l337_n2`,
`FAIL dependency_contract_failure`, `checks=5/7`, and `RESULT FAIL`.
These are the inputs that would make the dependency-kill leg fail.

### (e) Dependency check

The steward's verdict-time ledger was the committed
`60088d0498436095d52b8cc1d1f74a6635444441:math/lemmas.md`, whose reproduced
SHA-256 is
`54497dcbf8a3a1ab11e4c1004d61146e45d61530891d9369ad312280330340c9`.
The sanctioned current read is `git show main.collatz:math/lemmas.md`.

```text
row    verdict-time standing   current standing
L337   proved, tier 0          proved, tier 0
L372   proved, tier 1          proved, tier 1
L375   proved, tier 2          proved, tier 2
L576   open, no tier           open, no tier
L618   proved, tier 0          proved, tier 0
```

No listed row has a stale mark.  L375 supplies the coprimality cancellation
and clears part (e).  L337 supplies the recurrence context and, decisively,
the imported N2 Wronskian, so it fails.  L372's uniqueness statement would
clear at tier 1, but the frozen metadata fails to declare it.  L576 is only
the identification target for the depth-two specialization, not a premise.

The current L618 row is an owner-pen repair: its ledger text makes the
Wronskian and divisor law self-contained and names L372/L375 rather than
depending on L337.  It remains `proved | 0`.  That live repair is exactly the
kind of repair the frozen defect called for; it does not retroactively change
the pin audited here.

### Verdict

**`kill-sound`.** The byte-faithful witness runs, the exact frozen proof
imports the exact tier-0 row the steward names, and the report quotes both
dependency clauses faithfully.  The identities themselves survive, but that
does not satisfy the mandatory proof-dependency contract.  My strongest
attack on the kill failed, so the contract verdict on the kill-as-claim is
**`refutation-failed`**.

## Sample 5 — L584

### (a) Restatement

At pin `bfee10d3...`, the map is the positive shortcut map
\[
 T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even},\end{cases}
\]
and the parity word records parity **before** each step.  Put
\(\alpha=\log_2 3\), \(\beta=1/\alpha\),
\[
 W(n)=\lfloor(n+1)\beta\rfloor-\lfloor n\beta\rfloor,
\quad
 W_\gamma(n)=\lfloor(n+1)\beta+\gamma\rfloor
              -\lfloor n\beta+\gamma\rfloor.
\]
At every supercritical convergent rung \(h/q<\alpha\), let \(h'/q'\)
and \(h''/q''\) be the next two convergents, let \(C\) be the aligned
length-\(h\) mid-cell word, and define the rotation constants \(c_w\),
\(c_{\max}\), and
\[
 D=3^q-2^h,\qquad N=h+h'-2,\qquad
 \Lambda=N+h''+h'-1.
\]
The frozen card says every clause applies to every supercritical rung,
certified or not.

Lemma P asserts the fixed-phase identities
\(W(0)=0\ne C(0)=1\), agreement on \(1\le n\le N\), and disagreement at
\(n=N+1\).  It also asserts four universal all-phase minimum-Hamming endpoint
values: \(1,2\) at lengths \(N+1,N+2\) for the prefix and \(0,1\) at
lengths \(N,N+1\) for the shifted word.  Lemma D+ asserts, at every rung,
\[
 \frac{\ln2}{2}\frac{2^h}{q'}<D<\frac{2^h}{q'}.
\]

For \(h'\ge8\), Theorem C defines
\[
 M=q'(2^{h'-2}-2q),\qquad
 B_{\rm safe}=\lfloor\log_2(M-1)\rfloor
\]
and asserts \(M>1\), \(B_{\rm safe}\ge h'-2\), and
\(D2^B+c_{\max}<2^N\) for every integer
\(0\le B\le B_{\rm safe}\).  By L261 Theorem A, no positive integral
\(T\)-orbit window entering below that scale realizes
\(W(1),\ldots,W(N)\); every fixed value scale is served by some rung, and
the older R-a sufficient-rung condition is said to dissolve.

Theorem U quantifies every \(\gamma\in[0,1)\): a positive integral orbit
window of length \(\Lambda\), whose parity word is a factor of \(W_\gamma\)
and whose every value is at most \(2^B\) with
\(B\le B_{\rm safe}\), cannot exist.  Its entering-value version assumes
\[
 3\cdot2^b+\Lambda+1\le M-1,
\]
with the displayed sufficient one-bit corollaries; its occurrence input is
the Sturmian recurrence function.  R-b is said to dissolve in this
values form.  The frozen quantitative gloss then says that the intercept
price is a window longer by the factor \(\Lambda/N\), but displays
“windows \(312/2672/126792\) letters against
\(83/568/25780\).”

Corollary U-prime quantifies every defect count \(d\): a length
\(L\ge(d+1)\Lambda\) word within Hamming distance \(d\) of a mechanical
factor, with every value in the same safe range, is impossible.  The card
also asserts the exact formula
\(\Lambda=(2+a_{k+2})h'+2h-3\), gives only measured—not proved—ratios at
five rungs, and concludes a scale-dependent lower frequency of deviations.
It expressly does not bound a deviation's cost, control band-wide
excursions, compose an excursion count, or prove L528.  The tail-level
sentence is attributed to L362; the claimed new content is the finite-window,
values-form exclusion.  A band-narrow door consequence invokes L320(c).
The \(+1\) sign enters only through L261's positive affine floor; the twin,
ghost, almost-all, and finite-completion overclaims are expressly fenced.
Finally, the machine-cap paragraph reports finite exact sweeps at seven
rungs and several bounded occurrence/value checks.

The steward's decisive kill is narrower than this surviving core.  It says
the displayed \(\Lambda/N\) consequence is arithmetically false in the pinned
card: each displayed numerator is \(\Lambda+N\), not \(\Lambda\).
Independently, each displayed baseline is \(N+1\), not \(N\).  The steward
separately identifies an unproved universal all-phase translation and the
tier-0 L320(c) consequence.  It expressly preserves the fixed-phase plateau,
D+, C, the recurrence core of U, the carry bound, and U-prime.

### (b) Checklist verdicts and named checks

**Named check (a), refuting witness runs — pass.** I copied the complete
lot-2 witness directory from the exact committed steward tree.  For the
refutation carrier `leg_c_values.py`, the committed and local Git blob ids
both printed
`c804940fbac596af7d5ef268920720787f1141bd`.  After reading it, I ran:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l584/steward_witness/leg_c_values.py \
  --root . --max-factor-h 84 --scan-limit 30000 \
  --carry-length 24 --max-reverse-h 1054
```

The printed artifact contained nine earlier PASS lines, then:

```text
[... 9 earlier complete-language/carry/reverse-residue PASS lines ...]
PASS REFUTATION WITNESS (19,12): N=82, Lambda=230, but statement reports window=312=Lambda+N; M-form sufficient ceiling=66
PASS REFUTATION WITNESS (84,53): N=567, Lambda=2105, but statement reports window=2672=Lambda+N; M-form sufficient ceiling=489
PASS REFUTATION WITNESS (1054,665): N=25779, Lambda=101013, but statement reports window=126792=Lambda+N; M-form sufficient ceiling=24737
PASS failing input named: replacing Lambda by N=9 admits the avoiding factor 000100010100010100
ALL PASS: complete-factor, carry, reverse-residue, and statement-arithmetic attacks; the Lambda/window numerical clause is refuted
```

The witness therefore runs and prints all three claimed contradictions;
I read `tmp/execute/l584/steward_leg_c_stdout.txt`, not its status code.

**Named check (b), frozen-statement match and surviving-core scope — pass.**
The frozen map is shortcut \(T\), not the one-step \(C\) map or accelerated
Syracuse map, and its clock records parity before each step.  The witness
uses only the card's exact definitions of \(N,\Lambda\) and the three
literal examples.  More importantly, it attacks the pinned quantitative
consequence, not Theorem U's repaired recurrence core: the steward report
says the central per-rung exclusion survived and closes its verdict by
listing the fixed-phase plateau, D+, C, U, carry, and U-prime survivors.
The live row has since repaired precisely this scope.  There is no
wrong-target substitution.

**Named check (c), cited-clause fidelity — pass.** The steward says:

> “The sentence says the length price is the factor \(\Lambda/N\) ... but
> every displayed numerator is \(\Lambda+N\).”

The frozen card actually defines

> “\(N=h+h'-2;\ \Lambda=N+h''+h'-1\)”

and later says:

> “Measured price of the intercept quantifier: ... a window longer by the
> factor \(\Lambda/N\) ... windows 312 / 2672 / 126792 letters against
> 83 / 568 / 25780.”

Direct substitution gives exactly the report's three rows.  The report's
characterization, the integers, and the target clause therefore match.

**Audit checklist, item by item (applied to the kill):**

- **“Almost all” upgraded to “all”: not applicable.** The decisive
  contradiction is finite exact arithmetic.
- **Induction presupposing termination: not applicable.** No orbit
  termination is used.
- **Probabilistic/averaging heuristic as proof: not applicable.** No random
  orbit statistic carries the kill.
- **Circular use of a Collatz-equivalent statement: not applicable.** The
  inconsistency is internal to the displayed definitions and examples.
- **Exceptional set dropped: not applicable.** No density or exceptional-set
  inference occurs.
- **2-adic conjugacy misuse: cleared.** The witness's reverse-residue work is
  corroborative; direct integer substitution alone carries the kill.
- **Finite verification overclaimed: cleared for the decisive kill.** One
  named frozen example is enough to refute its own numerical consequence.
  The report's secondary universal all-phase proof-gap finding is not needed
  here.
- **Relaxed/averaged convergence substituted: not applicable.**
- **Model-class transport instead of entailment: not applicable.** The map
  and positive-sign fence are preserved.
- **Infinite-family uniformity from finite instances: cleared for the
  decisive kill.** The audit does not extrapolate the three examples; it
  refutes the literal three-example display.  The steward separately flags
  the all-rung phase-minimum overreach.
- **Consequence sentences as claim surfaces: cleared.** The killed
  \(\Lambda/N\) price sentence is exactly such a surface.
- **Sequence inventory bounds: cleared.** The three rungs, their successors,
  and all six displayed integers are explicit.
- **Reproducibility notes as claims: cleared for the kill.** The exact
  committed blob reran and printed the three witnesses.
- **Verdict words spelled in full: cleared.** The steward filed
  `refuted-as-stated`.
- **Certified bracket fails loudly: not applicable.** The decisive route
  evaluates no logarithmic or Decimal bracket.
- **Harness with no failing input: cleared.** Repairing the displayed windows
  to \(\Lambda\) makes the disjoint leg print `RESULT FAIL`.

Merged-orbit deduplication is not applicable.  The evidence-must-test-its-own
clauses discipline is material only to the steward's secondary occurrence-leg
coverage finding; the exact display kill is independently watched by the red
input below.

### (c) Weakest steps re-derived

1. **Exact substitution.**  At the three displayed rungs, the successive
   numerator data and the frozen definitions give
   \[
   \begin{array}{c|r|r|r}
   (h,q)&N=h+h'-2&\Lambda=N+h''+h'-1&
   \text{displayed window}\\ \hline
   (19,12)&82&230&312\\
   (84,53)&567&2105&2672\\
   (1054,665)&25779&101013&126792.
   \end{array}
   \]
   In every row, `displayed window = Lambda + N`, not `Lambda`.
   The displayed comparison lengths are \(83,568,25780=N+1\), not \(N\).
2. **Why an occurrence-start convention does not rescue the sentence.**
   The frozen author probe can naturally scan for a target *starting* by a
   horizon and then allocate another \(N\) letters for the target.  That
   explains the \(\Lambda+N\) numerators.  But the frozen theorem and gloss
   quantify a containing window of length \(\Lambda\) and call the displayed
   ratio \(\Lambda/N\).  Reading the numbers as a start-horizon computation
   changes the claim surface; it does not make the stated window ratio true.
3. **The narrower core is logically separate.**  The classical recurrence
   formula used in the report gives a containment length
   \(R_\beta(N)=N-1+h''+h'=\Lambda\).  Thus the corrected numerators are
   \(230,2105,101013\); no extra \(N\) is required.  This correction
   strengthens rather than refutes Theorem U's recurrence core.  The exact
   arithmetic therefore kills only the erroneous measured-price consequence,
   exactly as the steward says.

### (d) Strongest attack and disjoint reproduction

The strongest attack was the alternative-convention rescue: interpret
\(312,2672,126792\) as the amount of author-harness tape needed to find a
start and then include the \(N\)-letter target.  The arithmetic supports that
explanation, since each number is \(\Lambda+N\).  It does not support the
frozen prose, which calls them window lengths in a \(\Lambda/N\) price
comparison.  The discrepancy is not rounding, indexing by one, or a
map/clock choice.

The mandatory structurally disjoint leg is
`harness/l584/kill_audit.py`.  Unlike the steward carrier, it generates no
mechanical word, enumerates no factor language, audits no affine carry, and
solves no parity residue.  It performs only exact integer substitution into
the two frozen definitions and compares the committed report's scope.  Exact
rerun:

```sh
.fractal/main.collatz.verify_kill_spotaudit/tmp/venv/bin/python \
  .fractal/main.collatz.verify_kill_spotaudit/harness/l584/kill_audit.py \
  --repo .
```

Printed output read:

```text
PASS frozen_card_and_pin: pin=bfee10d38d829b5326df0e757213070aea9bde8d
PASS map_and_clock_fence: positive shortcut T; parity recorded before each step
PASS definition_and_display_clauses_present: N, Lambda, Lambda/N, and all 6 displayed integers found
PASS exact_definition_substitution: N=(82, 567, 25779); Lambda=(230, 2105, 101013)
PASS displayed_windows_are_lambda_plus_n: displayed=(312, 2672, 126792); Lambda+N=(312, 2672, 126792)
PASS displayed_windows_are_not_lambda: displayed=(312, 2672, 126792); Lambda=(230, 2105, 101013)
PASS displayed_baselines_are_n_plus_one: displayed_baselines=(83, 568, 25780); N+1=(83, 568, 25780); N=(82, 567, 25779)
PASS steward_clause_characterization_matches: report names the exact Lambda+N versus Lambda contradiction
PASS surviving_core_is_scoped_out: report preserves the narrower core and kills the pinned display
ROW (19,12) N=82 Lambda=230 displayed_window=312 displayed_baseline=83
ROW (84,53) N=567 Lambda=2105 displayed_window=2672 displayed_baseline=568
ROW (1054,665) N=25779 Lambda=101013 displayed_window=126792 displayed_baseline=25780
python=3.13.12
arithmetic=exact integers; route=definition substitution only; no words, factors, carries, parity residues, or floating point
checks=9/9
RESULT PASS
```

The named failing input `--mutation repair-windows` replaces the numerators
by \(\Lambda\) and the baselines by \(N\).  It printed:

```text
FAIL displayed_windows_are_lambda_plus_n: displayed=(230, 2105, 101013); Lambda+N=(312, 2672, 126792)
FAIL displayed_windows_are_not_lambda: displayed=(230, 2105, 101013); Lambda=(230, 2105, 101013)
FAIL displayed_baselines_are_n_plus_one: displayed_baselines=(82, 567, 25779); N+1=(83, 568, 25780); N=(82, 567, 25779)
checks=6/9
RESULT FAIL
```

The separate `--mutation swap-clock` input prints
`FAIL map_and_clock_fence`, `checks=8/9`, and `RESULT FAIL`.  These inputs
name exactly what would make each watched leg fail.

### (e) Dependency check

The steward's verdict-time ledger was
`409cdd536f2e4fb1105a7bfa19ef411c499330e0:math/lemmas.md`; its reproduced
SHA-256 is
`18838739d54298b1d8715a7e8599713a1aa459623fe99afa64b898fe91ca38ed`.
The sanctioned current read is `git show main.collatz:math/lemmas.md`.
The two reads agree on every row relevant here:

```text
L261  proved  tier 2  no stale mark
L320  proved  tier 0  no stale mark
L346  proved  tier 0  no stale mark
L362  proved  tier 1  no stale mark
L363  proved  tier 1  no stale mark
L441  proved  tier 1  no stale mark
L584  proved  tier 0  no stale mark
```

The frozen metadata declares L261, L363, L441, and L362.  L261 carries the
positive cell exclusion, L363 the rotation-constant bound, and all four
declared rows clear part (e).  The card's L346 occurrence wording admits the
steward's filed dual reading: either the classical recurrence theorem is
fully restated and L346 is identification only, or L346 is an omitted
tier-0 premise.  The band-narrow consequence unambiguously consumes
tier-0 L320(c), also omitted from `depends_on`, so that secondary whole-row
ground fails part (e).

The exact window-display refutation consumes none of those theorems; it is
direct substitution into the frozen card.  The current L584 row remains
`proved | 0` but now scopes the all-phase endpoints to the seven swept rungs,
prints the corrected windows \(230/2105/101013\), and labels the
least-serving relation as measured rather than derived.  Those owner-pen
repairs preserve the core and confirm the killed clause's exact scope; they
do not alter the historical pin.

### Verdict

**`kill-sound`.** The byte-faithful witness runs, all three exact substitutions
independently reproduce, the frozen map and parity clock match, the cited
sentence says exactly what the steward says it says, and the narrower core is
explicitly preserved.  My strongest attack on the kill failed, so the
contract verdict on the kill-as-claim is **`refutation-failed`**.

## Empirical false-kill rate

All five sampled kills are `kill-sound`.  The empirical false-kill rate is
therefore **0/5** (zero unsound kills among five fixed samples).  Because no
kill is unsound, no row reversion or follow-on sampling recommendation is
triggered.
