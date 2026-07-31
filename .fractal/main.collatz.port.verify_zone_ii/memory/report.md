---
name: report
desc: |
  Verdict-bearing independent adversarial audit of the frozen Zone-II
  statement card, its five-probe evidence tree, and the sibling
  dlog-boundary resolution paragraph.
tags: []
sources: []
created: 2026-07-31T01:05:04Z
updated: 2026-07-31T01:05:04Z
---

# report

**Outcome: Partial result.** The mathematical coordinate, witnesses, gap
lemma, S2/S2-prime counterexamples, deep identities, elementary lemmas, census,
pole, and sibling paragraph all survived fresh exact-arithmetic attacks.
However, two advertised author probes are not exit-determining. A concrete
mutation makes each print a false diagnostic while `main.py` labels it PASS,
prints `ALL PROBES PASS`, and exits zero. Components C4 and C5 are therefore
refuted-as-stated on their reproducibility/evidence claim surfaces even though
their mathematical statements were independently corroborated.

## Header block

- **Verify vehicle:** `main.collatz.port.verify_zone_ii`, a single-mission
  verify-profile blind leaf.
- **Branch:** `main.collatz.port.verify_zone_ii`.
- **Frozen branch and pin:** `main.collatz.port` at
  `8c826aa4b8410e5b7d226684be1f33d2228056a4`.
- **Map convention:** shortcut `T`, with the `3n-1` twin only where the frozen
  card expressly invokes its negation control.
- **Frozen claim page read:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index.md`.
- **Frozen code tree read:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/evidence/`,
  comprising its `_index.md`, `main.py`, and the five files under `util/`.
- **Frozen sibling page read, limited to its in-scope paragraph:**
  `math/g2_divergence/L568_coset_minimum_reduction/leads/window_zone_localization/_index.md`,
  paragraph headed `Dlog-boundary resolution`.
- **Verifier harness:** `.fractal/main.collatz.port.verify_zone_ii/harness/`.
  Exact bounded rerun:

  ```sh
  python3 .fractal/main.collatz.port.verify_zone_ii/harness/bounded_run.py \
    --seconds 1800 \
    | tee .fractal/main.collatz.port.verify_zone_ii/harness/logs/independent_run.log
  ```

  The preserved status is
  `.fractal/main.collatz.port.verify_zone_ii/harness/logs/independent_run.status`;
  the final printed inventory is 15 corroborations and one reproduced
  refutation.

## Independence

The following facts were read from command output, not inferred.

1. **Committed-clean/no-merge fact.** At freeze and again before verdict,
   `HEAD` was `8c826aa4b8410e5b7d226684be1f33d2228056a4`. `git status --porcelain`
   showed only `?? .fractal/main.collatz.port.verify_zone_ii/`, the node's own
   report/harness seed; there were no unmerged paths or changes outside that
   seed. `git log --merges main.collatz.port..HEAD` printed no commit and
   `MERGE_HEAD` was absent.
2. **Merge-base fact.** `git merge-base HEAD main.collatz.port` printed
   `8c826aa4b8410e5b7d226684be1f33d2228056a4`, identical to the first recorded
   merge-base and unmoved even though the parent reference later advanced to
   `0ce87e9bc90befd348c97ef86544552f85121948`.
3. **Pin-resolution fact.** `git cat-file -e
   8c826aa4b8410e5b7d226684be1f33d2228056a4^{commit}` succeeded and the explicit
   printed verdict was `pin_resolves=yes`.
4. **Archive fact.** All subject bytes were read by `git archive` from the pin,
   never from an author working tree. A second extraction compared nine files
   byte-for-byte with `git show PIN:path` and printed
   `artifact_file_count=9`, `compared=9 mismatches=0`.
5. **Subscription check.** `fractal radio subs` printed its CSV header only.
   The subscription table was empty at first PLAN and remained empty through
   verdict filing; no channel was subscribed.
