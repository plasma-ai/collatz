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
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/evidence/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/evidence/main.py`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/evidence/_index.md`
  - `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50:math/spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/evidence/main.py`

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

Before lots 2–3 were read, the third PREPARE repeated all four isolation
commands: `git status` was committed-clean with no `MERGE_HEAD`, conflict
marker, or merge commit; `git merge-base HEAD main.collatz.g2p` again printed
the unmoved pin `2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`;
`git cat-file -e` resolved that commit; and `git archive` listed the frozen
lead tree. EXECUTE then made a fresh, narrower archive of only
`all_odd_archimedean_budget/` and the notation-only `parity_transfer_law/`,
whose inventory is preserved at
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/frozen_inventory.txt`.
No working-tree `math/` byte was read. The subscription table printed `[]` at
PLAN and EXECUTE entry. The only inbox row was still unopened UUID `143BA9B4`;
there were no new arrivals.

Before lot 4 was read, the fourth PREPARE again printed a committed-clean
worktree, no `MERGE_HEAD`, conflict marker, or merge commit; the merge-base
against `main.collatz.g2p` was still the unmoved pin; `git cat-file -e`
resolved the pin; and `git archive` listed the frozen
`shift_coordinate_constant2_kill/` tree. EXECUTE extracted only that tree into
fresh node scratch; its three-file inventory is
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/frozen_inventory.txt`.
The subscription table printed `[]`. The sole inbox row remained unopened UUID
`143BA9B4`, with no new arrival. No working-tree `math/` byte or post-freeze
successor lead was read.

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
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/prev/80_2_execute_complete/harness_run.log`.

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

Lot 2 additions:

- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/README.md`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/verify.py`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/run_all.sh`

