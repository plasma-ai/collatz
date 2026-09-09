---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/verify/report
desc: |
  The retained lot-4 record of the pooled fresh-context verification of
  this lead at pin bfee10d3: restatement, checklist, weakest steps,
  strongest attack, dependency check and the lot-level verdict
  (refuted-as-stated, with the per-result survivals) reproduced verbatim
  from the report at commit 50226448, with source, shared-section
  pointers, historical-path note and attribution exactly as the report
  records it. Tier-0 lead material; no tier movement.
tags: []
sources: []
created: 2026-09-09T05:26:58Z
updated: 2026-09-09T05:26:58Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/evidence/verify/report

Retained lot 4 of the four-lot pooled fresh-context verification report
of the verify vehicle `main.collatz.g2p.verify_g2p_pool3` — the report
the lead page's verification and repair record cites. The subject is a
tier-0 lead, not a claim row, and the report moves no tier. The lot's
own sections — restatement, checklist, weakest steps, strongest attack,
dependency check, verdict — are reproduced below verbatim; nothing in
them has been edited. The in-place repairs the lead page records answer
this lot's three defects.

**Source.** Commit `50226448d37e831c855005480698a6a1ca3bf7a4` (subject line
"main.collatz.g2p.verify_g2p_pool3: iteration 46.4 (lot 4 verification filed
with baseline and two independent legs; all four lots complete)", 2026-07-30),
file `REPORT.md` at the root of the `main.collatz.g2p.verify_g2p_pool3` node
estate under the runtime root `.fractal/`, where it was a tracked runtime
record. Commit `c38df5acb4c6030d2f47bd8c6b657f8bbabbbcb2` (2026-09-04) removed
those records from the tree and ignored the path, and the report never had a
home in the corpus proper (theory, research, library), which is why it is
filed here. The original is 1291 lines, SHA-256
`d92ff49d51e31ab0b8a6d55fe1ec37f6182e3f25671105fbd40be97388d69cb6`. Its exact
bytes are preserved as the archive
`evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md.gz` beside the
readable copy `evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md`,
which differs from it by one disclosed bracket substitution; both sit under
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification home, the first lot's claim, whose index records the provenance
and that substitution]]. The substitution touches only the shared
Independence and Harness index sections. The lot sections below are
byte-identical to lines 1037–1291 of the original and of the readable copy.

**Shared sections.** The report's subject block (pinned commit, verification
order, per-lot frozen read sets), its `## Independence` section (lines
54–119: committed base with no merge, invariant merge-base at the pin,
`git archive` extraction with every target blob matched, no subscriptions,
empty inbox) and its `## Harness index` (lines 120–310: every preserved leg
with its rerun command and printed result) are shared by all four lots and
apply to this lot. They are retained in the preserved original and are not
repeated here. Harness items 12–14 are this lot's baseline and two
independent legs; they were not adopted into this tree and exist only in the
node estate at commit 50226448.

**Frozen subject.** Pin `bfee10d38d829b5326df0e757213070aea9bde8d`;
verification order L571, L584, L581, then the `rung_transfer_break` lead.
The Independence section records that the five frozen files (page,
evidence index, `main.py`, `adversarial.py`, `window_census.py`) all
matched their Git blobs at the pin.
Frozen pages and code read for this lot, quoted verbatim from the subject
block:

- `math/g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break/_index.md`
- `math/g2_divergence/L568_coset_minimum_reduction/leads/rung_transfer_break/evidence/`
  (the index and all three Python legs)
- `math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index.md`
- `math/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/convention_ledger.json`

**Historical paths.** Paths inside the report are kept verbatim and refer to
the tree at the pinned commit, not to the present layout: `math/<area>/…` is
now `collatz/theory/<area>/…` for claim rows and `collatz/research/…` for
leads; `harness/…` and `tmp/execute/…` name files of the node estate at
commit 50226448; `main.collatz.g2p:math/lemmas.md` is the parent branch's
ledger as read at filing time. No path has been repointed, so the audited
subject is unchanged.

**Attribution, as the report records it.** The report identifies the
reviewer only as the verification vehicle and branch
`main.collatz.g2p.verify_g2p_pool3`; its prose is first person and names no
person, model, or seat beyond that node name. It names no grader and contains
no grading section. Nothing is added here.

**Verdict of this lot.** Lot-level **refuted-as-stated**, with twelve of
the fourteen asserted results surviving and the exact defects named per
result, as the verdict section below states. No tier is involved.

## Lot 4 (rung_transfer_break) sections, verbatim (lines 1037–1291 of the original)

## Lot 4 (rung_transfer_break) — restatement