6. **Inbox seal and UUIDs.** `fractal radio messages --all --csv` printed its
   header only; the radio-first JSON listing printed `0 unread (0 total)` and
   `[]`. Inbox-arrival UUIDs: `[]`. No message was opened and no KILL/STOP was
   received.

The isolation record is
`.fractal/main.collatz.port.verify_zone_ii/memory/isolation.md`. The unmodified
author run is preserved in
`.fractal/main.collatz.port.verify_zone_ii/harness/logs/author_main.log`; it
printed all probes PASS and exited zero. That is a fidelity leg, not the
structurally disjoint reproduction.

The mandatory disjoint leg is
`.fractal/main.collatz.port.verify_zone_ii/harness/c5_deep.py`. The author used
forward direct coset enumeration, complete BSGS dlogs, and global value-space
anchor-tube membership. The verifier instead uses complete
Pohlig--Hellman prime-power digit lifting with direct prime-order tables and CRT,
followed by an independent modular-power certificate. It has no baby/giant
split, enumerates no full `<2>` coset, and assigns anchor offsets through PH/CRT
rather than a global tube. Thus it cannot share a BSGS table-coverage,
baby/giant sign, or forward-orbit indexing bug. It checked all 3,150 stated
deep cells. A second disjoint route,
`.fractal/main.collatz.port.verify_zone_ii/harness/c2_s1.py`, uses inverse
binary long division rather than forward enumeration or any dlog.

All load-bearing verifier arithmetic is exact: Python integers, strict
cross-multiplication, integer ceilings, `bit_length`, modular powers, complete
order factorizations, and recursively verified Pocklington certificates. No
float, tolerance, random sample, or capped bracket decides a verdict.

## C1 (a) restatement

For each pinned spine rung \(k\), form
\[
D_k=\lvert 2^{A_k}-3^{K_k}\rvert,\qquad
H_k=\langle2\rangle\leq(\mathbb Z/D_k\mathbb Z)^\times,\qquad
P_k=\operatorname{ord}_{D_k}(2).
\]
Index all unit cosets. A hover coset is based at the first
\(\sigma3^\beta D_{k-1}^{-1}\) in the card's sign/beta order; a supplemental
coset is based at its least positive representative. The raw anchors are the
dlogs, within their cosets, of all unit values
\(\eta q3^\gamma\), with \(q\in Q_k\), \(\eta=\pm1\), and
\(0\leq\gamma<K_k\). Exactly when the current step vector is an earlier spine
rung, add the translate by \(-A_{k-1}\). Zone I is the closed cyclic
\(\rho_k\)-neighborhood of this final anchor set, where
\(\rho_k=\lceil\log_2(D_kD_{k-1})\rceil\); Zone II is its complement.

Under the card's evident convention that its unadorned \(\Lambda_{k,j}\) means
the raw set after the optional translate, this is a finite, exact coordinate.
The verifier reproduced all displayed conductors, \(Q_k\), radii, translate
decisions, periods, deep factorizations, base origins, and base anchor counts.

## C1 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Not applicable. The spine and
  every quantified set are finite and explicitly listed.
- **induction that presupposes termination:** Not applicable; no orbit
  termination induction is used.
- **probabilistic or averaging heuristics presented as proofs:** Clear. Every
  coordinate decision is exact; Poisson language is motivation only.
- **circular use of a statement equivalent to Collatz:** Not applicable. The
  boundary is a definition, not a Collatz consequence.
- **exceptional sets dropped from density arguments:** Not applicable; no
  density argument proves C1.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Clear. The inverse-stream reproduction is used only to locate residues in one
  finite periodic coset and makes no integer-orbit transfer.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear.
  Numeric assertions are restricted to the pinned finite spine.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable; no
  axiom-system classification occurs.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Clear. C1 defines a coordinate only on the nine-rung pinned spine.