Exact rerun:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/run_all.sh
```

The command bounds the exhaustive word search at length 10 and uses integers
only. Its final printed run is
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/lot2_harness.log`.
The author's route evaluates 32 abstract residue cells with modular inverses;
the disjoint route enumerates every true depth word, advances exact
\((D,H,C)\), and computes canonical representatives by repeated modular
halving. It realizes all 64 phase-resolved odd cells and checks 128 true
transitions before projecting. The `flip-cell` mutation changes concrete cell
\((1,0,1)\); `phase-dependent` changes only phase-resolved cell
\((1,2,1,d'=2)\). Both exit nonzero.

Lot 3 additions:

- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot3_m2_margin_bound/README.md`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot3_m2_margin_bound/verify.py`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot3_m2_margin_bound/run_all.sh`

Exact rerun:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot3_m2_margin_bound/run_all.sh
```

The command explicitly bounds \(n\le14\), \(D_0\le24\), and
\(0\le m_0\le8\); it uses integers and `Fraction` only in every logical
comparison. Its final printed run is
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/lot3_harness.log`.
The author follows one pinned onset; the disjoint route enumerates the full
abstract word space on the stated finite grid and compares powers of 2 and 3.
The `constant-minus-one` mutation fails on an actual all-odd supercritical
segment at \((D,H,C,d,b)=(14,22,4483901,2,4691627)\); the
`drop-endpoint-shift` mutation makes its true \(H\)-ledger fail. Both exit
nonzero.

Lot 4 additions:

- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot4_r3_constant2_kill/README.md`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot4_r3_constant2_kill/verify.py`
- `.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot4_r3_constant2_kill/run_all.sh`

Exact rerun:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot4_r3_constant2_kill/run_all.sh
```

The command-line bounds are depth-word length \(12\), forced depth-2 attack
length \(64\), sustaining depth \(6\), \(0\le M\le8\), and
\(1\le v\le9\). It uses arbitrary-precision integers and `Fraction` only.
The final printed run is
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/lot4_harness.log`.

The author uses one random 1536-bit truncated word, random constructed
sustaining points and capital states, and three selected multipliers per
denominator. The disjoint route enumerates every true depth prefix through
length 12 using repeated modular halving, compares complete finite sustaining
truth tables, and decomposes the complete rational-tail digit automaton for
every \(3^v\) in the bound. It also forces the exact integer recurrence from
all 4,062 enumerated odd sources, the opposite direction from the reverse
construction.

The pinned twin witness uses word `(1,1)`:
\((P_N,b,b^-,P_{N+1})=(3,1,2,9)\), hence
\((u,u^-) = (-4/9,-5/9)\), while the frozen page's right side is \(2/9\).
The harness finds the same mismatch on all 8,188 tested states. Its three
mutations are also discriminating: `renewal-plus` fails on `(word,d') =
((1,1),1)`; `offset-m-plus-two` fails on
\((M,s,u)=(0,2,8\bmod128)\); and `group-exponent-minus-one` fails at \(v=2\).
The aggregate requires all three mutation processes to exit nonzero.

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
  `python3 main.py` printed exactly:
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

## Lot 2 (all_odd_archimedean_budget (M1)) — restatement

The map convention is the same filed gap-one corner as lot 1:
\(d_N,d_{N+1}\in\{1,2\}\),
\[
D_{N+1}=D_N+d_N,\qquad
H_{N+1}=H_N+1+d_{N+1},\qquad
C_{N+1}=3^{d_N}C_N+2^{H_N},
\]
with \(b_N=[C_N2^{-H_N}]_{3^{D_N}}\) the positive canonical
representative. Restrict to odd \(b_N\). For each source cell
\[
(d_N,\ D_{N+1}\bmod2,\ b_N\bmod16)
\]
the clause classifies which of \(d_{N+1}=1,2\) makes \(b_{N+1}\) odd.
It asserts the displayed both/only-1/only-2/dead table, a
\([2,2,2,2]\) split in each of its four blocks, and the load-bearing
projection assertion that the two mod-4 conductor phases over each parity
always agree.

The two labeled numerical results are:

- (M1a) the 32 uniform carrier cells have offspring histogram
  \(0^8,1^{16},2^8\), hence mean exactly \(1\), called “exactly critical”;
- (M1b) each next-depth letter is admitted by exactly 16 cells, called
  “exactly depth-symmetric.”

The clause also makes explicit dynamical consequence claims: the mean-one
census is said to be why no bounded-horizon forcing lemma can exist and why
survival is not sustainable, while depth symmetry is said to prevent the
parity constraint from supplying a deep-letter bias. Those sentences are part
of the audited surface under the consequence-sentence rule. Clause (H), its
measurements, extinction narrative, bricks, and the composite are outside this
lot.

## Lot 2 (all_odd_archimedean_budget (M1)) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: pass for the finite census.** All 64
  phase-resolved odd source cells, hence all 32 projected cells, were realized
  by actual integer recurrence states and checked.
- **Induction presupposing termination: not applicable.** No induction or
  termination premise enters the one-hop table.
- **Probabilistic or averaging heuristic as proof: fail on the consequence
  sentences.** Mean offspring under uniform weighting of source cells is not a
  branching-process law or an invariant state-occupation measure. It cannot
  decide infinite survival or long-run letter density.
- **Circular use of a Collatz-equivalent statement: pass.** The census uses
  only finite recurrence and congruence calculations.
- **Exceptional sets dropped from density arguments: pass for the census;
  fail for its dynamical reading.** No residue cell is omitted, but no theorem
  makes actual tail visits uniform over those cells.
- **2-adic conjugacy misuse: pass for the one-hop table.** It is a finite
  integer calculation. The dynamical consequence instead fails earlier
  because the carrier omits destination residues.
- **Finite verification overreach: fail only in the stated infinite
  consequence.** Finite exhaustion legitimately proves a finite table; it
  does not prove an assertion about every horizon of an unclosed carrier.
- **Relaxed/averaged convergence standing for the actual orbit: fail on
  “survival is not sustainable.”** The page itself imports lot 1's warning
  that the fixed carrier is not a closed dynamics, yet reads the uniform
  mean-one projection dynamically.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** There is no
  axiom-extension classification.
- **Finite instances asserted uniform over an infinite family: fail on the
  consequence, not the table.** The 32-cell universal quantifier is finite and
  exhausted; the inferred infinite-time uniformity has no transition theorem.
- **Consequence sentences: fail.** Two transition completions preserving every
  one-hop admission set give opposite survival and density behavior.
- **Sequence inventory bounds: pass.** The depth alphabet and gap-one corner
  are explicit. The defect is missing transition information, not a widened
  inventory.
- **Reproducibility notes: pass for M1.** A fresh, 60-second-bounded archive
  rerun printed all four \([2,2,2,2]\) blocks, the \(8/16/8\) histogram,
  mean 1, admissions \(16/16\), `ALL CHECKS PASS`, and exit 0. The illustrative
  evidence block's rounding mismatch concerns clause (X), outside this lot.
- **Full verdict spelling: pass.** The final section carries the required full
  token once.
- **Certified-bracket functions fail loudly: not applicable.** M1 uses no
  certified numerical enclosure.
- **Harness leg with no failing input: pass.** Cell \((1,0,1)\) and the
  phase-sensitive input \((1,2,1,d'=2)\) make the two seeded mutations fail.

The neighboring ensemble-dedup discipline is inapplicable because no ensemble
significance test is made. The neighboring own-clause evidence discipline
bites at the pin: the gate has red-capable legs for the census, but no leg or
argument that can distinguish the dynamical consequence from its negation.

## Lot 2 (all_odd_archimedean_budget (M1)) — weakest steps

1. **Mod-4 to mod-2 collapse.** The verifier enumerated every true depth word
   through length 10, advanced the exact \(D,H,C\) recurrence, and computed
   \(b\) by repeated modular halving rather than inversion. This realized every
   cell \((d,D_{next}\bmod4,b\bmod16)\) with odd \(b\). For each cell both
   next depths were stepped by the true recurrence. The outputs at phases
   \(r\) and \(r+2\) agreed for every \(r\in\{0,1\}\); projection is therefore
   licensed.
2. **Exact census arithmetic.** The projected blocks reproduced verbatim:
   \[
   \begin{array}{c|c|c|c|c|c}
   d&D\bmod2&\mathrm{both}&\mathrm{only}\ 1&\mathrm{only}\ 2&\mathrm{dead}\\
   \hline
   1&0&1,11&3,9&7,13&5,15\\
   1&1&7,9&1,15&11,13&3,5\\
   2&0&9,11&1,3&13,15&5,7\\
   2&1&3,13&5,11&9,15&1,7
   \end{array}
   \]
   Thus \(8\) cells have 0 children, \(16\) have 1, and \(8\) have 2:
   \((0\cdot8+1\cdot16+2\cdot8)/32=1\). Counting each admitted label gives
   \(16\) and \(16\).
3. **From one-hop counts to dynamics.** This is the first unsupported step.
   The census contains allowed labels at a source but neither
   \(b_{N+1}\bmod16\) nor its higher precision, hence no destination cell and
   no occupation law. Mean under uniform source weighting is not preserved
   along a tail. Nothing in M1a/M1b bridges that missing information.

## Lot 2 (all_odd_archimedean_budget (M1)) — strongest attack

The direct-integer reproduction did not break a single table cell. It found
64/64 phase-resolved cells using actual recurrence witnesses, checked 128 true
transitions, recovered the displayed table, and agreed with a second bounded
correction scan. The strongest attack therefore targeted the consequence
sentences rather than the verified census.

Fix all 64 phase-resolved allowed-letter sets produced by the census. Complete
the missing destination map in two ways while respecting the compulsory
coordinate update
\[
d_{\mathrm{destination}}=d',\qquad
D_{\mathrm{destination}}\equiv D_{\mathrm{source}}+d'\pmod4.
\]

- **Survival completion.** The cells \((2,0,9)\) and \((2,2,9)\) are both
  “both.” Send their depth-2 edges to each other. Send all other admitted
  edges to structurally compatible dead cells. This gives the infinite
  depth word \(2,2,\ldots\), with depth-2 density exactly 1.
- **Extinction completion.** Send every admitted edge to a dead cell having
  the required destination depth and mod-4 phase. Then every path has at most
  one edge.

Both completions have exactly the same \([2,2,2,2]\) blocks, the same
\(8/16/8\) offspring histogram, mean 1, and \(16/16\) letter counts. They
differ only in the destination data M1 does not record. These are not offered
as Collatz orbits; they are countermodels to the claimed **entailment** from
the carrier statistics. They show that the exact census alone implies neither
the absence of a bounded horizon, nor unsustainable survival, nor absence of a
deep-letter bias. An additional exact transition/occupation theorem would be
needed.

This attack is executable in
`.fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/verify.py`;
the exact rerun is in the Harness index. It checks the survival completion for
64 horizons and proves by inspection of every completed edge that the
extinction completion has no path of length two.

## Lot 2 (all_odd_archimedean_budget (M1)) — dependency check

The filing-time command was:

```sh
git show main.collatz.g2p:math/lemmas.md
```

The compact row audit and pin/live hashes are preserved at
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/dependency_check_lots2_3.log`.
Every relevant row is byte-identical at the pin and live parent; none is stale.
The rows named on the frozen budget page are L34 proved/tier 1 (ghost context),
L260 and L261 proved/tier 2 (periodic-core fences), L528 open (the target),
L545 proved/tier 0 (an aggregate-method prohibition, context only), L582
proved/tier 1 (finite-completion boundary context), and L683 proved/tier 1
(twin context). None is a premise of the M1 table. On the conservative
foundations reading, L325 is proved/tier 1 and L146/L147 are proved/tier 1.

The only imported mathematical object is PT's notation and one-hop law. Lot 1
was verified before this lot, with no citation cycle; moreover the disjoint M1
leg recomputes every transition directly from \(D,H,C\), so the census does
not ride on an unverified PT implementation. The tier-0 L545 row is not
consumed. The in-flight correction to clause (H)'s measurements is outside
this lot and changes no row above, so no dual reading is needed.

## Lot 2 (all_odd_archimedean_budget (M1)) — verdict

**refuted-as-stated.** The finite results themselves survived: the mod-4
collapse, every table entry, mean offspring exactly 1 under uniform carrier
weighting, and exact \(16/16\) depth symmetry are correct. The clause
nevertheless asserts that these facts explain the impossibility of a bounded
horizon, unsustainable survival, and inability to supply a deep-letter bias.
The two opposite transition completions show those conclusions are not
entailed, and the page supplies no missing transition or occupation theorem.
This is a consequence-surface and averaging-overreach failure, not a
counterexample to the finite census. No tier action is taken here.

## Lot 3 (all_odd_archimedean_budget (M2)) — restatement

At an anchor \(N_0\) in the same depth-\(\{1,2\}\) corner, write
\(d_i=d_{N_0+i}\) for \(0\le i\le n\) and
\[
S=\sum_{i=0}^{n-1}d_i,\qquad
p=\frac{\#\{0\le i<n:d_i=2\}}n=\frac Sn-1.
\]
Put
\[
m_0=\lfloor D_{N_0}\log_2 3\rfloor-H_{N_0}.
\]
After \(n\) hops the exact ledgers are asserted to be
\[
D_{\rm end}=D_{N_0}+S,\qquad
H_{\rm end}=H_{N_0}+n+S-d_0+d_n.
\]
If the endpoint is Archimedean-supercritical,
\(3^{D_{\rm end}}>2^{H_{\rm end}}\), then
\[
p>
\frac{2-\log_2 3}{\log_2 3-1}
-\frac{m_0+2}{(\log_2 3-1)n}.
\]
The constant is asserted as
\[
p^*=\frac{2-\log_2 3}{\log_2 3-1}
=0.7095112913514\ldots.
\]
The working contrapositive says that if every realized prefix density stays
at most \(p^*-\varepsilon\), the run cannot have more than
\[
\frac{m_0+2}{(\log_2 3-1)\varepsilon}
\]
hops. Clause (H), all empirical ceilings, and the composite are outside this
lot.

## Lot 3 (all_odd_archimedean_budget (M2)) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: pass.** The derivation is symbolic for
  every finite window in the stated alphabet.
- **Induction presupposing termination: not applicable.** It is a one-window
  endpoint inequality.
- **Probabilistic or averaging heuristic as proof: pass.** No distributional
  premise is used; the density is the exact count in one word.
- **Circular use of a Collatz-equivalent statement: pass.** Only the displayed
  ledgers and endpoint power inequality enter.
- **Exceptional sets dropped from density arguments: pass.** The argument
  handles both endpoint letters and uses the worst case
  \(d_n-d_0\ge-1\).
- **2-adic conjugacy misuse: not applicable.** No 2-adic transport occurs.
- **Finite verification overreach: pass.** The finite search is adversarial
  evidence only. Universality comes from the algebraic derivation.
- **Relaxed/averaged convergence standing for the actual orbit: not
  applicable.** M2 makes no convergence or extinction assertion.

Named patterns:

- **Model-class transport instead of entailment: not applicable.**
- **Finite instances asserted uniform over an infinite family: pass.** The
  constant is independent of \(n,D_0,H_0\) because the proof retains all of
  them symbolically.
- **Consequence sentences: pass.** The displayed contrapositive is a weaker
  consequence of the strict direct inequality; it does not consume clause
  (H).
- **Sequence inventory bounds: pass.** The imported corner convention has
  every driving depth in \(\{1,2\}\), exactly what licenses
  \(p=S/n-1\). No claim is made for depths \(3+\).
- **Reproducibility notes: pass for M2.** The fresh author gate exited 0 and
  printed its pinned \(m_0=51\) application. Its illustrative (X) block writes
  `0.521551...` while the formatter prints the correctly rounded `0.521552`;
  that display mismatch is outside M2 and is not consumed.
- **Full verdict spelling: pass.** The final section carries the required full
  token once.
- **Certified-bracket functions fail loudly: pass in the independent leg.**
  Rather than trust a capped approximation, it certifies both rational
  endpoints by exact comparisons of \(3^q\) with \(2^p\); no cap artifact can
  be returned.
- **Harness leg with no failing input: pass.** The actual segment with
  \(m_0=0,n=4,S=5\) rejects \(m_0+1\), and the same segment rejects omission
  of the endpoint shift.

The neighboring dedup discipline is inapplicable. The pin's author gate tests
only one numerical application of M2, not the universal derivation; the
independent keeper leg supplies red-capable coverage of the algebraic clauses.

## Lot 3 (all_odd_archimedean_budget (M2)) — weakest steps

1. **Shifted \(H\)-bookkeeping.** Summing
   \(D_{k+1}-D_k=d_k\) for \(k=0,\ldots,n-1\) gives
   \(D_{\rm end}=D_0+S\). Summing
   \(H_{k+1}-H_k=1+d_{k+1}\) gives
   \[
   H_{\rm end}=H_0+n+\sum_{k=1}^n d_k
   =H_0+n+S-d_0+d_n.
   \]
   Twenty-four exact all-odd recurrence segments were checked. Dropping the
   endpoint shift fails on the concrete segment below.
2. **Margin chain and strictness.** Let
   \(a=\log_2 3\) and \(x_0=D_0a-H_0\). Since \(H_0\) is integral,
   \(m_0=\lfloor x_0\rfloor\), hence \(x_0<m_0+1\). Endpoint
   supercriticality is
   \[
   x_0+Sa>n+S-d_0+d_n,
   \]
   so
   \[
   S(a-1)>n-d_0+d_n-x_0
   \ge n-1-x_0>n-m_0-2.
   \]
   This identifies both sources of the \(+2\): the possible endpoint drop by
   one and the strict unit-width floor interval.
3. **Constant and contrapositive.** Divide by \(n(a-1)>0\) and use
   \(p=S/n-1\):
   \[
   p>\frac1{a-1}-1-\frac{m_0+2}{(a-1)n}
   =\frac{2-a}{a-1}-\frac{m_0+2}{(a-1)n}.
   \]
   If \(p\le p^*-\varepsilon\), comparison with this strict inequality gives
   \(n<(m_0+2)/((a-1)\varepsilon)\), which implies the page's weaker
   non-strict upper bound. No equality case is lost.

## Lot 3 (all_odd_archimedean_budget (M2)) — strongest attack

The harness first certified, by exact integer powers,
\[
\frac{16785921}{10590737}<\log_2 3
<\frac{17087915}{10781274}.
\]
Since \(x\mapsto(2-x)/(x-1)\) is decreasing on \(x>1\), these imply
\[
0.7095112913514500
<p^*<
0.7095112913514756,
\]
which certifies the displayed decimal prefix.

For integer \(S,n,m_0\), the density conclusion is exactly equivalent to
\[
3^S>2^{\,S+n-m_0-2}.
\]
The disjoint search enumerated every one of the 65,532 words
\(\{1,2\}^{n+1}\) for \(1\le n\le14\), for every exact anchor in
\(1\le D_0\le24\), \(0\le m_0\le8\), and checked 10,252,938
supercritical endpoint instances. This is a strict superset of the all-odd
words. No violation occurred. The closest tested exact boundary ratio was
\(3^7/2^{11}=2187/2048\).

The sharpest mutation attack used an actual all-odd, supercritical segment.
Its anchor and four destinations are:
\[
\begin{array}{c|r|r|r|r|r}
i&D&H&C&d&b\\\hline
0&14&22&4483901&2&4691627\\
1&16&24&44549413&1&10556161\\
2&17&26&150425455&1&7917121\\
3&18&28&518385229&1&5937841\\
4&19&30&1823591143&1&4453381
\end{array}
\]
Every \(b\) is odd and every row is supercritical. Here \(m_0=0\),
\(n=4\), \(S=5\), \(d_0=2\), \(d_4=1\). The true conclusion requires
\(3^5>2^7\), which holds. Replacing \(m_0+2\) by \(m_0+1\) would require
\(3^5>2^8\), false since \(243<256\). Omitting the endpoint shift predicts
\(H_{\rm end}=22+4+5=31\), while the recurrence gives 30. Thus both
load-bearing features are genuinely necessary, and the stated version
survived.

## Lot 3 (all_odd_archimedean_budget (M2)) — dependency check

The filing-time ledger read and row hashes are the same as in lot 2 and are
preserved at
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/dependency_check_lots2_3.log`.
All named rows are byte-identical pin-to-live and unstale. L34, L260, L261,
L582, and L683 appear only in the page's fences or “not established” context;
L528 is the open target; L545 is a tier-0 prohibition cited to explain why
clause (H) needs another method, not a premise of M2. The in-flight correction
withdraws a clause-(H) measurement only, so both frozen and live readings give
the same M2.

M2's proof is elementary from the displayed \(D,H\) ledgers, the
depth-\(\{1,2\}\) inventory, and integer/logarithm order. On the conservative
foundations reading, L325 is proved/tier 1; no assertion from it beyond the
independently checked ledger convention is needed. There is no load-bearing
tier-0 or stale dependency and no batch-internal citation cycle.

## Lot 3 (all_odd_archimedean_budget (M2)) — verdict

**refutation-failed.** The shifted ledger, margin-floor accounting, \(+2\)
constant, formula and decimal for \(p^*\), strict inequality, and stated
contrapositive all survived symbolic re-derivation, a true all-odd mutation
witness, and the bounded exact superset search. This establishes no density
ceiling and no extinction theorem; clause (H) remains outside the lot. This
verifier asserts no tier move.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — restatement

On the filed gap-one depth alphabet, the page uses
\[
\begin{aligned}
D_{N+1}&=D_N+d_N,&
H_{N+1}&=H_N+1+d_{N+1},\\
C_{N+1}&=3^{d_N}C_N+2^{H_N},&
b_N&=[C_N2^{-H_N}]_{3^{D_N}},
\end{aligned}
\]
with \(d_N,d_{N+1}\in\{1,2\}\), positive canonical \(b_N\), and
\[
A_N=3^{d_N}b_N+1,\quad P_{N+1}=3^{D_{N+1}},\quad
e_N=1+d_{N+1}.
\]

Section 1 defines \(u_N=-A_N/P_{N+1}\in\mathbb Z_2\). It asserts:

- \(v_2(u_N)=v_2(A_N)\), so \(u_N\) is even exactly when \(b_N\) is odd;
- the least correction is \(j_N=u_N\bmod2^{e_N}\), and
  \(b_{N+1}=-P_{N+1}(u_N\mathbin{\gg}e_N)\);
- \(b_{N+1}\bmod2\) is bit \(e_N\) of \(u_N\), so prospective depth 1 and
  depth 2 availability are bits 2 and 3; and
- the exact renewal is
  \[
  u_{N+1}=u_N\mathbin{\gg}e_N-3^{-D_{N+2}}.
  \]

Section 2 fixes a state \((u_0,M)\), calls it \(s\)-sustaining when \(s\)
successive depth-2 moves retain odd representatives, and asserts the exact
reverse fiber
\[
u=8\bigl(u'+3^{-(M+2)}\bigr)+r,\qquad r\in\{0,2,4,6\}.
\]
Consequently,
\[
u_0\text{ is \(s\)-sustaining}
\iff
u_0\equiv8\,3^{-M}+2\sigma\pmod {2^{3s+1}},
\]
where the first \(s\) base-8 digits of \(\sigma\) lie in
\(\{0,1,2,3\}\). The infinite sustaining set and traveling fixed point are
\[
C(M)=8\,3^{-M}+2K,\qquad
K=\left\{\sum_{k\ge0}\sigma_k8^k:\sigma_k\in\{0,1,2,3\}\right\},
\qquad u^*=8\,3^{-M}.
\]
The capital is the number, possibly infinite, of initial allowed base-8
digits of \((u-8\,3^{-M})/2\). The page further says that arbitrary finite
runs form residue classes and no fixed modulus decides infinite sustainment.

Section 3's main theorem says that no all-odd word is eventually constant
depth 2; equivalently every infinite all-odd word contains depth 1 infinitely
often. Its proof intersects \(C(M)\) with the reachable rational state
\[
\frac{u-8\,3^{-M}}2=-\frac{c}{3^M},
\]
passes to a periodic base-8 tail, identifies the allowed digits with a
multiplicative coset lying in the open lower half modulo \(3^v\), and uses
\(-1\in\langle8\rangle\bmod3^v\) to contradict that containment.

The audited section also contains explicit scope assertions. In particular,
its “Twin” bullet defines
\[
b^-=3^{D_N}-b_N,\qquad
A^-=3^{d_N}b^- -1
\]
and displays \(u^-\equiv-u-2/P_{N+1}\). That displayed identity is part of
the frozen claim surface even though the bullet then disclaims a twin theorem.
Sections 4–5, including the known §5 defect, are outside this lot.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: pass for U, C, and the main theorem.**
  These are pointwise algebraic statements. The theorem treats every reduced
  denominator exponent, including \(v=0\) and \(v=1\), rather than discarding
  exceptional tails.
- **Induction presupposing termination: not applicable.** The finite-\(s\)
  reverse induction has a fixed length. The group induction is on \(v\), not
  on an orbit's stopping time.
- **Probabilistic or averaging heuristic as proof: pass.** Random author
  checks are evidence only. The claimed core results have exact algebraic
  proofs, and the verifier used no distributional assumption.
- **Circular use of a Collatz-equivalent statement: pass.** The proof uses
  the filed recurrence, finite residue arithmetic, rational periodicity, and
  an elementary unit-group identity; it does not assume L528 or convergence.
- **Exceptional sets dropped: pass for the main theorem.** Negative and
  nonnegative integer tails are separated at \(v=0\); \(v=1\) is checked
  directly; cancellation of powers of 3 is retained by reducing to \(3^v\).
  The twin error below is an algebraic error, not an exceptional-set issue.
- **2-adic conjugacy misuse: pass.** Section 2 explicitly admits
  non-reachable infinite points in \(\mathbb Z_2\). Section 3 does not
  transport their existence to integers: it intersects with the exact
  reachable negative rationals and proves that intersection empty.
- **Finite verification overreach: pass for the universal mathematics.**
  The finite \(v=2,\ldots,9\) author checks are not used to infer the group
  lemma; the displayed primitive-root argument is universal. The verifier
  independently supplied an induction valid for all \(v\).
- **Relaxed/averaged convergence standing for an orbit: not applicable.**
  No convergence or density surrogate enters the proof.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No
  axiom-system extension or model classification occurs.
- **Finite instances asserted uniform over an infinite family: pass for the
  core claims.** The constants in U/C are symbolic in \(M,N\), and the
  identity \(-1\in\langle8\rangle\bmod3^v\) is proved for every \(v\), not
  extrapolated from the gate's eight instances.
- **Consequence sentences: fail.** The availability-bit consequences, the
  existence of non-reachable sustaining points, the finite-run residue
  classes, the fixed-modulus obstruction, and the main theorem's equivalence
  survived. The explicit twin-coordinate consequence does not: the page's
  own definitions give \(u^-=-1-u\), and its displayed alternative already
  disagrees modulo 2. “No twin claim is made” does not retract the formula
  immediately preceding it.
- **Sequence inventory bounds: pass.** The theorem is fenced to the
  gap-one depth-\(\{1,2\}\) inventory. “Eventually all 2” is negated exactly
  by “1 infinitely often” on that two-letter infinite inventory.
- **Reproducibility notes: mixed, with one coverage failure.** A fresh
  60-second-bounded run of the extracted author gate printed the committed
  U/C/T lines exactly and exited 0. Its F/G lines concern §§4–5 and were given
  no weight. The larger historical counts claimed in §§1–2
  (1,985/1,990 checks, 1,000-hop fixed point, 20/20 elements, and
  400+232 capital states) have no runnable artifact or rerun command in the
  frozen tree, so they receive no evidentiary credit. More importantly, the
  committed gate has no twin-coordinate leg and stays green on the false
  displayed identity.
- **Full verdict spelling: pass.** The final section carries the required
  full token once.
- **Certified-bracket functions fail loudly: not applicable.** Neither the
  author nor verifier uses a capped numerical enclosure in §§1–3.
- **Harness leg with no failing input: pass.** The exact twin input
  `(1,1)` fails the page formula. The independent mutation inputs are
  `((1,1),d'=1)` for U3, \((M,s,u)=(0,2,8\bmod128)\) for C, and \(v=2\)
  for the group exponent; all three mutation processes exit nonzero.

The neighboring ensemble-dedup discipline is inapplicable. The neighboring
own-clause evidence discipline fails at the twin sentence: the author gate has
no leg capable of turning red on it. The independent keeper leg supplies that
missing test and exhibits the actual failure.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — weakest steps

1. **Exact shift and renewal.** Put \(P=P_{N+1}\), \(e=e_N\), and
   \(j=u_N\bmod2^e\). Since \(P\) is odd,
   \(j=[-A_NP^{-1}]_{2^e}\), and with
   \(s=(u_N-j)/2^e\),
   \[
   \frac{A_N+jP}{2^e}=-Ps.
   \]
   The left side is the canonical next representative: its numerator is
   divisible by \(2^e\), and \(0<A_N+jP<2^eP\). Thus
   \(b_{N+1}=-Ps\), and reducing modulo 2 reads bit \(e\) of \(u_N\).
   Finally
   \[
   -\frac{3^{d_{N+1}}b_{N+1}+1}
           {3^{d_{N+1}}P}
   =s-3^{-D_{N+2}},
   \]
   which proves U3 as an exact rational equality embedded in
   \(\mathbb Z_2\). The disjoint harness checked 16,376 such child hops on
   every true depth prefix through length 12.
2. **Reverse fiber and sustaining set.** If \(u'\) is even, then
   \(u'+3^{-(M+2)}\) is odd. Hence
   \(u=8(u'+3^{-(M+2)})+r\), \(r\in\{0,2,4,6\}\), is even, has bit 3
   equal to 1, and shifts back to \(u'\). Conversely an even \(u\) with bit
   3 equal to 1 has unique \(r=u\bmod8\) in that set and a unique even
   child. Iterating gives digits \(r_k=2\sigma_k\), while
   \[
   \sum_{k\ge0}8^{k+1}3^{-(M+2k+2)}
   =8\,3^{-M}.
   \]
   Terms beyond \(s-1\) vanish modulo \(2^{3s+1}\), proving both directions
   of C1 and the C3 digit count. The finite truth-table reproduction compared
   2,696,328 even residues for every \(0\le M\le8\), \(s\le6\), with
   49,140 sustaining residues, and checked 2,359,296 capital values.
3. **Rational-tail exclusion.** A reachable pure-2 state yields
   \(z=(u-8\,3^{-M})/2=-c/3^M<0\). After reduction write
   \(z=-c'/3^v\), \(0<c'<3^v\). Its base-8 digit recurrence sends
   \[
   c'\longmapsto\frac{c'+a3^v}{8},
   \qquad
   a\equiv-c'(3^v)^{-1}\pmod8,
   \]
   so the numerator states form the finite permutation
   \(c'\langle8\rangle\); a periodic tail is therefore exact, not heuristic.
   The digit block equals \(D=c'(8^p-1)/3^v\), and all digits at most 3
   would put the whole coset in \(0<c<3^v/2\). For \(v=1\),
   \(8\equiv-1\pmod3\). For \(v\ge2\),
   \[
   8^{3^{v-2}}\equiv-1\pmod {3^v};
   \]
   the base \(v=2\) is \(8\equiv-1\pmod9\), and cubing the congruence
   lifts it from \(v\) to \(v+1\). Thus every coset contains both \(c\)
   and \(3^v-c\), which cannot both lie in the open lower half. The complete
   bounded digit-automaton attack checked all 19,682 unit numerator states
   and all 25 cycles for \(v\le9\), not selected cosets.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — strongest attack

The load-bearing failure is in the frozen §3 “Twin” consequence. Use exactly
the quantities displayed there. Since \(P_{N+1}=3^{d_N}P_N\),
\[
\begin{aligned}
A^-&=3^{d_N}(P_N-b_N)-1\\
   &=P_{N+1}-(3^{d_N}b_N+1)
     =P_{N+1}-A_N.
\end{aligned}
\]
Therefore the natural twin coordinate is
\[
u^-=-\frac{A^-}{P_{N+1}}
   =-1+\frac{A_N}{P_{N+1}}
   =-1-u.
\]
The frozen page instead gives \(-u-2/P_{N+1}\). The difference between the
correct value and the displayed one is
\[
\frac{2-P_{N+1}}{P_{N+1}},
\]
an odd 2-adic unit because \(P_{N+1}\) is odd. Thus the two expressions are
not even congruent modulo 2, let alone equal in \(\mathbb Z_2\).

The smallest harness witness is the state from depth word `(1,1)`:
\[
P_N=3,\quad b=1,\quad b^-=2,\quad P_{N+1}=9,\quad
A=4,\quad A^-=5.
\]
It gives
\[
u=-\frac49,\qquad u^-=-\frac59,\qquad
-u-\frac2{P_{N+1}}=\frac29.
\]
Modulo 2 the true \(u^-\) is odd and the displayed right side is even. The
harness reproduced the mismatch on all 8,188 enumerated true states. This is
not an attack on an unstated twin theorem: it directly falsifies an explicit
identity on the audited page, and the consequence-sentence rule prevents the
following disclaimer from erasing it.

The strongest attacks on the plus-lane core did not break it. Exact forward
integer forcing from 4,062 odd sources found maximum observed pure-2 run 12
and no cap-64 survivor; this is counterexample search, not proof. The
exhaustive finite C tables, exact rational identities, universal group
induction, complete bounded digit automata, and three red mutations all
agreed with U1–U3, C1–C3, and the main no-eventual-2 theorem.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — dependency check

The filing-time read was only:

```sh
git show main.collatz.g2p:math/lemmas.md
```

The compact row audit is
`.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/execute/dependency_check_lot4.log`.
Every L-row cited in frozen §§1–3 is byte-identical at the pin and live
parent: L34 proved/tier 1, L146 proved/tier 1, L147 proved/tier 1, L260
proved/tier 2, L261 proved/tier 2, L528 open/no tier, and L545 proved/tier 0.
L34 is a ghost identification target; L146/L147 are sign-site scope; L260/L261
are wall-compatibility fences; L528 is the target; and L545(d) is explicitly
the pointwise-method fence. None is consumed as a premise, so the tier-0 L545
row does not fail (e).

The sole premise-bearing cross-reference is the parity-transfer law, batch
lot 1. Lot 1 was verified first and passed its docket statement; lot 4 then
re-derived its needed one-hop identity directly, so the ordering is
dependency-before-consumer and there is no citation cycle. The budget lead is
only a consequence-label cross-reference. No cited ledger row moved, so no
dual reading is needed. The post-freeze successor and replacement of §5 are
outside this lot and were not read.

## Lot 4 (shift_coordinate_constant2_kill §§1–3) — verdict

**refuted-as-stated.** The plus-lane shift coordinate, renewal, exact
sustaining set, capital formula, and theorem excluding eventually constant
depth 2 all survived the refutation attempts. But frozen §3 explicitly states
a twin-coordinate identity that its own definitions contradict, already
modulo 2, and the author gate has no leg for that sentence. Therefore the
candidate proof does not close at the whole frozen section's stated strength.
Sections 4–5 play no role in this finding. This verifier asserts no tier move.