This is a tier-0 **lead**, not a claim row. It studies only the \(b=0\),
\(\langle2\rangle\)-side, anchored window \(0\le t<200000\) on the nine
listed conductor rungs, in both signs and both doubling/halving readings. It
does not bound a windowed minimum, prove repulsion, imply divergence, cover a
3-prime class, identify a consumer's window anchor, or make an asymptotic
claim. Its wall is against one cocycle-repulsion *opener*, not the
`windowed_minimum_bound` door.

For consecutive conductors \(D_p,D\), it defines

\[
y_t=[\sigma2^tD_p^{-1}]_D,\quad
s_t=(y_tD_p-\sigma2^t)/D,\quad
r_t=[s_t]_{D_p},\quad s_t=r_t+\lambda_tD_p,
\]

and \(u=t\bmod\operatorname{ord}_{D_p}(2)\). A head is odd \(y\) with
\(2y<D\). In my own words, the asserted-result inventory is:

1. **AR-1 (LIFT):** reducing \(t\) to \(u\) loses \(\lambda\); at
   \(D_p=5,D=13,\sigma=1,t=9\), the proposed inequality is the false
   \(5\ge11\).
2. **AR-2 (COLL):** the same \((u,r)=(1,1)\) has \(y=3\) at \(t=1\) and
   \(y=1\) at \(t=9\); \((u,r)\) alone cannot reconstruct the representative.
3. **AR-3 (CHAIN):** at \(\sigma=-1,t=0\), current head \(y=5\) carries to
   the even value \(s=2\), so all-head compatibility fails.
4. **AR-4 (VAC):** \(D<2^{149}\) on this spine, making the direct
   \(t=199999\) lower formula nonpositive and therefore transport-free.
5. **AR-5 (CIRC-1):** the exact lift identity, its
   \(|D_py-Dr|<DD_p\) remainder, the cocycle
   \(\lambda_{t+1}=2\lambda_t+p_t-q_t\), and its pinned partial sum all hold.
6. **AR-6 (CIRC-2):** the proposed winding defect is algebraically just a
   rewrite of \(D_py_t-Dr_t-\sigma2^u\). The page then says a winding
   hypothesis “of that shape cannot be a hypothesis” in a proof of the
   bound.
7. **AR-7:** two consecutive deep pairs have zero previous-window
   memberships in all four sign combinations.
8. **AR-8:** where the deep census has hits, membership forces one shift:
   \(1686\), \(1001113\), and
   \(1146192361748037144726\), with hit totals
   \(200000,199973,199916\) and miss prefixes \(0,27,84\).
9. **AR-9:** at the two anchor-perfect pairs the minimizer really transports
   with shifts \(-27,-84\), but the four signed lift bit lengths are
   \(-63843,+71674,-108069,+159673\).
10. **AR-10:** every \(2^t<D\) carry is canonical, which yields the stated
    unconditional guarded lower bounds. The four sweepable sign-pairs have
    coset minima \(1/1,1/1,11/1,13/73\); the \(24775905\) minus bound
    exceeds the anchored \(19344295\).
11. **AR-11:** the finite scalar substitution holds in all 14 signed cells,
    although the membership interface that might prove it is dead at two
    pairs; it is data, not a theorem schema.
12. **AR-12:** dominance is weaker than membership and matches these 14
    guarded cells, but reaches no unguarded anchored minimum.
13. **AR-13:** at \(D=1738366812781\), \(-1=2^{18107527734}\), so the full
    sign cosets agree while the anchored minima \(10214057\) and \(19344295\)
    differ. The same paragraph additionally asserts that, at every pair and
    sign, the first nonzero lift lies within \(1\) of
    \(\log_2(DD_p)\), and describes the surviving transfer statements as
    sign-blind scaffolding.
14. **AR-14:** the LIFT refutation persists on the alternate ladder at
    \(t=370,820\); all 118/117 minimizing offsets across 12 \(u\)-classes
    retain the verdict, and the two deepest relevant cells each have one
    anchored minimizer.

## Lot 4 (rung_transfer_break) — checklist

1. **“Almost all” upgraded to “all”: not applicable.** Every finite census is
   explicitly exhaustive on its stated window; no measure statement occurs.
2. **Termination-presupposing induction: not applicable.** The recurrences
   have fixed finite lengths or are algebraic identities.
3. **Probability/averaging as proof: not applicable.** No probabilistic
   premise occurs.
4. **Circular use of Collatz-equivalent content: no Collatz-equivalent premise,
   but a local circularity label is overstated.** CIRC-2 identifies an
   equivalent local lower-bound obligation; it does not prove that such an
   equivalent lemma can never be independently established.
5. **Exceptional sets dropped: not applicable.** There is no density or
   exceptional-set argument.