- **Consequence sentences are claim surfaces:** Clear after attack. “Boundary
  exact” is definitional; no transport theorem is smuggled into it. The
  unadorned \(\Lambda\) notation is a drafting ambiguity, recorded below, but
  the immediately preceding translate instruction fixes the only coherent
  reading.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear.
  Rungs, \(\gamma\), cosets, and radius are all bounded in the card.
- **Reproducibility notes are claims:** The carrying C1 numerical facts were
  independently reproduced. The global author-aggregator refutation affects
  the ungated C4/C5 probes and is filed there.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable; no capped
  bracket routine is used.
- **A harness leg with no failing input is decoration:** Clear for the verifier
  leg. Changing a radius, translate, factor, origin, or Pocklington witness
  fails an assertion.

Neighbouring-discipline pointers: no orbit-ensemble statistic invokes
`wiki/approach_vetting.md`'s dedupe-before-testing rule. Clause coverage was
checked under `wiki/nodes/node_authoring.md`'s evidence-tests-its-own-clauses
rule; the author-gating failure is filed under C4/C5.

## C1 (c) weakest steps

1. **Final-anchor notation.** The card defines \(\Lambda^0\), says to “also
   include” its translate when appropriate, and then writes \(\Lambda\) without
   a displayed assignment. The only coherent reading is
   \(\Lambda=\Lambda^0\) or
   \(\Lambda=\Lambda^0\cup(\Lambda^0-A_{k-1})\) according to the stated test.
   The verifier used exactly that reading. This should be made explicit in a
   future edit, but it does not create two numerically viable coordinates.
2. **Exact radius and translate.** For positive integer \(n\),
   \(\lceil\log_2n\rceil=(n-1).\mathrm{bit\_length}()\). This gives radii
   \(17,36,63,100,134,218\) at \(k=3,\ldots,8\). The step is absent at
   \((19,12)\) because \((11,7)\) is not an earlier rung, and present from
   \((27,17)\) onward.
3. **Deep arithmetic certification.** The proposed order \(P\) is exact because
   \(2^P\equiv1\pmod D\) and \(2^{P/q}\not\equiv1\pmod D\) for every prime
   \(q\mid P\). The verifier checked complete prime factorizations of every
   \(P\). It also verified all 15 advertised conductor factors, and 39 recursive
   factors, by complete-factorization Pocklington certificates.

## C1 (d) strongest attack

The strongest attack changed construction conventions independently: inverse
binary long division for the base lattice, PH/CRT for deep relative offsets,
exact Pocklington certificates instead of the frozen fixed-base Miller--Rabin
routine, and explicit mutations of radii/translates/origins. All numerical
coordinates agreed. The attack failed to produce a counterexample; its only
residue is the harmless missing displayed definition of final \(\Lambda\).

## C1 (e) dependency check

At verdict filing, the live ledger was read from parent commit
`0ce87e9bc90befd348c97ef86544552f85121948`. C1 consumes no ledger claim.
L568 is the identification/refutation target, not a premise; the coordinate was
rebuilt from the frozen card's definitions. Therefore its tier-0 standing does
not enter part (e). No stale external dependency is consumed.

## C2 (a) restatement

At \(D=7153\), in plus-hover key 1, the odd coset representatives satisfying
\(64x<D\) are exactly the card's 14 listed values. Their exact offsets and
anchor distances put precisely \(25,47,73,75\) in Zone II, at distances
\(22,27,22,22>17\). Thus any bare Zone-II floor excluding such a head at this
threshold is false, with four exact witnesses.

## C2 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear; the 1,705-state inverse
  stream closes and the census is an exact set equality.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear; the
  census and distances are exact.
- **circular use of a statement equivalent to Collatz:** Not applicable.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Clear. Binary long division is only a finite residue enumerator here.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear.
  C2 is expressly a base-rung counterexample.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Not applicable; one exact rung suffices to refute a universal S1 shape.
- **Consequence sentences are claim surfaces:** Clear. Each of the four
  witness, offset, distance, and zone clauses was attacked separately.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear:
  key 1, \(D=7153\), and strict ceiling \(64x<D\) are stated.
