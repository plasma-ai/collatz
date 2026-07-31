---
name: report
desc: Frozen-commit adversarial verification report for the four-lot G2-prime docket.
tags: [verification, g2_prime]
sources: []
created: 2026-07-31T03:46:35Z
updated: 2026-07-31T03:46:35Z
---

# report

- **Vehicle:** `main.collatz.g2p.verify_g2p_pool6`
- **Branch:** `main.collatz.g2p.verify_g2p_pool6`
- **Frozen branch:** `main.collatz.g2p`
- **Pinned commit:** `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`
- **Frozen page/code tree read:**
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/evidence/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/evidence/main.py`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/evidence/util/parity_transfer.py`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/evidence/util/independent_check.py`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/evidence/output/parity_transfer.json`

## Independence

The four isolation facts, including the one failed entry check and its
resolution, are:

1. **Committed-clean / no merge.** The first PREPARE printed one foreign
   uncommitted node-seed edit,
   `.fractal/main.collatz.g2p.verify_g2p_pool6/scripts/test.sh`; no mission work
   was performed over that breach. The next PREPARE printed `working tree
   clean`. Cause probes showed that the loop's mechanical auto-commit
   `cfd03d9c560ed0481882fc13284c3906ac9c95e6` had swept exactly that
   commissioning-side, read-only seed script into this branch. The file
   contains no artifact or adjudication bytes. Both PREPARE runs printed no
   `MERGE_HEAD`, no conflict marker, and
   `git log --merges main.collatz.g2p..HEAD` printed no merge commit. This is the
   recorded proceed-through case; all mathematical reads below bypass the
   branch worktree.
2. **Merge-base.** Both the recorded reference and the current command
   `git merge-base HEAD main.collatz.g2p` printed
   `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`; it did not move.
3. **Pin resolution.**
   `git cat-file -e 2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50^{commit}`
   succeeded.
4. **Frozen read.**
   `git archive 2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50 math/spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law`
   extracted the six files listed in the header into node scratch. Their
   SHA-256 values were recorded before execution. No lot byte was read from a
   working-tree `math/` path.

Two auto-wired subscriptions (`main.collatz.g2p` public/outbox) were found at
initialization and removed before any feed listing or read. The subscription
table was empty at the first PLAN, at EXECUTE entry, and immediately before
this filing; no subscription was added.

The inbox initially contained no rows. The pre-filing metadata-only listing
showed one arrival: UUID `143BA9B4`, sender `main.collatz.g2p`, priority 7,
subject `Re: breach resolved - proceeding`. It was not a KILL/STOP subject and
was not opened, replied to, or acted on. Inbox UUID log: `143BA9B4` (unopened).

## Harness index

- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot1_parity_transfer/README.md`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot1_parity_transfer/verify.py`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot1_parity_transfer/run_all.sh`

Exact rerun from the worktree root:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot1_parity_transfer/run_all.sh
```

