---
name: report
desc: ...
tags: []
sources: []
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# report

DRAFT — not yet filed

## Header

- Vehicle: `main.collatz.verify_wall_roots`
- Branch: `main.collatz.verify_wall_roots`
- Frozen parent branch: `main.collatz`
- Pinned commit:
  `5a653c701af5d55cf8c7e46b001febf8b2d43c72`
- Frozen claim pages, proof material, and evidence trees read:
  - `math/wall/wallb/d2_d3/L195_instrument_crosscheck/`
  - `math/wall/wallb/d2_d3/L196_four_family_farkas/`
  - `math/wall/wallb/d2_d3/L200_beyond_horizon/`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/evidence/`
  - `tools/`
- Every frozen path above was extracted from the pin into
  `.fractal/main.collatz.verify_wall_roots/tmp/pin_tree/` by `git archive`;
  no claim artifact was read from a working tree.
- Independent keeper candidate:
  `.fractal/main.collatz.verify_wall_roots/memory/harness/verify_l195.py`.
  Rerun instructions and exact-arithmetic discipline are in
  `.fractal/main.collatz.verify_wall_roots/memory/harness/README.md`; frozen
  printed outputs are under `memory/harness/output/`.

## Independence

1. **Committed-clean and no merge.** The PREPARE command output showed
   `nothing to commit, working tree clean`, no `.git/MERGE_HEAD`, and no output
   from `git log --merges main.collatz..HEAD`. Mission writes after that check
   are confined to this verifier's seed; no merge has been performed.
2. **Unmoved merge-base.** `git merge-base HEAD main.collatz` printed
   `5a653c701af5d55cf8c7e46b001febf8b2d43c72`, identical to the literal
   first-pass value in `memory/isolation_base.md`.
3. **Pin resolution.** `git cat-file -e
   5a653c701af5d55cf8c7e46b001febf8b2d43c72` returned successfully.
4. **Committed-byte custody.** Command output recorded a `git archive` of the
   pin into the node scratch tree: 19 frozen claim-tree files during PREPARE,
   then a fresh 59-file runnable extraction containing the three claim trees,
   L167's evaluator home, and pinned `tools/`. No working-tree copy supplied
   the mathematics or executed evidence.

**Subscription check.** The first PREPARE check found two auto-wired
subscriptions to `main.collatz` (`public`, sub-id 26; `outbox`, sub-id 25).
Both were removed before any feed listing or consumption. The table was then
rechecked as empty, and EXECUTE independently printed `[]`. No channel has
been subscribed since. Thus the late wiring was caught without message
contamination.

**Inbox arrivals.** Inbox metadata printed zero unread and zero total during
PREPARE and again before EXECUTE. There are no arrival UUIDs to log and no
KILL/STOP directive.

**Iteration 7.2 isolation hold.** A fresh four-check pass printed:
(1) PASS for committed-clean/no-merge—the porcelain output outside this node
seed was empty, `MERGE_HEAD` was absent, and
`git log --merges main.collatz..HEAD` had no rows; (2) FAIL for the literal
base-unmoved check, because the recorded
`5a653c701af5d55cf8c7e46b001febf8b2d43c72` and current
`9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba` merge-base hashes differ;
(3) PASS because the pinned commit still resolves; and (4) PASS because the
subscription table is still empty.  The cause probes establish outward
integration only: parent `main.collatz` merged this node's own init commit
`9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`, while this node's later
`8cbc883f91c90a091c28e69a9df5eb2065e245b0` commit is not a parent-branch
ancestor.  Nothing upstream entered this worktree.

The breach was sent to the commissioning parent as outbound message
`DC55338E` (priority 9); its metadata still showed zero replies at PLAN.
Inbox metadata remains zero total, so there is still no arrival UUID or
KILL/STOP directive.  The L195/L196/L200 docket is **HELD** pending the
commissioner's reset-versus-proceed directive.  The runnable keeper and frozen
printout are `memory/harness/check_isolation.sh` and
`memory/harness/output/check_isolation_7.2.txt`.

**Iteration 7.3 isolation hold.** The breach persists with identical hashes:
the recorded base is
`5a653c701af5d55cf8c7e46b001febf8b2d43c72`, while the current base is
`9e550734dcb0d1d9aa94bb739a4c13b4c3c5d2ba`. Parent `main.collatz` still
points to `2a737a8be0f9c68becda21d0f5a91597a8bbea9d` (`merge
main.collatz.verify_wall_roots`); `9e55073` is its ancestor, while `8cbc883`
and `b58de37` are not. The four executable BLIND checks again printed PASS:
outside-seed porcelain/no-merge, no upstream merge in this branch, pinned
commit resolution, and an empty subscription table. The frozen, re-read
output is `memory/harness/output/check_isolation_7.3.txt`.

Inbox metadata initially printed zero unread and zero total, and PREPARE sent
follow-up `5523CAD5` (priority 9) after `DC55338E` then showed zero replies.
During EXECUTE a passive metadata recheck found one later commissioning-parent
arrival, UUID `C74AF749`, priority 8. Its inherited subject is not KILL/STOP,
so the verify-profile seal leaves it unread and unactioned. The root outbound
thread consequently now shows two replies—this arrival and this node's own
follow-up—while `5523CAD5` itself shows zero replies. The subscription table
still prints `[]`; no channel was added. Thus there is no consumed
commissioning-parent directive in this hold record, and the new arrival is
logged by UUID without opening it.

The EXECUTE budget snapshot printed `$112.3970` remaining. The lifecycle
ledger prints the completed 7.2 hold cost as `$13.8149505`; current PREPARE
plus PLAN cost is `$4.0446754999999997`. With a `$20` wind-down reserve and
the docket-completion estimate `$25`–`$40`, exact decimal arithmetic models
the current hold closing at `$102.6267249999999997`. At the conservative
`$60 = $20 + $40` threshold, three further full-cost holds leave
`$61.1818734999999997`, while a fourth leaves
`$47.3669229999999997`; on that model (A)-proceed must therefore start no
later than 7.7. At the optimistic `$45 = $20 + $25` threshold, four further
holds remain fundable, placing the last start at 7.8. Independently of docket
completion, five further full holds after the current one leave
`$33.5519724999999997`; the sixth leaves
`$19.7370219999999997` and enters the reserve. These are arithmetic
projections, not a reset-versus-proceed policy. The exact inputs, assertions,
and frozen printout are at `tmp/execute/hold_economics.py` and
`tmp/execute/hold_economics_7.3.txt`.

## L195

### (a) Restatement in my own words

For the shortcut Collatz map \(T\), the row defines a fresh exact evaluator for
window endpoint data over
\[
U_{\rm PRIMARY}=\{x,x+1,x-1,x+3,3x+1\}.
\]
It claims exact symbolic handling of \(\log_2 3\), exact s1/s2/s2a schedules,
no floating-point computation on any claim-bearing path, and MATCH-EXACT
agreement with L167's runtime-imported evaluator on a fixed battery of 371
seeded windows and 192 family windows. It additionally checks the affine
endpoint identity on each compared random window and claims that these facts
warrant the door-2 response instrument.

### (b) Audit-checklist verdicts

Canonical modes, in the checklist's own wording:

1. **“almost all” quietly upgraded to “all”: not applicable.** The finite
   agreement subclaim identifies its 371 and 192 windows and explicitly denies
   agreement outside the battery. The separate skip explanation is false on
   clean skipped endpoints, but it is not an almost-all-to-all upgrade.
2. **induction that presupposes termination: no failure found.** The endpoint
   identity is induction on an already finite integer \(k\); it assumes no
   Collatz termination.
3. **probabilistic or averaging heuristics presented as proofs: no such
   inference found.** Pseudorandomness selects a fixed finite corpus rather
   than supporting a probability conclusion. The use of a float in that
   selection is nevertheless an explicit statement-level defect below.
4. **circular use of a statement equivalent to Collatz: not applicable.** The
   finite window computations do not assume global convergence.
5. **exceptional sets dropped from density arguments: not applicable.** There
   is no density inference. The skipped windows are counted, though their
   stated `nu2(0)` rationale is overbroad.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not applicable.** The evaluated starts and endpoints
   are ordinary positive integers.
7. **finite verification (~2^71) cited as more than base-case coverage: no
   failure on the narrow finite claim.** The Scope paragraph expressly says
   that the battery asserts nothing about untested windows. The
   “mechanical-gate duty” consequence cannot be read as universal evaluator
   correctness; on that stronger reading it would be unsupported.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** Every tested window uses the stated map \(T\).

Named patterns, with their checklist titles unchanged:

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   no such upgrade found in the finite agreement clause.** The implementation
   identities are proved algebraically, not inferred from the test grid. The
   s2/s2a parameter domain is instead missing an integrality fence.
3. **Consequence sentences are claim surfaces: narrow reading only.** The
   sentence that door-2 verdicts “stand on” this instrument is supported as a
   provenance statement. It is not established as a theorem that the finite
   battery makes every untested response correct; the report rejects that
   stronger reading rather than crediting it.
4. **Sequence quantifiers carry inventory bounds in the claim text: no
   inventory drift found for the finite battery.** The code handles finite
   nonnegative integer \(k\). However, the schedule clauses omit the parameter
   condition needed to make s2/s2a integer-valued.
5. **Reproducibility notes are claims: failure found.** All three author
   commands reran and printed the advertised 12/17/6 checks, but L195's
   evidence note and statement say that floats occur nowhere on a
   claim-bearing path. Frozen `L195/evidence/main.py:258` executes
   `rng.random() < 0.5` to choose the members of the claimed 371-window
   corpus. The reproducibility statement is false even though the rerun is
   deterministic on this interpreter.
6. **Verdict words spelled in full: satisfied in this report.** The finding is
   written `refuted-as-stated`; no ambiguous abbreviation is used.
7. **Certified-bracket functions fail loudly: satisfied.** The independent
   leg re-proved \(2^{84}<3^{53}\) and \(3^{306}<2^{485}\), then forced
   `_cmp_L3_to_frac` beyond `_POW_BIT_CAP`; it raised `OverflowError` rather
   than returning a cap artifact.
8. **A harness leg with no failing input is decoration: satisfied.** Every
   keeper leg prints its failure condition. Leg A additionally mutates one odd
   count by \(+1\) and confirms that the comparator rejects it.

Under the pointed-elsewhere evidence-tests-its-own-clauses discipline, the
float clause has no valid green leg: the primary evidence contradicts that
clause on the very line selecting the corpus. The orbit-ensemble
dedupe-before-testing discipline does not apply because L195 makes no
statistical significance claim.

### (c) Weakest steps re-derived

1. **Core window data, by a disjoint primitive.** Instead of either frozen
   evaluator's forward orbit list, Leg A maintains
   \[
   2^i x_i=A_i x_0+c_i.
   \]
   If bit \(i\) of the divisible numerator is even, \((A,c)\) is unchanged;
   if it is odd, \((A,c)\mapsto(3A,3c+2^i)\). Hence parity, odd count,
   nonnegative remainder, and \(x_k=(A_kx_0+c_k)/2^k\) follow by affine
   composition. Endpoint valuations are computed by repeated division rather
   than the frozen bit trick. This route agreed exactly on 898 newly generated
   nonsingular windows, reaching 335-bit starts and \(k=130\). Thus the
   finite MATCH-EXACT core survived the strongest mathematically disjoint
   recomputation.
2. **Schedule boundary.** For s1, monotonicity of
   \(2^{Kq'}\le x^{p'}\) permits a doubling bound followed by exact binary
   search. It agreed in 1,944 cases, including 57 exact equalities and
   333-bit starts. For s2/s2a, however, the formulas are not schedules without
   an integrality restriction: \(x=3,c=1/3\) gives \(k=2/3\), and with
   \(a=5\) gives \(17/3\). Neither is a valid iterate count. The statement
   supplies no domain restriction that removes this witness.
3. **Random-corpus custody and skip rule.** Leg D emulates the author's
   `random() < 1/2` decision by comparing the exact 53-bit numerator with
   \(2^{52}\), consuming the same two MT19937 words without creating a float.
   It recovers all 29 skipped attempts. Sixteen end at 1, but thirteen end at
   2 and have every endpoint form defined. In particular attempt 18 has
   \((x_0,k,m)=(392,37,4)\), first hits 1 internally at index 20, and ends at
   2; its endpoint \(x-1\) reads are 391 and 1, never 0. The endpoint-only
   calculus therefore does not justify skipping this window to avoid
   `nu2(0)`. All thirteen clean skipped windows agree when actually compared,
   so this is a false coverage rationale rather than a hidden field mismatch.

### (d) Strongest attack

The strongest attack was a source-level audit of the exact
“floats appear nowhere on a claim-bearing path” clause, not another rerun of
the author's assertions. It succeeded: the AST and source line independently
identify `rng.random() < 0.5` at frozen
`L195/evidence/main.py:258`. That floating-point comparison decides whether
each seeded start is odd or even, hence decides the finite member set whose
count and agreement are claim content. The attack therefore did not fail; it
produced a direct counterexample to an explicit statement clause. Leg D's clean
skip witness and Leg B's missing s2 integrality fence are independent secondary
findings.

### (e) Dependency check

The pinned card declares `depends_on: []`, so the formal dependency check
passes vacuously. L167 supplies the comparison object whose agreement is the
content; L195 does not consume L167's no-certificate theorem as a premise.
Under the conservative alternative reading that runtime use of L167's
evaluator is load-bearing consumption, the sanctioned live-ledger command
`git show main.collatz:math/lemmas.md` shows L167 `proved`, tier 1, with no
`standing: stale` mark, so (e) also passes on that reading. This dependency
result does not repair L195's own false clauses.

**Provisional verdict pending whole-batch filing: refuted-as-stated.** The
decisive witness is the float on the random-battery selection path. The finite
field agreement itself survived the independent affine reproduction.

## L196

Open for the dependency-ordered continuation. The pinned author evidence has
been rerun and printed all 17 advertised checks, but the required independent
mathematical attack and (a)–(e) section are not yet filed. Because L196 cites
L195 batch-internally, its final (e) verdict must account for L195's
`refuted-as-stated` result.

## L200

Open for the dependency-ordered continuation. The pinned author evidence has
been rerun and printed all 6 advertised checks, but the required independent
mathematical attack and (a)–(e) section are not yet filed. Because L200 cites
L195 batch-internally, its final (e) verdict must account for L195's
`refuted-as-stated` result.

## Verdicts

Verification order is L195 first, then L196 and L200; there is no citation
cycle. L195 is provisionally **refuted-as-stated**. L196 and L200 have no filed
verdict yet. The batch report is therefore still a draft, no verdict radio has
been sent, and the live dependency rows must be re-read when the whole report
files.