- **Reproducibility notes are claims:** The complete set was independently
  regenerated. The author aggregate row is less clause-specific than the
  verifier exact-set assertion, but no mismatch in C2 was found.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** Clear. Adding 23,
  deleting a listed value, replacing 25 by Zone-I value 35, or changing the
  radius fails.

Neighbouring-discipline pointers: no ensemble statistic is present. The C2
exact-set leg directly enforces the clause-coverage discipline of
`wiki/nodes/node_authoring.md`.

## C2 (c) weakest steps

1. **Completeness without the author's forward walk.** Begin at the plus-hover
   origin \(a=13^{-1}\pmod{7153}=2201\) and iterate
   \(b_{s+1}=(b_s+(b_s\bmod2)7153)/2\). This is the unique representative of
   modular halving in \((0,D)\). It closes after 1,705 distinct states, so it
   enumerates the whole coset. Doubling offset is \(t\equiv-s\pmod{1705}\).
2. **Strict ceiling.** Filtering by oddness and \(64b_s<7153\), not a floating
   division or non-strict comparison, yields exactly
   \(1,3,9,13,25,27,35,39,47,49,73,75,81,105\).
3. **Zone classification.** Locating raw anchor values by equality in the same
   inverse stream gives 36 anchor offsets. Exact cyclic minima give the four
   stated Zone-II distances and classify every other census member Zone I.

## C2 (d) strongest attack

The inverse long-division route reverses the author's enumeration direction and
uses no dlog. It could have exposed an origin-orientation, offset-sign, or
forward-wrap bug. It reproduced the exact 14-element set and every stated
distance; the attack therefore failed.

## C2 (e) dependency check

C2 consumes no claim-ledger premise. The finite recurrence and zone calculation
are self-contained. L568 is only the docket's home/target. Part (e) passes
without a tier-0 dependency.

## C3 (a) restatement

The durable C3 assertion is the elementary gap theorem: in any one indexed
coset, two distinct \(v\)-bad odd heads have cyclic offset distance at least
\(v+1\), hence \(N_{k,j}(v)\leq\lfloor P_k/(v+1)\rfloor\). The stronger posed
spacing shape is universally false because at \(k=4\), \(v=6\), every one of
the four indexed cosets has a Zone-II pair at exact gap \(7\), below the
displayed S3 comparison scale 32. One counterexample cell would kill the
universal shape; the card supplies four.

## C3 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear for the lemma; its proof is
  symbolic for every rung/coset/head pair.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear.
- **circular use of a statement equivalent to Collatz:** Not applicable.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Not applicable; the proof is modular parity plus an integer no-reduction
  inequality.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear.
  The all-rung lower bound is proved algebraically; finite data supplies only
  counterexamples to the stronger universal S3 candidate.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Clear for the theorem. The literal phrase “S3 false at every rung” admits an
  unjustified pointwise reading; the proved and docket-consistent reading is
  that the all-rung S3 proposal is false, witnessed at \(k=4\).
- **Consequence sentences are claim surfaces:** Qualified but not refuted. The
  sentence “no spacing demand beyond \(v+1\) can hold anywhere” is valid only as
  denial of a uniform all-cell demand; it is not a claim that every cell
  attains equality. The report does not strengthen it.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear for
  the gap lemma. The S3 candidate itself is not redisplayed on the card; its
  comparison scale is recoverable from the frozen evidence but should have
  been stated explicitly.
- **Reproducibility notes are claims:** The four pins were regenerated exactly.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** Clear. Requiring gap 8
  fails at every pinned \(k=4\) key.

Neighbouring-discipline pointers: no ensemble statistic is used. The
clause-coverage weakness is the absent displayed S3 formula, recorded here
rather than hidden.

## C3 (c) weakest steps