6. **2-adic conjugacy misuse: not found.** The full-coset/anchored-window
   distinction is stated correctly, and the two anchored minima were
   recomputed separately.
7. **Finite verification overreach: found in one quantitative clause.** The
   \(200000\)-offset scope is loud, but the universally worded
   onset-within-one assertion is false already on two enumerated spine cells.
   No asymptotic conclusion is otherwise drawn.
8. **Relaxed/averaged dynamics substituted for the orbit: not applicable.**
   The lead concerns exact modular objects and disclaims an orbit conclusion.
9. **Model-class transport instead of entailment: not found in the surviving
   arithmetic.** It distinguishes full-coset sign transport from anchored
   window transport. The separate “scaffolding” judgment is interpretive, not
   an entailment to Collatz.
10. **Infinite-family uniformity from finite instances: partially found.**
    CIRC-1/CIRC-2 are genuinely universal because their formulas derive
    algebraically. The onset sentence says “every pair” only on the finite
    nine-rung spine, but is false even there; nothing is claimed at deeper
    rungs.
11. **Consequence sentences: found.** “Therefore ... cannot be a hypothesis”
    is stronger than the identity proves. The identity shows equivalence/no
    reduction, not logical impossibility of an independently proved lemma.
12. **Sequence inventory bounds: passed.** All census claims name the spine,
    signs, orientation, \(b=0\), and \(0\le t<200000\). The lead explicitly
    excludes other anchors, primes, and asymptotics.
13. **Reproducibility notes: failed.** The frozen files and commands run, but
    `window_census.py` has no expected-value predicate and always reaches its
    DONE print. In `adversarial.py`, membership, scalar, anchor, and onset
    quantities are reports; only the four R2 rows feed `FAILURES`.
14. **Verdict words spelled in full: passed in this report.**
15. **Certified-bracket failure behavior: not applicable.** No capped bracket
    routine is used.
16. **Harness leg with no failing input: found in the author evidence.**
    Mutating an asserted census count, shift, scalar result, or onset value
    does not make `window_census.py` or the relevant `adversarial.py` path exit
    nonzero. The independent legs repair the audit vehicle, not the frozen
    evidence claim.

The adjacent merged-orbit deduplication discipline is not applicable. The
adjacent evidence-tests-each-clause discipline fails on the onset clause and
on the report-only author paths just named.

## Lot 4 (rung_transfer_break) — weakest steps

**1. CIRC-2 and what it does not imply.** Reducing the defining equation
modulo \(D_p\) gives

\[
r_t=[-\sigma2^tD^{-1}]_{D_p}.
\]

From \(s_t=r_t+\lambda_tD_p\) and
\(Ds_t=D_py_t-\sigma2^t\),

\[
D\lambda_tD_p=D_py_t-Dr_t-\sigma2^t.
\]

Adding \(\sigma(2^t-2^u)\) yields CIRC-2. Hence
\(\Omega(t)\ge-E\) is indeed the displayed lower bound on \(y_t\). This proves
that merely *renaming* the target as \(\Omega\) makes no progress. It does not
prove the modal sentence that an independently established bound on
\(\Omega\) cannot be used as a hypothesis or lemma.