The run is command-line bounded: every depth word through length 10, 4,096
fixed-seed random representatives of at most 256 bits plus deterministic
boundary families, and finite carrier/lift censuses. It uses Python
arbitrary-precision integers only, with no floats. The printed run is preserved
at
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/harness_run.log`.

The author's route uses five `P/Q` macro words and modular inversion, followed
by a second implementation that scans correction candidates. The verifier's
reproduction route instead enumerates all binary depth prefixes, computes
canonical representatives by repeated modular halving, and constructs the
correction one divisibility bit at a time. It neither imports nor executes an
author module. The finite uniqueness subcheck does scan candidates, but that
subcheck is not the disjoint reproduction leg.

The legs and their concrete red inputs are:

- direct transfer and parity: flipping the bit at depth word `(1,1,1)` exits 1;
- carrier census: removing sorted row `(2,2,15,3,16,1)` leaves 159 rows and
  exits 1;
- odd-representative sweep: changing the result at
  `(b,D,H,d,d_next)=(1,1,2,1,1)` fails exact equality with the direct
  recurrence;
- lift uniqueness: the analytic class `(A,P',e)=(4,9,2)` must have
  `(j,j_hat)=(0,4)`; changing either value fails both construction and
  exhaustive uniqueness;
- twin/dead-cylinder checks: word `(1,1,1)` and cell
  `(d,D_next mod 2,b mod 16)=(1,0,5)` are explicit checked inputs;
- nonclosure: altering either exact witness pair in the strongest-attack
  section fails its state, key, or output-residue assertion.

The aggregate script first requires the unmutated run to pass, then runs the
two mutations as separate processes and requires both nonzero results.

## Lot 1 (parity_transfer_law) — restatement

The page works only on the filed gap-one depth alphabet
`d_N,d_{N+1} in {1,2}`. Its exact state convention is

\[
D_{N+1}=D_N+d_N,\qquad
H_{N+1}=H_N+1+d_{N+1},\qquad
C_{N+1}=3^{d_N}C_N+2^{H_N}.
\]

Put \(P_N=3^{D_N}\), \(Q_N=2^{H_N}\), and let \(b_N\) be the unique
representative in \(0<b_N<P_N\) of \(C_NQ_N^{-1}\pmod {P_N}\). For
\(e=1+d_{N+1}\), \(P'=3^{D_{N+1}}\), and
\(A=3^{d_N}b_N+1\), let \(j\) and \(\hat j\) be the least nonnegative
solutions of

\[
A+jP'\equiv0\pmod {2^e},\qquad
A+\hat jP'\equiv0\pmod {2^{e+1}}.
\]

The asserted transfer is

\[
b_{N+1}=\frac{A+jP'}{2^e},\qquad
b_{N+1}\bmod2=\frac{\hat j-j}{2^e}.
\]

Thus the extra lift bit is exactly the next representative's parity. It is
determined by the compressed 160-row key
\[
(d_N,d_{N+1},b_N\bmod 2^{e+1},
  D_{N+1}\bmod\operatorname{ord}_{2^{e+1}}(3)),
\]
and hence by the fixed, redundant key
\((d_N,d_{N+1},b_N\bmod16,D_{N+1}\bmod4)\).

The negative clause is also part of the lot: this fixed key determines one
parity bit but is not a Markov state for the next fixed key. Recovering
\(b_{N+1}\bmod16\) uniformly requires numerator data modulo
\(2^{e+4}\), hence additional bits of \(b_N\) and the corresponding higher
phase of \(3^{D_{N+1}}\). Repeated exact lookahead therefore consumes growing
2-adic precision. This is a statement about the displayed residue carrier; it
is not a theorem that every conceivable finite encoding or automaton is
impossible.

The page additionally asserts the minus-lane formula obtained by replacing
\(+1\) with \(-1\), parity complementation between plus and twin canonical
representatives, the four-cell all-odd dead-cylinder table cited by its
evidence, and exact reproducibility of its five-word 1,610-transition run. The
rung being graded is a candidate proof, not a proved claim card.

## Lot 1 (parity_transfer_law) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: pass.** The proof is a pointwise modular
  calculation over the explicitly stated depth alphabet; it uses no density
  assertion.
- **Induction presupposing termination: not applicable.** There is no
  termination argument or induction over an orbit lifetime.
- **Probabilistic/averaging heuristic as proof: pass.** The fixed-seed sweep is
  attack evidence only; the universal result follows from the exact
  congruence and bound.
- **Circular use of a Collatz-equivalent statement: pass.** The transfer proof
  uses only its displayed recurrence and unit arithmetic modulo powers of 2
  and 3.
- **Dropped exceptional sets: pass.** The domain is fenced to gap one,
  \(d\in\{1,2\}\), and \(0<b_N<P_N\). The excluded zero residue is impossible
  for the filed recurrence and is not silently reintroduced.
- **2-adic conjugacy misuse: pass.** Only finite congruences are used. No
  shift-space property is transported to positive integers.
- **Finite verification overreach: pass.** The 1,610 transitions are not used
  to infer the formula. The 160-row statement is itself finite and was
  exhaustively reproduced; universality of the transfer is proved
  algebraically.
- **Relaxed/averaged convergence standing for an orbit: not applicable.** No
  convergence assertion occurs.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No
  axiom-system extension or model-class classification is used.
- **Finite instances asserted uniform over an infinite family: pass.** The
  bound \(0<(A+jP')/2^e<P'\) and the lift argument are symbolic in
  \(D_N,H_N,C_N\); the samples are explicitly evidence, not the warrant.
- **Consequence sentences: pass, with scope fence.** The extra-bit parity,
  parity-preservation criterion, fixed-carrier consequence, twin
  complementation, ghost failure, and nonclosure sentence were attacked
  separately. The last sentence warrants only failure of this carrier to
  close; reading it as impossibility of every alternative finite encoding
  would exceed the proof.
- **Sequence inventory bounds: pass.** Every universal statement here carries
  the gap-one and depth-\(\{1,2\}\) inventory. No conclusion is exported to
  unrestricted depth words.
- **Reproducibility notes: pass.** From extracted committed bytes,
  `/Users/aturner/.pyenv/versions/plasma/bin/python main.py` printed exactly:
  `PARITY TRANSFER PASS: 5 words, 1610 exact law transitions`,
  the artifact line, the independent 1,610-transition line, and
  `EVIDENCE PASS`; exit 0. The regenerated JSON contains 1,610 twin checks,
  1,610 low / 0 high lift states, and mutation totals 857 (deleted deposit) and
  566 (old conductor), with both mutations nonzero on every word. The verifier
  used Python 3.13.12.
- **Full verdict spelling: pass.** The verdict is carried once in the final
  section below.
- **Certified brackets fail loudly: not applicable.** Neither implementation
  uses floating-point brackets, iteration-certified enclosures, or logarithmic
  decisions.
- **Harness leg with no failing input: pass.** Both forced mutations exit 1,
  and every additional leg has a concrete red input in the harness index.

## Lot 1 (parity_transfer_law) — weakest steps

1. **Canonicality of the quotient.** From
   \(C_N\equiv Q_Nb_N\pmod {P_N}\), multiplying by \(3^{d_N}\) and adding
   \(Q_N\) gives \(C_{N+1}\equiv Q_NA\pmod {P'}\). Since
   \(Q_{N+1}=2^eQ_N\), the next residue is \(A2^{-e}\pmod {P'}\).
   Oddness of \(P'\) gives a unique \(j\in[0,2^e)\). Moreover
   \(0<A<P'\), so
   \[
   0<A+jP'<2^eP'.
   \]
   The quotient is therefore an integer strictly between 0 and \(P'\), not
   merely a congruent value. This closes the most likely representative-range
   error.
2. **Lift bit and carrier count.** Because \(P'\) is a unit modulo
   \(2^{e+1}\), the lifted correction is unique and has the form
   \(\hat j=j+\eta2^e\), \(\eta\in\{0,1\}\). Dividing its congruence by
   \(2^e\) shows \(b_{N+1}+\eta P'\) is even; oddness of \(P'\) gives
   \(b_{N+1}\equiv\eta\pmod2\). For \(d_{N+1}=1\), the needed modulus/order is
   \(8/2\), giving \(2\cdot8\cdot2=32\) rows. For \(d_{N+1}=2\), it is
   \(16/4\), giving \(2\cdot16\cdot4=128\) rows. Total: 160. Exhausting every
   depth prefix through length 10 realizes all 160 compressed rows and all 256
   redundant fixed keys, so “exactly” is not hiding unrealizable cells.
3. **Nonclosure and precision growth.** To know
   \(b_{N+1}\pmod {2^r}\), the numerator before division by \(2^e\) must be
   known modulo \(2^{r+e}\). Thus a uniform computation needs \(b_N\) and the
   conductor phase at that higher modulus. Recursing through letters
   \(e_1,\ldots,e_k\) raises the straightforward input precision from \(r\) to
   \(r+\sum_i e_i\); here every \(e_i\ge2\). The exact pairs in the strongest
   attack show separately that omitted representative bits and omitted phase
   bits really can change the next mod-16 residue. Special states such as
   \(j=0\) may need less data; the valid reading is a uniform carrier
   requirement, not per-state minimality.

The neighboring ensemble-dedup discipline does not bite: no significance claim
over an orbit ensemble is made. The neighboring own-clause evidence discipline
does identify a coverage weakness at the pin: the author gate checks the
one-bit law and carrier but contains no red-capable nonclosure witness. The
analytic argument above closes the logic, and the independent harness supplies
two such witnesses; that keeper leg should be adopted before any promotion.

## Lot 1 (parity_transfer_law) — strongest attack

The strongest attack targeted the negative clause. If the fixed carrier were a
closed state, two filed recurrence states with the same fixed key and the same
next depth would have the same \(b_{N+1}\bmod16\). Exhaustive prefix search
found the opposite, in two factor-isolating ways:

- **Representative precision.** The transition words `(2,1,2,1,1)` and
  `(1,1,2,1,1,1)` have respective source states
  \[
  (D,H,C,d,b)=(5,7,95,1,52),\quad(5,9,413,1,100)
  \]
  and destinations
  \[
  (6,9,413,1,586),\quad(6,11,1751,1,622).
  \]
  Both source transitions have fixed key `(1,1,4,2)` and the same higher
  conductor phase \(D_{N+1}\equiv6\pmod {16}\), but the source
  representatives are \(52\) and \(36\pmod {64}\). The next residues are
  \(10\) and \(14\pmod {16}\), while both parity bits are 0.
- **Conductor precision.** The transition words `(1,1,2)` and
  `(1,1,1,1,1,1,2)` have source states
  \[
  (1,2,1,1,1),\quad(5,10,781,1,1)
  \]
  and destinations
  \[
  (2,5,7,2,5),\quad(6,13,3367,2,365).
  \]
  Both transitions have fixed key `(1,2,1,2)` and source representative
  \(1\pmod {128}\), but their higher conductor phases are 2 and 6 modulo 32.
  The next residues are \(5\) and \(13\pmod {16}\), while both parity bits are
  1.

These are counterexamples to closure of the fixed key, exactly as the page
claims, rather than counterexamples to the page. They also prevent the
precision sentence from being a merely algorithmic pessimism.

The remaining attacks likewise failed to break the result. The disjoint
reproduction checked 2,040 exact filed-recurrence transitions and 20,184
additional algebraically admissible odd-representative hops. It generated all
160 carrier rows with the same canonical digest as the frozen artifact,
re-derived 2,040 twin transitions and the four dead-cylinder cells, and found a
unique lift in all 160 relevant cells plus 170 all-residue
degenerate/boundary classes. The hand instance
\((A,P',e)=(4,9,2)\) gives \(j=0,\hat j=4,b_{N+1}=1,\eta=1\), agreeing with
both algorithms.

## Lot 1 (parity_transfer_law) — dependency check

The live-ledger command at filing was:

```sh
CURRENT_BRANCH=$(git branch --show-current)
git show "${CURRENT_BRANCH%.*}":math/lemmas.md
```

The compact output and pin-to-live hashes are preserved at
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/dependency_check.log`.
Every row mentioned on the frozen PT page is byte-identical between the pin and
the live parent ledger, so no dual reading is needed.

The transfer proof itself consumes no external claim: it is the displayed
integer recurrence, a representative bound, and unit arithmetic. On the
conservative reading that the sign/twin context is also premise-bearing, the
live rows are L146 proved/tier 1, L147 proved/tier 1, L260 proved/tier 2, L261
proved/tier 2, and L683 proved/tier 1, all without a stale mark. L34
proved/tier 1 is the ghost identification target; the concrete failure used
here is independently checked as \(2\cdot6\ne3\cdot4+1\). The parent L528 row
is open and is the target whose lead houses this page, not a premise. The
stabilization door, `band_to_digit_transfer`, and
`all_odd_archimedean_budget` are downstream/context links, not inputs to the
transfer proof. L545 is tier 0 but is not cited or consumed here. Thus no
load-bearing citation is below tier 1 or stale.

## Lot 1 (parity_transfer_law) — verdict

**refutation-failed.** The transfer identity, lift uniqueness, 160-row
compressed carrier, exact one-hop state, twin/dead-cylinder consequences, and
the fixed-carrier nonclosure clause survived the exhibited attacks. The
negative clause is warranted only in its stated carrier-specific sense; no
general finite-automaton impossibility or downstream G2-prime kill is obtained.
This verifier asserts no tier move: the frozen lead remains author-recorded
until the commissioning chain grades and adopts the report and keeper leg.