1. **No-reduction parity argument.** If the shorter cyclic direction from one
   head \(x\) to another has length \(g\leq v\), then the destination is
   \(2^gx\bmod D\). Since \(2^vx<D\), also \(2^gx<D\), so no modular reduction
   occurs. For \(g\geq1\), the destination is even, contradicting that it is a
   head. Thus \(g\geq v+1\). Either orientation works because both endpoints
   are \(v\)-bad.
2. **Packing consequence.** Consecutive head gaps around the \(P\)-cycle sum to
   \(P\) and each is at least \(v+1\), giving
   \(N(v)(v+1)\leq P\).
3. **S3 kill.** Fresh exact enumeration found the four tuples
   \((7,1302,1309,39959,37187)\),
   \((7,5800,5807,40217,70211)\),
   \((7,4353,4360,40149,61507)\), and
   \((7,4625,4632,40101,55363)\), keyed by \(1,7,13,73\).

## C3 (d) strongest attack

The attack tested wraparound, both orientations, all 136 enumerated
\((k,j,v)\) rows, equality cases, and the consequence wording. No gap-lemma
counterexample appeared. The only weakness is expository: the card does not
display the original S3 formula and “at every rung” must not be read as a
pointwise equality assertion.

## C3 (e) dependency check

The parity/no-reduction proof is self-contained and the finite pins are
recomputed. No ledger premise is consumed; part (e) passes.

## C4 (a) restatement

S2 asserts
\[
M_{k,j}(v,W)\leq
\min\!\left(P_k,\left\lceil\frac{P_kW}{2^v}\right\rceil\right)
\]
for \(3\leq k\leq8\), every indexed coset,
\(1\leq v\leq\lfloor\log_2D_k\rfloor\), and
\(1\leq W\leq\rho_k\). It holds in all 3,984 cells at \(k=3,4\). It fails at
each \(k=5,6,7,8\): the respective \((x,v,W)\) are
\((7,37,2),(7,55,2),(7,72,2),(11,138,2)\). In each cell the offsets around
\(x\) are three consecutive Zone-II positions, so both length-two windows
containing \(x\) are counted and \(M\geq2\), whereas the exact S2 bound is 1.
The natural repair
\(M\leq\min(P,W\lceil P/2^v\rceil)\) is also false at
\((k,v,W)=(5,36,63)\), class \(\{7,21\}\), where \(M=126>63\).

The mathematics survived. The associated reproducibility assertion did not:
the frozen `s2_refutation.py` never returns its computed verdict or exits
nonzero.

## C4 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear mathematically. All 3,984
  base cells are checked, and one exact failing cell is supplied at each later
  in-domain rung.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear. Poisson
  is motivation; every verdict is integer arithmetic.
- **circular use of a statement equivalent to Collatz:** Not applicable.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Not applicable to the finite coset count.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear.
  S2's domain is the finite range \(3\leq k\leq8\).
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Clear; the domain is explicitly finite.
- **Consequence sentences are claim surfaces:** Mathematical consequences
  survive: three consecutive Zone-II positions imply two counted starts, and
  exact ceiling arithmetic gives bound 1.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear.
  Every index, \(v\), and \(W\) bound is displayed.
- **Reproducibility notes are claims:** **Refuted.** With only
  `WITNESS[5]=1`, frozen output says `CERTIFICATE VALID: False`; nevertheless
  `main.py` prints `probe s2_refutation: PASS`, `ALL PROBES PASS`, and exits
  zero.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** **Refuted for the
  frozen S2 probe.** Its false internal verdict does not affect its exit status.
  The verifier replacement does fail on \(x=1\).

Neighbouring-discipline pointers: no ensemble statistic is used. The frozen
S2 probe violates the clause-testing discipline identified at
`wiki/nodes/node_authoring.md`; the independent replacement is exit-gated.

## C4 (c) weakest steps

1. **Base-domain completeness.** A fresh sliding-window maximum computation,
   distinct in implementation from the author probe, generated every cyclic
   all-Zone-II start and tested all 3,984 \((j,v,W)\) cells. All met S2.