**2. Single-shift forcing.** A previous anchored value is
\(y'_\tau=[\sigma'2^\tau D_{pp}^{-1}]_{D_p}\). Thus \(r_t=y'_\tau\) iff

\[
2^{\tau-t}\equiv-\sigma\sigma'D_{pp}D^{-1}\pmod {D_p}.
\]

Once \(\operatorname{ord}_{D_p}(2)\) is certified, any shift is unique modulo
that order. Leg A certified all five orders and reduced hit counts to interval
overlap. In particular shifts \(-27\) and \(-84\) yield exactly the first
27 and 84 misses; the two zero-hit pairs have either no subgroup solution or
a unique solution billions/trillions of offsets outside both windows.

**3. Guarded canonicality.** If \(2^t<D\), then
\(s=(yD_p-\sigma2^t)/D\) is integral. For \(\sigma=1\), \(s\le0\) would put
the two congruent positive integers \(yD_p,2^t\) inside \((0,D)\), forcing
equality, impossible by parity (and the \(t=0,D_p>1\) boundary). Also
\(s<D_p\). For \(\sigma=-1\), \(s>0\) and \(s\le D_p\); equality would make
\((D-y)D_p=2^t\), impossible because odd \(D_p>1\) divides a power of two.
Thus \(1\le s<D_p\). If \(s\ge\mu\), the two displayed guarded bounds follow
after solving \(yD_p=Ds+\sigma2^t\), using \(2^t\le2^T\) in the minus case.

**4. Twin full coset versus window.** Exact order certification gives
\(2^{36215055468}=1\) and \(2^{18107527734}=-1\pmod
{1738366812781}\). Multiplication by the half-order therefore maps a full plus
coset to its minus coset. It moves the anchor by \(18\) billion offsets, far
beyond \(200000\), so it says nothing about anchored-window equality. The
independent sweep found the two different minima claimed.

## Lot 4 (rung_transfer_break) — strongest attack

The strongest attack is an exact counterexample to AR-13's sentence
“first \(\lambda\ne0\) within 1 of \(\log_2(DD_p)\) at every pair, both
signs.” Leg B started from \(\lambda_0=0\) and iterated

\[
\lambda_{t+1}=2\lambda_t+p_t-q_t
\]

at every signed cell. At
\((46,29)\to(65,41)\), both signs have
\(\lambda_t=0\) through \(t=97\) and \(\lambda_{98}=\mp1\), while the exact
odd integer product satisfies \(DD_p>2^{99}=2^{98+1}\). Therefore
\(\log_2(DD_p)-98>1\). At
\((84,53)\to(149,94)\), the first values are
\(\lambda_{216}=\mp1\) and \(DD_p>2^{217}\), so again the real logarithmic
distance exceeds \(1\). The author output itself prints first offsets
`98`/`216` beside *floored* bit-length surrogates `~99`/`~217`; it never
checks the literal real-logarithm inequality. This is a counterexample, not a
rounding preference.

Two secondary attacks also land. First, CIRC-2 supports “equivalent proof
obligation,” not “cannot be a hypothesis”; the consequence sentence is
logically stronger than its derivation. Second, the census and adversarial
evidence can exit zero after mutations of most asserted data. The verifier
legs demonstrate live failure boundaries: every forced shift changed by one
fails modular equality, and deleting \(\sigma2^t\) fails CIRC-1.

## Lot 4 (rung_transfer_break) — dependency check

At filing time the sanctioned read
`git show main.collatz.g2p:math/lemmas.md` was from parent commit
`409cdd536f2e4fb1105a7bfa19ef411c499330e0`. L146/L147 stand proved at tier
1, L260/L261 at tier 2, L343 at tier 1, and L568 at tier 0; none carries a
stale mark in the printed rows. The `ladder_step_closure` source is itself a
tier-0 lead, not a ledger claim.

Two readings must be filed. On the **clause-local arithmetic reading**, no
claim premise is consumed: every audited object and identity is defined on
this page, the LIFT/COLL/CHAIN witnesses are direct integer calculations, and
the membership, guarded, anchor, and twin results follow from those definitions.
L568 is then only the host/identification target, the convention ledger is
quoted finite data, and `ladder_step_closure` supplies terminology rather than
an assertion needed for validity. This reading passes (e) and consumes none of
L568's composite clauses, as required by the commission.

On the **transport-semantics reading**, the sentence identifying these
explicit residues with the route's actual rung-to-rung transported carries
leans on the page's cited `ladder_step_closure` identity (and potentially
L568's conditional inventory). That source is tier-0 lead material and L568 is
tier 0, so either load-bearing reading fails (e). The arithmetic counterexamples
remain valid; what fails is their promotion from defined modular objects to an
already-warranted exhaustive transport interface. No ledger tier moves on this
lot under either reading.

## Lot 4 (rung_transfer_break) — verdict

- **AR-1 LIFT:** survived.
- **AR-2 COLL:** survived.
- **AR-3 CHAIN:** survived.
- **AR-4 VAC:** survived.
- **AR-5 CIRC-1 identity/cocycle:** survived.
- **AR-6 CIRC-2 identity:** survived; its “cannot be a hypothesis”
  consequence is **refuted-as-stated**.
- **AR-7 zero-hit membership censuses:** survived.
- **AR-8 single-shift laws and miss prefixes:** survived.
- **AR-9 anchor-perfect lift values:** survived.
- **AR-10 guarded canonicality and four \(\mu\)-rows:** survived.
- **AR-11 14-cell scalar data:** survived as finite data only.
- **AR-12 dominance/interface interpretation:** survived within its explicit
  guarded/data fence.
- **AR-13 full-coset twin seam and anchored minima:** survived; its
  onset-within-one clause is **refuted-as-stated**.
- **AR-14 alternate-ladder and minimizer robustness:** survived.
- **Frozen evidence coverage claim:** **refuted-as-stated** because two author
  legs do not fail when most advertised result values are false.

**Lot-level verdict: refuted-as-stated.** The exact break witnesses, both
circularity identities, membership structure, guarded fragment, anchor lifts,
and twin seam largely survive. The lead whole does not: it contains an exact
counterexampled quantitative sentence, an overstrong consequence sentence, and
non-falsifiable advertised evidence paths.