2. **Deep certificate implication.** If \(x/2,x,2x\) are outside the finite
   anchor cover, the two starts \(t(x)-1,t(x)\) define Zone-II length-two
   windows containing the \(v\)-bad head \(x\). Therefore \(M\geq2\), without
   needing the absolute dlog of \(x\).
3. **Ceiling.** Exact division gives
   \(\lceil2P/2^v\rceil=1\) in each listed cell. The PH/CRT reproduction further
   gives \(M=126\) and repaired bound 63 at the \(k=5\) repair witness.

## C4 (d) strongest attack

The mathematical attack recomputed the base domain and deep covers, mutated
thresholds, and used PH/CRT for the repair. It failed to refute S2's stated
hold/fail pattern. The reproducibility attack succeeded: in a fresh
`git archive` copy, replacing the \(k=5\) witness by the built-in anchor 1
produced an explicit false certificate while the aggregator still returned
success. The preserved dynamic reproducer is
`.fractal/main.collatz.port.verify_zone_ii/harness/author_gate_attack.py`.

## C4 (e) dependency check

C4 consumes no ledger premise. The displayed \(D,P,Q,\rho\), covers, and counts
are independently certified. L568 is the refutation target, not a premise.
Part (e) passes; the refutation is internal reproducibility, not dependency
standing.

## C5 (a) restatement

Only Zone-II heads can contribute to a wholly Zone-II counted window, so
\(M\leq WN^{II}\). When \(W\leq v+1\), the gap lemma makes the \(W\)-start sets
of distinct heads disjoint. In every card-stated deep-threshold cell at \(k=5\),
for every \(1\leq W\leq63\), each Zone-II head contributes all \(W\) starts and
those starts are distinct, so \(M=WN^{II}\). The exact pins include
\(126,62,315,2\) in the four highlighted cells.

The five elementary statements are: the gap bound; the dyadic-shell identity
\(N(v)=A(v)-A(v+1)\) and conservation \(\sum_vN(v)=P\); the window union bound
and disjoint decomposition; built-in anchor locality; and falsity of the
W-free cap \(N\leq P/2^v\) in exactly 9 of 136 enumerated rows.

These mathematical statements survived. The frozen `rung5_exact_deep.py`
advertised as carrying every deep cell has no assertion and no nonzero exit
path, so its evidence claim is false.

## C5 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear within the stated computed
  deep inventory: all 3,150 \((\mathrm{class},v,W)\) cells were independently
  checked.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear. Shell
  density is explicitly heuristic; identities are exact.
- **circular use of a statement equivalent to Collatz:** Clear. The card's word
  “circular” describes the attempted bound reducing to the target head count;
  no Collatz-equivalent statement is assumed.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Not applicable to the finite identities.
- **finite verification (~2^71) cited as more than base-case coverage:**
  Qualified and clear. The exact identity is claimed only for deep cells
  computed at \(k=5\); it must not be enlarged to an all-rung “deep regime.”
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Clear under the card's scoped sentence “every deep-threshold cell computed
  exactly at (46,29).” The heading alone would be too broad; the operative
  sentence supplies the inventory.
- **Consequence sentences are claim surfaces:** Clear mathematically. The mixed
  class \(\{13,23\}\) was separately checked: one Zone-I head contributes zero
  and \(M(W)=W\).
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear for
  the exact data: \(k=5\), \(v=34,\ldots,40\), \(W=1,\ldots,63\). No
  asymptotic sequence conclusion is used.
- **Reproducibility notes are claims:** **Refuted.** Mutating the frozen
  rung-5 period to 1 makes it print `2^P mod D = 2 (must be 1)`, yet the probe
  exits zero and `main.py` calls it PASS.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** **Refuted for frozen
  `rung5_exact_deep.py`.** It only prints. The verifier PH/CRT leg is
  assertion-gated and supplies explicit failing mutations.

Neighbouring-discipline pointers: no orbit-ensemble statistic is used. The
frozen deep probe violates the clause-testing discipline at
`wiki/nodes/node_authoring.md`; its independent replacement does not.

## C5 (c) weakest steps

1. **Shell identity.** Within a coset, halving is a bijection from even
   representatives below \(D/2^v\) to all representatives below
   \(D/2^{v+1}\). Subtracting leaves exactly the odd \(v\)-bad heads:
   \(N(v)=A(v)-A(v+1)\). Telescoping from \(A(0)=P\) to zero gives
   \(\sum_{v\geq0}N(v)=P\).
2. **Window decomposition.** Each Zone-II head belongs to exactly \(W\) cyclic
   length-\(W\) starts, hence the union bound. Two such start sets overlap only
   if their heads are at cyclic distance below \(W\); the gap lemma forbids
   this when \(W\leq v+1\). Full equality still requires all positions in each
   candidate window to remain Zone II; that is data, not a consequence of the
   gap lemma alone.
3. **Structurally disjoint exact data.** PH digit lifting solved each dlog
   modulo \(2^2,3^2,821,1225303\), CRT-recombined the residues, and checked the
   final power. It partitioned 51 small heads into 21 classes and verified
   \(M=WN^{II}\) in all 3,150 cells. It found 315 S2-prime failures.

## C5 (d) strongest attack

The strongest mathematical attack replaced both author BSGS implementations
with PH/CRT and evaluated every claimed deep cell, including all window starts
and anchor distances. It failed: all mathematical identities and examples
agreed. The strongest evidence attack succeeded: setting the frozen period to
1 produces an openly false invariant but still exits zero and is labeled PASS.

## C5 (e) dependency check

The shell/window proofs and PH/CRT finite computation are self-contained. No
ledger claim is consumed. L568 is the target; no tier-0 or stale premise bears
the proof. Part (e) passes.

## C6 (a) restatement

The plus-hover key-1 census below the strict value ceiling \(D/64\) is complete
and has exactly the 14 listed odd heads. Independently,
\[
2^{370}\equiv13\pmod{7153}.
\]
Thus the offset of value 1 is exactly the anchor pole at 370; value
\(35@963\) is Zone I at distance 12.

## C6 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear; the full 1,705-state
  period is exhausted.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear.
- **circular use of a statement equivalent to Collatz:** Not applicable.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Clear. The recurrence proves a finite modular census only.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear;
  C6 is expressly a finite base census/pole identity.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Not applicable.
- **Consequence sentences are claim surfaces:** Clear. Pole, offset, distance,
  and zone were separately asserted.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear:
  one coset, one conductor, and strict ceiling.
- **Reproducibility notes are claims:** The stated main command was rerun; the
  C6 facts were also reproduced by the disjoint inverse stream.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** Clear. Exponent 371
  fails the pole equality; any added/deleted census value fails exact-set
  equality.

Neighbouring-discipline pointers: neither neighboring discipline is triggered
beyond the direct clause-coverage check.

## C6 (c) weakest steps

1. The inverse stream closes after exactly 1,705 distinct residues; because its
   update is multiplication by \(2^{-1}\) modulo \(7153\), closure certifies
   period completeness.
2. Exact filtering gives the 14-element set, not merely the listed members.
3. Binary modular exponentiation gives residue 13 at exponent 370 and a
   different residue at 371. The inverse-index conversion independently places
   value 1 at doubling offset 370.

## C6 (d) strongest attack

The attack avoided both forward enumeration and BSGS, reversed the stream,
tested strict versus non-strict thresholds, and challenged the exponent by one.
The complete set and pole agreed; the attack failed.

## C6 (e) dependency check

C6 is a finite calculation from definitions and consumes no ledger claim.
Part (e) passes.

## C7 (a) restatement

The sibling paragraph retracts the old offset-zero boundary and replaces it by
the full ladder-constant dlog lattice. In that coordinate, the formerly
“far” witness \(1@370\) is exactly the 13-pole, \(35@963\) is Zone I at distance
12, and the actual base Zone-II witnesses below \(D/64\) are
\(25@261,47@1690,73@779,75@973\), all beyond radius 17. Hence the old
every-witness-far prediction is false. The generic zone remains meaningful only
in the corrected coordinate, where the universal bare, stronger-spacing, and
counting candidates each have exact counterexamples.

## C7 (b) checklist verdicts

- **"almost all" quietly upgraded to "all":** Clear. The old prediction is
  refuted by an exact pole counterexample; the shape candidates have exact
  counterexamples in their stated domains.
- **induction that presupposes termination:** Not applicable.
- **probabilistic or averaging heuristics presented as proofs:** Clear.
- **circular use of a statement equivalent to Collatz:** Not applicable.
- **exceptional sets dropped from density arguments:** Not applicable.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:**
  Clear; the paragraph makes only finite coordinate statements.
- **finite verification (~2^71) cited as more than base-case coverage:** Clear.
  The paragraph reports finite refutations of universal candidates, not an
  asymptotic theorem.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit:** Not applicable.
- **Model-class transport instead of entailment:** Not applicable.
- **Uniformity over an infinite family asserted from finitely many instances:**
  Clear under the candidates' displayed finite/pinned domains.
- **Consequence sentences are claim surfaces:** Clear after separate attacks on
  pole, Zone-I distance, four Zone-II witnesses, and all three shape kills.
- **Sequence quantifiers carry inventory bounds in the claim text:** Clear via
  the referenced corrected coordinate and the card's explicit domains.
- **Reproducibility notes are claims:** The paragraph itself contains no rerun
  promise. Every exact clause was independently recomputed.
- **Verdict words spelled in full:** Complies in `## Verdicts`.
- **Certified-bracket functions fail loudly:** Not applicable.
- **A harness leg with no failing input is decoration:** Clear. Exponent 371,
  Zone-II classification of 35, gap 8, or deep witness 1 each fails a named
  conjunction clause.

Neighbouring-discipline pointers: no ensemble statistic occurs. The paragraph's
clauses have direct verifier legs.

## C7 (c) weakest steps

1. The pole congruence and inverse-stream offset establish distance zero for
   \(1@370\), directly contradicting the old “far from every anchor” prediction.
2. The same complete census separates \(35\) from the four true Zone-II
   witnesses; this is not inferred from the pole alone.
3. “All three forms refuted” is a conjunction. C2 supplies S1, C3 supplies the
   stronger-spacing counterexamples, and C4/C5 supply S2 and its repair. The
   false author exit gating is not a premise of this mathematical conjunction.

## C7 (d) strongest attack

The verifier recomputed every clause through mutually different routes and
tried the nearby exponent, zone, gap, and deep-head mutations. No sentence in
the in-scope paragraph was falsified. The attack failed.

## C7 (e) dependency check

C7 points to the frozen Zone-II card as its definitional/refutation target; the
verifier rechecked those facts in this same batch in the order
C1, C2, C3, C4, C5, C6, then C7. There is no citation cycle and no external
ledger premise. Part (e) passes.

## Verdicts

1. **C1 — refutation-failed.** The coordinate and exact constants survived.
2. **C2 — refutation-failed.** The S1 census and four witnesses survived.
3. **C3 — refutation-failed.** The gap theorem and universal S3 kill survived;
   the pointwise reading of “at every rung” is expressly not adopted.
4. **C4 — refuted-as-stated.** The S2 mathematics survived, but its frozen
   refutation probe and the claim that `main.py` fails when that probe fails are
   false.
5. **C5 — refuted-as-stated.** The deep mathematics survived, but the frozen
   every-cell probe is non-gating and the advertised aggregator guarantee is
   false.
6. **C6 — refutation-failed.** Census completeness and the pole identity
   survived.
7. **C7 — refutation-failed.** Every exact clause of the sibling paragraph
   survived.
