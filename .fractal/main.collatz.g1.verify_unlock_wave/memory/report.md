---
name: report
desc: |
  Verdict-bearing report for the frozen G1 verification docket, with the
  isolation record, per-row checklist, attacks, dependencies, and ordering.
tags: []
sources: []
created: 2026-07-31T13:23:41Z
updated: 2026-07-31T13:23:41Z
---

# report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_unlock_wave`.
- **Author branch judged:** `main.collatz.g1`.
- **Pinned commit:** `02207a9aca110aeca5ac89d8998ac1cb7b52a886`.
- **Committed-byte rooted paths read for L600UNLOCK:** `math/g1_tower/L600_post_tape_universality/_index.md`, `math/g1_tower/L600_post_tape_universality/_proof.md`, and the complete `math/g1_tower/L600_post_tape_universality/evidence/` tree.
- **Committed-byte rooted paths read for LIFTBIT:** `math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/_index.md` and its complete `evidence/` tree.
- **Committed-byte rooted paths read for SURPLUS:** `math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/_index.md` and its complete `evidence/` tree.
- **Committed-byte rooted paths read for THETA:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index.md`,
  `derivation.md`, `literature.md`, `audit.md`, and the complete `evidence/`
  tree.  The cited 1989 publication's pages 200–201 were separately checked
  through the public GDZ primary-scan carrier; source and rendition hashes are
  preserved in the verifier harness.
- **Commissioned BANDFLOOR rooted path:**
  `math/spine_potential/L527_g1_tower_kill/leads/band_return_seed_floors/`.
  The pin contains no object at this path, hence no page, proof, or code tree
  was available to read.
- **Commissioned L610 spare rooted path:**
  `math/g1_tower/L610_smooth_hop_exclusion_import/`.  The pin likewise
  contains no object at this path.  The differently named pinned L610 ledger
  link was recorded only to establish that it was not a permissible
  substitute; none of that card's page, proof, or code bytes was read.
- **Ledger context:** `math/lemmas.md` from the pin; dependency standing is checked separately against `git show main.collatz.g1:math/lemmas.md` at each verdict filing.
- **Preserved verifier harness:**
  `.fractal/main.collatz.g1.verify_unlock_wave/harness/`.

## Independence

- PREPARE recorded a committed-clean boundary before PLAN wrote its brief.
  EXECUTE's fresh `git status --short --branch` then printed exactly one
  expected untracked file, the current `101.2` plan, and no tracked change;
  `MERGE_HEAD` was absent. `git rev-list --merges
  f4816b2f15ec147d54bce68bf83b4954917bea10..HEAD` printed `<none>`.
- `git merge-base HEAD main.collatz.g1` printed
  `f4816b2f15ec147d54bce68bf83b4954917bea10`, identical to the baseline
  recorded before the claim reads.
- `git cat-file -e
  02207a9aca110aeca5ac89d8998ac1cb7b52a886^{commit}` resolved the literal
  pin.
- The first three rows and ledger were read only through `git archive` of that
  pin; their 39-entry tar archive has SHA-256
  `2c2586861de92cc5d782825451dbf687593d996dac490c0646a4a1903184ad4e`.
  THETA and the named spare paths were extracted afresh by the same pin-only
  route.  Its 55-file manifest and per-file SHA-256 inventory have digests
  `c0d593794dc61a15accd1d5ff29cacf970441ca93760253c20b9446aedcc9f7f`
  and `bf4dae4d5cc6cdcdcb6ad509c2a25e1d3f0cba581475acf2bcb748c970b8e87f`.
  BANDFLOOR was not silently omitted: exact-path object and archive probes both
  printed that it is absent.

- At the initial isolation check, two automatically created subscriptions to
  the parent public/outbox channels were removed before any message was
  consumed. `fractal radio subs` now prints only its header: the subscription
  table is empty, and no subscription was added.

- Initial inbox metadata printed `0 unread (0 total)` and `[]`. A later
  metadata-only check listed one arrival, UUID `7244BD29`, from the
  commissioning parent at priority 10 with subject
  `Re: L600UNLOCK REFUTED-AS-STATED: pinned evidence is non-gating`. The
  subject is not a KILL/STOP directive, so the verify seal was kept: its body
  was not opened, replied to, or acted on.

## L600UNLOCK (a) Restatement

The subject is the L600 claim card **whole**, not merely its headline theorem:
the statement, proof page, primary evidence, and adopted verify legs at the
pin. Its frontmatter calls it:

> POST-TAPE UNIVERSALITY — the finite-window obstruction theorem; one claim
> with parts (THEOREM 1, LEMMAS A–C, THEOREM 2, COROLLARY).

In my words, composing the shortcut map over a parity prefix gives

\[
2^N x_N=3^{O_N}n+C_N,\qquad
C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,
\]

so the unique compatible residues recover the binary digits
`eta_N` of the seed. For every finite odd-start word `w`, THEOREM 1 chooses an
odd `q<2^H` so that the Mersenne seed `2^(2q)-1` reaches
`y=(9^q-1)/8` three steps after its final nonzero seed bit and `y` begins with
`w`. LEMMA A gives the exact bank comparison from THEOREM U and its
large-mantissa positional simplification. LEMMA B identifies the finite run
depth profile while qualifying any `D3`/pd/clearance read by the location of
the global attaining index. LEMMA C proves eventual 3-adic stability using the
nonzero 3-adic limit of each fixed in-window numerator. THEOREM 2 ranges over
all representatives `q=q0+t*2^H`, gives access zero to every completed block in
the post-tape window, and claims only asymptotic stability for completed
in-window bank/write data.

The scope fence is explicit:

> No stability — eventual or otherwise — is asserted for pd flags or
> clearances read at window anchors: they read the unbounded future.

Its fixed `H=2`, `w=(1,0)` extension family forces
`Q0 >= 3r-4` at arbitrarily late representatives. The COROLLARY excludes only
satisfiable conditions that are functions of the finite parity word and its
listed positional derivatives. It says verbatim that pd/clearance conditioning
is “outside this corollary's reach, neither excluded nor licensed by it.”

## L600UNLOCK (b) Checklist

- **"almost all" quietly upgraded to "all";** **not applicable.** The
  universality proof is residue-class exact; no density statement is upgraded.
- **induction that presupposes termination;** **not applicable.** The cylinder
  induction is finite and begins at `C_0=0`; no orbit-termination premise is
  used.
- **probabilistic or averaging heuristics presented as proofs;** **not
  applicable.** All proof-bearing steps are exact integer or local-field
  identities.
- **circular use of a statement equivalent to Collatz;** **not applicable.**
  The construction uses arbitrary finite cylinders and ordinary positive
  seeds, and explicitly claims no divergence or G1 kill.
- **exceptional sets dropped from density arguments;** **not applicable.** No
  density argument occurs.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
  **not found.** The finite conjugacy produces a residue, then the Mersenne
  construction and direct integer iteration produce an actual positive seed.
- **finite verification (~2^71) cited as more than base-case coverage;**
  **not found in the mathematical proof, but the evidence contract fails as
  detailed below.** The exhaustive `H<=10` run is described as measured
  evidence rather than the universal proof.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit.** **not applicable.** The integer shortcut orbit is used throughout.
- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): **not applicable.** No axiom-system extension
  is classified.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): **not found in the proof.**
  Uniform access zero is algebraic; the bank/write stability is explicitly
  eventual and is derived from fixed coefficients/nonzero 3-adic limits, not
  from `t=0..3`.
- **Consequence sentences are claim surfaces**: **the clearance and corollary
  consequence sentences survived scope attack.** The fence excludes
  pd/clearance, and the corollary says neither excluded nor licensed. The
  separate evidence all-pass consequence is false as a coverage claim, as the
  mutation certificate shows.
- **Sequence quantifiers carry inventory bounds in the claim text**:
  **survived.** Completed in-window runs are distinguished from future-reading
  pd/clearance data; the witness family supplies the missing-tail obstruction.
- **Reproducibility notes are claims**: **refuted.** The driver is advertised as
  composing the class-invariance and 1,781,129-hop measurement checks, but both
  can be falsified while it exits zero and prints `ALL CHECKS PASS`.
- **Verdict words spelled in full**: **satisfied in this report.**
- **Certified-bracket functions fail loudly**: **not applicable.** There is no
  bracket routine. The verifier's exploratory pd cap did fail loudly and was
  not credited.
- **A harness leg with no failing input is decoration**: **refuted on the
  pinned primary evidence.** The class-invariance and census-result sublegs
  have no exit-determining failing input. The verifier harness supplies the
  concrete falsifying mutations and a gated negative control.

## L600UNLOCK (c) Weakest steps

1. **Primary-evidence exit semantics.** The weakest step is not the count but
   the inference from printed diagnostics to an evidence pass. In
   `extended_post_tape2.py`, `bad` and `dis` are printed but never asserted.
   Consequently `main.py` catches no failure from those two claimed legs.
2. **Asymptotic stability versus tail data.** For a completed in-window hop,
   its fixed `r,d,g,d'` give a positive fixed coefficient of `y` in each
   mantissa, so the mantissa threshold is eventually met. By contrast,
   `D3` and clearance involve a suffix maximum. Prescribing
   `(1,0,0,1^r,0)` at window times `0..r+3` puts a depth-`r` anchor two steps after
   the first exit and therefore gives `Q0>=3r-4`; they cannot enter the finite
   positional conditioning class.
3. **The 3-adic nonzero-limit step.** For a fixed in-window anchor the limit
   numerator is `C_r+2^r-3^O/8`. Equality to zero would imply
   `8(C_r+2^r)=3^O`, impossible because the left side is even and the right
   side odd. Hence its finite valuation is eventually inherited by the actual
   numerators. This step survived attack.

## L600UNLOCK (d) Strongest attack

The decisive attack is preserved at
`harness/l600unlock/attack.py`. Exact rerun:

```sh
.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/l600unlock/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-h 8 --boundary-n 64 --clearance-depth 24
```

It extracts the evidence from the pin, changes the claimed class-invariance
comparison so all 36 cases mismatch, and inverts the measured bank prediction
so all 1,781,129 hops disagree. The pinned driver still returns zero and prints
`POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS`. A copy with one ordinary
exit-determining assertion rejects the same mutation, so the witness is not a
test-runner artifact. The failing input for this defect leg is a repaired
driver that exits nonzero on either falsification; the negative control
exercises that input.

The same run supplies the required structurally disjoint reproduction. The
author scans residues and `q` forward. This verifier locally lifts each parity
cylinder by choosing between two branch lifts and solves
`9^q=1+8R (mod 2^(H+3))` by baby-step/giant-step discrete logarithm. It checked
255 words, the endpoint base/carry/eta data on all six standing-boundary seeds
`2^N-1,2^N-3,2^N-5` for `N=32,64`, and clearance classes through `Q0>=68`.
Its named mathematical failing inputs are `q+1` for word `10`, a dropped
`omega_N*2^N` at the base lift, and a flipped top `q` bit in every clearance
class; each is rejected on a green defect-reproduction run. Those attacks did
not refute THEOREM 1, the repaired asymptotic scope, the clearance arithmetic,
or the exact conditioning boundary.

Author rerun logs are under `harness/logs/l600unlock/`. The unmutated driver
printed the exact advertised counts. Thus the finding is an evidence-gating
failure on the pinned whole surface, not a claim that the unmutated numerical
counts disagree.

## L600UNLOCK (e) Dependencies

The live parent-ledger read was made with
`git show main.collatz.g1:math/lemmas.md`, not by merging. L379 is consumed only
for THEOREM U; L577 carries the anchor/run/clearance identities; L326 is cited
for the separately fenced archimedean-input consequence. Each displayed live
row meets the report contract's dependency-standing threshold and carries no
stale mark. L527 is open, but L600 uses it only as the target's `D3`/pd
terminology; the actual attained-max/anchor facts used in the proof are carried
by L577. Under the contract's definitional-material exception, L527 is not a
load-bearing unproved premise. L600 is the subject and is not counted as its
own dependency. The pin and live-parent readings agree.

## L600UNLOCK Verdict

**refuted-as-stated.** The mathematical theorem package resisted the executed
counterexample attacks, but the docket subject expressly includes the primary
evidence. That evidence violates its exit-nonzero contract on two named,
claim-bearing legs: maximally false class-invariance and census results still
produce exit zero and the all-pass consequence sentence. Therefore this pass
does not warrant the downstream unlock. The finding was radioed immediately to
the commissioning parent at priority 10 (UUID `B1A06DED`).

## LIFTBIT (a) Restatement

The subject is laws (A)–(E), every adjacent reading/scope sentence, all four
fences, and the named evidence scripts. In my words:

- (A) defines the truncated endpoint `alpha_N=T^N(R_N)` and proves
  `0<=alpha_N<3^O_N`, the old-congruence lift bit
  `beta_N=alpha_N mod 2`, and the exact dictionary
  `eta_N=(alpha_N+omega_N) mod 2=bit_N(Rhat_N) xor omega_N`. The endpoint
  update includes the indispensable `eta_N*G_N` term.
- (B) expresses each lift-bit window as the unique residue `q` that makes
  `alpha_n+G_n*q` realize the required run/exit/gap/hop. The lead's
  load-bearing reading is exact: “a depth-`D` run does NOT pin a
  word-independent constant string of lift bits”; it pins a coset that reads
  the entry state.
- (C) identifies the all-zero truncated hop with THEOREM U. It says verbatim:
  “This is the exact all-zero face; it is NOT an exclusion.”
- (D) proves, without H1, that `3^O_r<2^D` forces at least one nonzero lift
  bit in the depth-`D` run.
- (E) is conditional: eventual tape zero plus H1's eventually-always TENDING
  form gives, at every late pd anchor,
  `3^O_r>=2^D_r>=2^ceil(Q_r/5)` with `Q_r` tending along pd anchors. Its exact
  zero-window condition is
  `[C_r 2^{-r}]_{3^{O_r}} == -1 (mod 2^{D_r})`.

The four fences say that this is bookkeeping, not a divergence theorem; H1 is
used only in TENDING form; (E) is a demand, not a kill and is asserted
satisfiable via L614; and:

> once the tape terminates at an integer `M`, `alpha_N=T^N(M)` and (C) is
> THEOREM U for that orbit; any argument that only re-substitutes into L577's
> recursion has restated the target.

## LIFTBIT (b) Checklist

- **"almost all" quietly upgraded to "all";** **not applicable.** The laws are
  exact for each finite word; no density conclusion is present.
- **induction that presupposes termination;** **not applicable.** Finite lift
  induction does not assume orbit termination. Tape termination appears only
  as an explicit antecedent in (E)/fence (4).
- **probabilistic or averaging heuristics presented as proofs;** **not
  applicable.** The displayed derivations are congruence identities.
- **circular use of a statement equivalent to Collatz;** **not found in the
  laws as scoped.** Fence (4) explicitly blocks the re-substitution trap, and
  neither (C) nor (E) is labeled an exclusion. The separate L614 witness
  assertion fails dependency review rather than completing the circle.
- **exceptional sets dropped from density arguments;** **not applicable.** No
  density argument is used; the printed eta densities are diagnostic only.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
  **not found.** (A)–(D) concern finite integer residues; (E) conditions on an
  eventually zero tape and never asserts that its infinite word is an integer
  realization.
- **finite verification (~2^71) cited as more than base-case coverage;**
  **not found in the law labels.** The lead repeatedly says candidate proof,
  bounds nothing, and no divergence statement.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit.** **not applicable.** No relaxed dynamics occurs.
- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): **not applicable.** No axiom-system extension
  is classified.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): **not found in (A)–(E).**
  The universal laws have displayed algebraic proofs; finite batteries are
  labeled finite.
- **Consequence sentences are claim surfaces**: **refuted twice.** The machine
  paragraph's “exact integer arithmetic” scope is false for its aggregated
  exit-bearing leg. Fence (3)'s consequence “it is satisfiable” rests on L614,
  whose live row does not meet the dependency threshold.
- **Sequence quantifiers carry inventory bounds in the claim text**:
  **survived.** (E) says sufficiently late pd anchors, imports exactly L577(E),
  and repeats the TENDING/no-merely-unbounded fence.
- **Reproducibility notes are claims**: **partly refuted.** All stated integer
  counts reproduced exactly, but the advertised arithmetic type did not: the
  aggregate executes float calls and comparisons.
- **Verdict words spelled in full**: **satisfied in this report.**
- **Certified-bracket functions fail loudly**: **not applicable.** No certified
  bracket function is used on this row.
- **A harness leg with no failing input is decoration**: **the core formula
  legs survived.** Dropping `omega_N*2^N` was independently injected into each
  of the three evidence routes and each aggregate failed. The verifier's
  float-scope leg fails on an exact-only repaired tree; its exact AST negative
  control was exercised.

## LIFTBIT (c) Weakest steps

1. **The dictionary parity choice.** The old congruence's two lifts have
   endpoints `alpha_N` and `alpha_N+G_N`. Since `G_N` is odd, the old lift bit
   is `beta_N=alpha_N mod 2`; choosing endpoint parity `omega_N` gives
   `eta_N=beta_N xor omega_N=(alpha_N+omega_N) mod 2`. Dropping `omega_N`
   already fails at `N=0`, word `1`.
2. **The grammar cannot forget the entry state.** For a run beginning at `r`,
   the endpoint is `alpha_r+G_r q`; requiring it to be `-1 mod 2^D` gives
   `q=-(alpha_r+1)G_r^{-1} mod 2^D`. The verifier found both cosets `0` and `1`
   at depth one. Thus a constant-string reading is false, while the displayed
   entry-state coset is correct.
3. **Forcing and the conditional tail step.** If the run window were all zero,
   `2^D` would divide `alpha_r+1`; with `0<=alpha_r<G_r`, this is impossible
   when `G_r<2^D`, proving (D) without H1. Under eventual tape zero, the same
   all-zero condition holds late; only then does L577(E)'s TENDING statement
   give `D_r>=ceil(Q_r/5)`. This yields a demand, not an exclusion. The filed
   assertion that the demand has an L614 witness is the step that fails (e).

## LIFTBIT (d) Strongest attack

The preserved attack is `harness/liftbit/attack.py`. Exact rerun:

```sh
.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/liftbit/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-h 9 --boundary-n 64
```

The decisive scope attack parses the committed aggregated leg and certifies
exit-bearing `math.log` calls and fractional-power square roots. The lead's
unqualified claim that `evidence/main.py` uses exact integer arithmetic is
therefore false. An exact-only AST is the named negative control: it contains
no float carrier and would make this refutation leg fail.

The structurally disjoint reproduction locally chooses between the two lifts
at each bit by direct shortcut iteration. It neither constructs residues from
the carry formula nor enumerates the author's full forward residue table. It
checked 1,022 words, 8,194 dictionary positions, 1,793 run/exit cosets, 825
gap/hop cosets, 1,138 conductor-forced windows, 36 all-zero THEOREM-U faces,
and the `2^N-1,2^N-3,2^N-5` family at `N=32,64`. It also injected the dropped
`omega_N*2^N` mutation separately into all three author legs; every aggregate
returned nonzero. Named failing inputs are word `1` with `omega_0` deleted, a
forced window maliciously zeroed, and a constant-zero replacement for a
depth-one coset that actually equals one. Thus the mathematical laws and the
no-exclusion circularity fence resisted attack.

The unmutated author driver log is `harness/logs/liftbit/author_main.txt`; the
independent log is `harness/logs/liftbit/independent_attack.txt`.

## LIFTBIT (e) Dependencies

The live ledger was re-read from the parent branch's committed bytes. L379
(THEOREM U) and L577(D)/(E) meet the required premise standing and show no stale
mark. L600 and L601 are expressly informative cross-references and are
re-derived in (A)–(B), so their lower recorded standing is not an (e) premise.

Fence (3) is different: the filed subject asserts that demand (E) **is
satisfiable**, because L614's linear ray meets it. That is a substantive
existence witness supporting the subject's no-kill fence, not terminology or an
identification target. The live L614 row does not meet the dependency threshold.
Nor does the pinned evidence replace it: `independent_converge_check.py`
defines sections E/F/G but its `__main__` explicitly skips them, so the L614
slack section is not run by the aggregator. L614 is outside this batch.
Accordingly dependency clause (e) fails.

## LIFTBIT Verdict

**refuted-as-stated.** Laws (A)–(E), H1-blindness of (D), TENDING-only use in
(E), the entry-state coset reading, and fence (4) all survived. The pinned
subject nevertheless falls on two independent audit surfaces: its named
machine-verification scope falsely says exact integer arithmetic, and its
load-bearing satisfiability fence consumes L614 below the required dependency
standing. Findings were sent to the commissioning parent under UUIDs
`04E6B0C9` and `E816F4C5`.

## SURPLUS (a) Restatement

The subject is the pinned lead's four named mathematical blocks, all adjacent
scope and consequence sentences, the **binding** section-3/section-6 pairing,
and the five named evidence legs.  For
`v=1^{d_0}0^{g_0}1^{d_1}0^{g_1}...`, put

\[
A_j=\sum_{h<j}d_h,\quad r_j=A_j+\sum_{h<j}g_h,\quad
e_j=r_j+d_j,\quad E_j=2^{r_j}3^{-A_j},\quad
H_J=1+\sum_{j=1}^J E_j.
\]

The filed criterion is exactly

> `sup_J 2^{e_J} / (3^{A_J} H_J) = infinity  ==>  nu(v) notin Q`.

Its contrapositive gives a seed-dependent uniform bound at **every** block;
the quantifier is the infinite supremum, not growth observed along a finite
sample.  For a word realized by a nonnegative integer `M`, the anchor value
`x_{r_J}+1=2^{d_J}m_J`, with `m_J` odd, identifies the height integer as

\[
Z_J=3^{A_J}(M-P_J)=2^{e_J}m_J,
\qquad
\Phi_J=\frac{2^{e_J}}{3^{A_J}H_J}\le 3(M+1).
\]

When `sum E_j` converges and H1 holds, the surplus-demand theorem states, with
`Delta_J=A_J log_2(3)-r_J` and
`c=log_2(3(M+1)H_infty)`, that

\[
\Delta_J\ge d_J-c,
\quad
\Delta_J\ge \lceil Q_{r_J}/5\rceil-c
\]

at every sufficiently late pd anchor, with `Q_{r_J}` tending there.  This is
read only together with the lead's binding self-audit:

> On a REALIZED word, ... the law's demand follows from the LOCK ... alone.
> **The law therefore adds no purchase on realized divergent orbits.**

Thus its only increment is a tighter but seed-dependent **word-side necessary
condition**, not a new realized-orbit exclusion.  The wall then exhibits the
`ceil(3d/2)` and L614-linear formal rays in the residual cell while
`Phi_J -> 0` exponentially; the named height criterion and virtual-LOCK
criterion are silent on both.  The page separately fences the broader
“height/LOCK family” wording as prose judgment rather than a theorem.

## SURPLUS (b) Checklist

- **"almost all" quietly upgraded to "all";** **not applicable.** The
  criterion and demand are pointwise in every block; no density-one set is
  promoted.
- **induction that presupposes termination;** **not applicable.** The
  telescope is over finite truncations of an arbitrary infinite word. Realized
  orbits enter only under an explicit integer-seed antecedent.
- **probabilistic or averaging heuristics presented as proofs;** **not
  applicable.** The proof-bearing core is exact algebra. The random batteries
  are labeled evidence and were not credited as proofs.
- **circular use of a statement equivalent to Collatz;** **not found in the
  paired law.** The binding self-audit explicitly says the realized-orbit law
  is only the LOCK and adds no purchase; the lead does not sell it as an L527
  closure.
- **exceptional sets dropped from density arguments;** **not applicable.** No
  density estimate is used.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
  **not found.** Irrationality is deduced only after assuming the 2-adic seed
  is a rational number; realized-orbit consequences explicitly assume an
  integer `M`.
- **finite verification (~2^71) cited as more than base-case coverage;**
  **refuted on the evidence surface.** `strata_and_rays.py` prints
  `PASS ... sup_J ... is unbounded` after checking only through level 22. The
  markdown has a separate valid all-level lower bound, but that does not make
  the finite checker sentence true as a computation claim.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit.** **not applicable.** Formal words are used only for word-side
  necessary conditions and named silence witnesses; realized claims use exact
  shortcut orbits.
- **Model-class transport instead of entailment** (an instance of circular use
  on the classification side): **not applicable.** No axiom-system extension
  is classified.
- **Uniformity over an infinite family asserted from finitely many instances**
  (an instance of finite verification overreach): **refuted in the level-22
  evidence assertion.** An infinite extension agreeing with the entire tested
  prefix but having bounded `Phi` is given in part (d). The markdown's actual
  STRATA word is saved by its symbolic all-level inequalities.
- **Consequence sentences are claim surfaces**: **refuted on two filed
  consequences.** The “exact integer/rational arithmetic” sentence is false,
  and a final explicit ray failure can coexist with the aggregator's `all legs
  green`. The broader no-variant wall sentence is not credited as a theorem
  because the page itself labels that walling-brick as prose judgment.
- **Sequence quantifiers carry inventory bounds in the claim text**:
  **survived in the mathematics.** The criterion says `sup_J=infinity`; the
  demand says every sufficiently late pd anchor and imports H1 only in TENDING
  form; the paired self-audit prevents a realized/word-side splice. The finite
  checker nevertheless mishandles its own `sup` label as noted above.
- **Reproducibility notes are claims**: **refuted.** Counts reproduced, but the
  advertised arithmetic type is false and the aggregator accepts a child that
  prints both an explicit failure and final `FAILURES=1`.
- **Verdict words spelled in full**: **satisfied in this report.**
- **Certified-bracket functions fail loudly**: **not applicable as a bracket
  routine.** No certified enclosure function is filed. The ordinary float
  comparisons are still outside the expressly advertised exact-arithmetic
  scope.
- **A harness leg with no failing input is decoration**: **refuted on the
  pinned virtual-LOCK ray leg.** Its named failing input is the false final ray
  assertion; the child reports it, but the parent accepts an earlier stale
  green marker. The verifier's exact legs name and reject their own controls.

## SURPLUS (c) Weakest steps

1. **Exact tail valuation.** The first omitted block term in
   `nu-P_J` has 2-adic valuation `e_J`; its coefficient
   `2^{g_J}-1` and its power-of-three denominator are odd. Later valuations
   rise by `g_j+d_{j+1}>=2`, so no cancellation is possible and
   `v_2(nu-P_J)=e_J`. If `nu=a/b`, then
   `b3^{A_J}(nu-P_J)` is a nonzero integer divisible by
   `2^{e_J+v_2(b)}`, while `|P_J|<=H_J`; this gives the claimed bounded
   quotient. This core step survived.
2. **Mantissa identification.** Regrouping gives
   `P_J=-(C_{e_J}+2^{e_J})3^{-A_{J+1}}`. Substitution in
   `2^{e_J}x_{e_J}=3^{A_{J+1}}M+C_{e_J}`, followed by
   `x_{e_J}+1=3^{d_J}m_J`, yields
   `3^{A_J}(M-P_J)=2^{e_J}m_J`. Oddness of `m_J` is therefore exactly the
   load-bearing valuation equality, rather than an empirical pattern.
3. **Demand and binding self-audit.** Since `m_J>=1`, the preceding identity
   gives `Phi_J<=3(M+1)` and hence
   `Delta_J>=d_J-log_2(3(M+1)H_infty)`. L577(E) supplies
   `d_J>=ceil(Q_{r_J}/5)` only on late pd anchors and only in TENDING form.
   On realized words, `x_{r_J}=P_{r_J}(M+S_{r_J})` and the LOCK
   `2^{d_J}<=x_{r_J}+1` reproduce the same demand. The law and the admission
   that it adds no realized-orbit purchase survived as one object.  For the
   wall witnesses put `Y_J=2^{e_J}/3^{A_J}`, so `Phi_J<=Y_J`. On the linear ray,
   `Y_{J+1}/Y_J=2^{d_J+2}/3^{d_J}<1` from `2^6<3^4`, and the ratio decays.
   On the `ceil(3d/2)` ray its square is bounded by
   `8(8/9)^{d_J}<1` from `8^19<9^18`, and tends to zero. This proves silence
   for the two named criteria. It does not quantify over an undefined class of
   every imaginable “height/LOCK variant”; the page's opening scope correctly
   demotes that broader phrase to prose judgment.

## SURPLUS (d) Strongest attack

The decisive attack is preserved at `harness/surplus/attack.py`. Exact rerun:

```sh
.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/surplus/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-depth 3 --max-gap 2 --boundary-n 64
```

It made the final virtual-LOCK ray assertion false. The child printed an
explicit `FAIL` and final `FAILURES=1`, yet pinned `main.py` returned zero and
printed `all legs green`: it accepted the stale `FAILURES=0` emitted by
`virtual_lock.py` before `rays_report()` ran. A reject-on-any-`FAIL` repaired
gate rejected the same mutation. That false final assertion is the named
failing input.

The source audit independently found exit-bearing `math.log`/`math.log2`, a
`float(H)` conversion, and a `1e-9` tolerance in the tree described as “exact
integer/rational arithmetic.” An exact-only `Fraction` AST is the named
negative control and makes this defect predicate false. Finally, a word that
agrees with every tested STRATA block through level 22 and then has
`d_j=g_j=1` forever has `E_{j+1}/E_j=4/3` and tail `Phi_j<2`; its global
supremum is finite. It is the failing input for the finite-prefix-to-unbounded
evidence predicate, while not attacking the page's separate all-level STRATA
proof.

The structurally disjoint mathematical reproduction constructs cylinder
residues by affine composition of
`2^N T^N(x)=3^O x+C`, rather than the author's direct seed-series/random
comparison, and constructs realized starts from odd mantissas instead of
sweeping consecutive seeds. It checked 648 exhaustive four-run shapes, 1,152
realized pairs from 128 mantissa-generated anchors, all six standing-boundary
seeds `2^N-1,2^N-3,2^N-5` for `N=32,64`, and the exact wall witnesses. Its
named mathematical failing inputs are the wrong telescope sign on
`d=(1,1,1,1), g=(1,1,1)`, replacing `x+1` by `x` at `2^32-1`, and reversing
`2^6<3^4`; all were rejected.

Author and independent logs are under `harness/logs/surplus/`. The unmutated
author counts reproduced. Thus the core criterion, mantissa identity, paired
law/self-audit, and named wall arithmetic survived; the pinned evidence
contract did not.

## SURPLUS (e) Dependencies

The parent ledger was re-read from committed bytes. L521 supplies the LOCK;
L577 supplies the anchor/clearance identities and TENDING equivalence; L578 is
used for the pd depth demand. Those live rows meet the required dependency
standing and carry no stale mark. References to L600's route-(ii) vocabulary,
LIFTBIT's comparison, and L601's name for the non-integrality target are
orientation rather than premises; the displayed SURPLUS derivations do not
consume the whole statements of those rows.

The wall's residual-cell membership sentence is different: it expressly cites
L614(b),(c) for H1 and DIV* on both witness rays. L614 is outside this batch and
does not meet the dependency-standing threshold in the live ledger. The
verifier independently recovered the schedule inequalities and `Phi->0`, but
that new check cannot silently upgrade the filed citation. Accordingly clause
(e) fails for the wall as filed. The pin and live-parent readings agree.

## SURPLUS Verdict

**refuted-as-stated.** The fidelity surface was kept intact: the demand law was
not detached from its binding admission that it is only the LOCK on realized
orbits. That paired mathematics survived. The pinned subject nevertheless
falls because its evidence aggregator accepts an explicit final failure as
all-green, its exact-arithmetic scope is false, its finite checker labels a
finite observation as an infinite supremum, and its wall imports L614 below
the required dependency standing. The finding was radioed to the commissioning
parent at priority 8 (UUID `9AC70E51`).

## THETA (a) Restatement

The subject is the pinned lead's **“proof route and literature closure”** and
**“growing-gap two-value extension”**, including their conditions, scope
sentences, boundary, novelty/contact labels, and the complete named evidence
tree.  The imported publication is part of the condition, not something this
report purports to prove.

Part A takes the constant-gap word

\[
v=1^{d_0}0^g1^{d_0+c}0^g1^{d_0+2c}0^g\cdots
\]

and, with \(q=(3/2)^c\),
\(\xi=2^{d_0+g}/3^{d_0}\), and
\(f_q(x)=\sum_{n\ge0}q^{-n(n+1)/2}x^n\), states the exact identity

> **`ν(v) = −1 − (1 − 2^{−g}) ξ f_q(ξ)`.**

Conditional on the Väänänen–Wallisser theorem quoted below, its one-point
specialization makes \(f_q(\xi)\) irrational, hence so is the seed and every
finite-prefix/eventual-shift transport.  The reusable face is that for every
integer \(c\ge1\) and nonzero rational \(z\),
\(T_{(3/2)^c}(z)\notin\mathbb Q\).  This is H1-blind: membership in the quarry is
separate from the irrationality argument.

For the growing-gap family

\[
v(d_0,g_0,c,h)=1^{d_0}0^{g_0}1^{d_0+c}0^{g_0+h}
1^{d_0+2c}0^{g_0+2h}\cdots,
\]

put \(q=3^c/2^{c+h}\),
\(\rho=2^{d_0+g_0}/3^{d_0}\), with all four parameters positive.  The
statements of record are:

> **R1(a).** In \(\mathbb Z_2\),
> \(\nu(v)=-1-\rho[f_q(\rho)-2^{-g_0}f_q(\rho2^{-h})]\).

> **R1(b), conditional.** If
> \(h/c>\theta_*:=((\sqrt{17}-1)/4)\log_2 3-1\), then
> \(\nu(v)\notin\mathbb Q\), with the same finite-prefix and eventual-shift
> conclusion.

> **R1(c).** If also \(h/c<\log_2 3-1\), then the word satisfies DIV* and H1
> in the eventually-always TENDING form.  Thus the open corridor between the
> two thresholds is a seed-irrational family inside the residual cell.

> **R2.** Splitting the ladder into residue classes modulo \(k\) replaces
> \(q\) by \(q^{k^2}\), leaves the Väänänen–Wallisser parameter \(\gamma\)
> invariant, changes two points into \(2k\) points, and strictly worsens the
> admissible threshold.  Hence subladder regrouping does not cross
> \(\theta_*\).

The boundary is part of the subject: \(1\le h\) and \(h/c\le\theta_*\) is an
open strip for this method; super-linear schedules and general H1 words remain
open; the row proves a family statement, not L527.  The filed novelty/contact
labels say “the first APPLIED two-value 2-adic Tschakaloff instance,” while
acknowledging the two-value theorem mechanism in the 1989 paper and a 1991
measure-strength contact.

**Conditionality decision:** import-conditional with the exact statement
checked.  The 1989 SATZ says that for reduced \(q=r/s\), \(|r|>1\), \(s\ge1\),
nonzero rational points distinct modulo \(q^{\mathbb Z}\), and

\[
\gamma=\delta(p)+\frac{\log|s|_p}{\log\max(|r|,s)}
 <\Gamma(\ell,\sigma),\qquad
\Gamma(\ell,\sigma)=
\frac{2\ell(\sigma+1)+1-\sqrt{1+4\ell^2(\sigma+1)^2}}
     {2\ell(\sigma+1)},
\]

every nonzero integer linear form in \(f(0)\) and
\(f^{(\tau)}(\alpha_j)\), \(0\le\tau\le\sigma\), has a positive
\(p\)-adic lower bound; \(\delta(p)=1\) for prime \(p\).  The page-image
statement and substitutions were checked independently, but the published
proof was not audited or reproduced.

## THETA (b) Checklist

1. **"almost all" quietly upgraded to "all";** **not triggered.**  The family
   quantifiers are proved symbolically for every positive parameter tuple; the
   finite grids are separately labelled machine checks.
2. **induction that presupposes termination;** **not applicable.**  No orbit
   termination induction occurs.
3. **probabilistic or averaging heuristics presented as proofs;** **not
   applicable.**
4. **circular use of a statement equivalent to Collatz;** **not triggered.**  The
   irrationality implication is a published theta-series input plus exact
   algebra; DIV*/H1 membership is checked separately.
5. **exceptional sets dropped from density arguments;** **not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   **not triggered.**  The conclusion is expressly seed irrationality and the
   finite-prefix transport has a nonzero rational multiplier.  It is not
   promoted to a general integer-orbit conclusion.
7. **finite verification (~2^71) cited as more than base-case coverage;** **not
   triggered in the mathematical proof.**  The uniform conclusions follow
   from displays, not the sampled grid.  A false coverage sentence is filed
   below under reproducibility.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit.** **not triggered.**  R1(a) is an exact identity in \(\mathbb Z_2\), and
   the DIV* check is on the actual word.
9. **Model-class transport instead of entailment** (an instance of circular
   use on the classification side): **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many
    instances** (an instance of finite verification overreach): **not
    triggered in R1/R2.**  No publication constant uniform in
    \((d_0,g_0,c,h)\) is needed; the theorem is applied separately to each
    tuple.  The finite checker does not establish the theorem.
11. **Consequence sentences are claim surfaces**: **triggered.**  The
    globally-worded “first APPLIED” novelty sentence has no exhaustive
    literature warrant and conflicts with the pinned literature page's
    explicit “novelty unresolved” standing.  A corpus-internal reading would
    need to say so; the filed sentence does not.
12. **Sequence quantifiers carry inventory bounds in the claim text**: **passes.**
    The inventories are the four positive parameters, arithmetic run/gap
    schedules, the open half-line/corridor, and residue modulus \(k\); H1 is
    used only in its TENDING form.
13. **Reproducibility notes are claims**: **triggered twice.**  The page calls ten
    sampled \((c,h)\) pairs “corridor pairs,” but the checker list contains
    \((2,2),(1,1),(3,2)\), whose ratios are outside the corridor.  Also the
    checker docstring says all checks use exact integer/rational arithmetic,
    while D2 makes an exit-relevant Boolean comparison with `math.sqrt` and
    `math.log2` floats (D1 also prints a float).  Fresh reruns otherwise matched
    the stated counts and printed `CHECKS=10 FAILURES=0`.
14. **Verdict words spelled in full**: **passes in this report.**
15. **Certified-bracket functions fail loudly**: **not applicable.**  The author
    route has no capped enclosure routine; the verifier's power brackets are
    exact and uncapped inside the declared finite search.
16. **A harness leg with no failing input is decoration**: **triggered.**  Leg E2
    calls `report(..., True, "by construction")`; no input or mutation can make
    that claimed structural-silence leg fail.  It therefore does not evidence
    its own clause.

## THETA (c) Weakest steps

1. **Two-value collapse.**  Let \(E_j=2^{r_j}3^{-A_j}\) at the start of block
   \(j\).  Summing the geometric one-run gives
   \(-E_j(1-(2/3)^{d_j})\).  Since
   \(E_{j+1}=E_j(2/3)^{d_j}2^{g_j}\), summing and shifting yields

   \[
   \nu=-1-\sum_{j\ge1}(1-2^{-g_{j-1}})E_j.
   \]

   Here \(E_{j+1}/E_j=\rho q^{-j}\), hence
   \(E_j=\rho^j q^{-\binom j2}\).  Splitting
   \(1-2^{-g_0-h(j-1)}\) produces exactly the two points
   \(\rho\) and \(\rho2^{-h}\), with no independence or sign term hidden.
   For a finite number of blocks the omitted endpoint is exactly
   \(E_J2^{-g_{J-1}}\), whose 2-adic valuation tends to infinity.

2. **Publication threshold and clearing.**  At
   \((\ell,\sigma,p)=(2,0,2)\),
   \(\Gamma=(5-\sqrt{17})/4\).  If \(3^c>2^{c+h}\),
   \(\gamma=1-(1+h/c)\log 2/\log3\), and elementary rearrangement gives
   \(\gamma<\Gamma\) exactly when
   \(h/c>\theta_*\).  If the denominator is larger, \(\gamma=0\).  The point
   ratio is \(2^h\), never a \(q\)-power: its 3-adic valuation forces exponent
   zero, then \(2^h\ne1\).  Assuming \(\nu=a/b\), multiplying R1(a) by
   \(b3^{d_0}\) gives the nonzero-coefficient integer form

   \[
   (a+b)3^{d_0}f_q(0)+b2^{d_0+g_0}f_q(\rho)
   -b2^{d_0}f_q(\rho2^{-h})=0,
   \]

   contradicting the imported statement.

3. **Cell membership and regrouping.**  Once
   \(2(d_j+g_j)\ge3c\), every later-anchor pd inequality follows termwise.
   The clearance lower bound is
   \((3c-2h)j+3d_0+3c-2g_0\to\infty\), so the cited H1 equivalence is used
   only in TENDING form.  At run starts,
   \(\log_2P_N=((c/2)(\log_2 3-1-h/c))J^2+O(J)\), proving DIV* in the
   corridor.  For residue \(s\pmod k\), writing \(n=s+km\) gives
   \(q^{k^2}\) and transformed point
   \(\alpha^kq^{-k(2s+1-k)/2}\).  Thus the height and 2-adic logarithms in
   \(\gamma\) both scale by \(k^2\), while the \(2k\) transformed points stay
   distinct modulo \(q^{k^2\mathbb Z}\); the threshold strictly decreases.

## THETA (d) Strongest attack

I first attacked the imported theorem at its highest-risk seam.  A public
primary scan of article pages 200–201 was independently fetched and visually
read.  It confirms the exact reduced-fraction, point-coset, \(p\)-adic
\(\gamma\), \(\Gamma(\ell,\sigma)\), and integer-linear-form statement used by
the lead.  The page hashes, source carrier, exact paraphrase, and substitution
audit are preserved in `harness/logs/theta/vw_statement_audit.txt`.  This checks
statement fidelity only; the verdict keeps the import conditional on the
published proof.

The structurally disjoint program `harness/theta/attack.py` then used whole
geometric blocks with the exact terminal term, not the author's letter
generation/per-one series/cylinder residue; searched new logarithm brackets by
descending-denominator integer-power comparisons, not the fixed `41/65` and
`12/19`; and derived subladders explicitly by residue classes.  It printed five
PASS lines and `CHECKS=5 FAILURES=0`, covering 1,008 finite identities, 6,400
threshold pairs, 490 regrouped terms, 448 gamma-invariance cases, 23,744 point
pair checks, 288 clearing specializations, and the six standing seeds
`2^N-1,2^N-3,2^N-5` at `N=32,64`.  The named failing inputs include
`(d0,g0,c,h,J)=(1,1,2,1,5)` for all three collapse mutations,
`(c,h)=(2,1),(5,1),(1,1)` for threshold/corridor mutations, and
`q=9/8, alpha=4/3, k=2, s=0, m=2` for replacing \(k^2\) by \(k\).

The conditional mathematics survived those attacks.  The pinned subject as a
whole did not.  The exact-arithmetic claim is false, the advertised ten
corridor samples include three non-corridor points, and E2 is an unconditional
`True` decoration.  These are direct source/code observations, not objections
to style.  The “first APPLIED” label is also not warranted by the pinned
literature audit, which says novelty remains unresolved.  Fresh author logs and
the independent transcript are under `harness/logs/theta/`.

## THETA (e) Dependencies

The parent ledger was re-read from committed bytes at filing time.  L577 is the
load-bearing corpus premise for pd, clearance, and the H1 TENDING equivalence;
it meets the required dependency standing and has no stale mark.  The published
Väänänen–Wallisser theorem is an external source rather than a ledger row; its
statement and all substitutions were checked as described above, while its
proof remains the explicit condition.

Primary reading: references to L601 provide the name/definition of the 2-adic
seed, DIV*, and the integer-realization target.  R1(a), the finite-prefix
transport, and the DIV* estimate are re-derived on the subject page and again
independently here, so the validity of R1/R2 does not ride on L601's full claim.
L614 is a coverage target (“covers the linear saturation ray”), not a premise;
the comb, SURPLUS, and L600 references delimit prior methods.  Under that
classification clause (e) passes.

Dual reading: if the filed phrases “tape never terminates (L601)” and “L601's
DIV* display” are classified as consumption of L601's full equivalence rather
than quoted, independently checked definitional material, clause (e) fails,
because L601 does not meet the live dependency-standing threshold.  The
commissioning chain must classify that boundary; the present verdict does not
depend on choosing the stricter reading.

## THETA Verdict

**ROOT-TRIGGER ROW — THETA VERDICT: refuted-as-stated.**  The core R1(a),
conditional R1(b), R1(c), and R2 derivations survived independent exact
reproduction.  Conditionality is pinned as **import-conditional with the exact
1989 SATZ stated and hypothesis-checked; the published proof is not audited**.
The row nevertheless falls as filed because its named evidence makes a false
exact-arithmetic claim, calls three outside points part of a ten-point corridor
sample, contains a no-failing-input E2 leg, and carries an unsupported global
novelty consequence.  The surviving conditional mathematics must be detached
from those false audit surfaces before it can support a stronger verdict.

## BANDFLOOR (a) Restatement

The commissioning sentence makes the subject entirely referential:

> **BANDFLOOR — the audit surface named on
> `math/spine_potential/L527_g1_tower_kill/leads/band_return_seed_floors/`
> itself (the page states its own audit surface; verify exactly that, at the
> pin).**

In my words, I was to quote and audit exactly the statement, displayed
derivation, scopes, fences, and evidence named by that pinned page, without
substituting a neighboring floor lead.  There is no such page at commit
`02207a9aca110aeca5ac89d8998ac1cb7b52a886`: the directory, `_index.md`, and
`evidence/` subtree are all absent.  Consequently the referent has no claim
text to restate.  Inventing one from orientation prose or reading a later
branch would violate the freeze.

## BANDFLOOR (b) Checklist

1. **"almost all" quietly upgraded to "all";** **not applicable.**  No pinned
   mathematical sentence exists.
2. **induction that presupposes termination;** **not applicable.**
3. **probabilistic or averaging heuristics presented as proofs;** **not
   applicable.**
4. **circular use of a statement equivalent to Collatz;** **not applicable.**
5. **exceptional sets dropped from density arguments;** **not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;** **not
   applicable.**
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit.** **not applicable.**
9. **Model-class transport instead of entailment** (an instance of circular
   use on the classification side): **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many
    instances** (an instance of finite verification overreach): **not
    applicable.**
11. **Consequence sentences are claim surfaces**: **not applicable.**  There is no
    page from which a consequence sentence can be read.
12. **Sequence quantifiers carry inventory bounds in the claim text**: **not
    applicable.**
13. **Reproducibility notes are claims**: **triggered.**  The frozen-artifact
    instruction says this rooted page and evidence tree exist at the pin; two
    independent Git primitives show that instruction is false.
14. **Verdict words spelled in full**: **passes in this report.**
15. **Certified-bracket functions fail loudly**: **not applicable.**
16. **A harness leg with no failing input is decoration**: **passes for the
    verifier leg.**  Both absence algorithms must reject the neighboring
    present THETA path; that named negative control passed.  No author harness
    exists to audit.

## BANDFLOOR (c) Weakest steps

1. **Resolve the subject.**  `git cat-file -e
   <pin>:math/spine_potential/L527_g1_tower_kill/leads/band_return_seed_floors`
   returns nonzero.  The same call succeeds on the THETA control path.
2. **Read and restate the page's own audit surface.**  This step cannot start:
   `git archive --format=tar <pin> -- <BANDFLOOR path>` fails with “pathspec
   ... did not match any files,” while the control archive has 29 members.
3. **Re-run named evidence.**  There is no `evidence/main.py` or any other
   evidence byte under the commissioned path, hence no author command to run or
   printed result to read.

## BANDFLOOR (d) Strongest attack

`harness/bandfloor/attack.py` checks the literal pin through two different Git
primitives: direct object lookup and archive pathspec resolution followed by
tar-member inspection.  Both report BANDFLOOR absent.  Both report the pinned
THETA neighbor present, so an always-absent implementation is the named failing
input.  The transcript prints four PASS lines and `CHECKS=4 FAILURES=0` at
`harness/logs/bandfloor/independent.txt`.  This is not an orbit-touching leg—the
missing artifact supplies no orbit statement—so the standing saturation seeds
are expressly inapplicable.

This attack is stronger than searching for an algebraic counterexample: it
shows that the only authorized artifact contains no proposition to judge.  No
working-tree or later-commit substitute was opened.

## BANDFLOOR (e) Dependencies

There are no citations to classify because there are no subject bytes.  Clause
(e) therefore cannot pass: no dependency list can be extracted, and no proof
can be shown to rest only on claims meeting the live dependency-standing
threshold.  This is not a failure caused by another batch row; it is the
undefined frozen subject itself.

## BANDFLOOR Verdict

**refuted-as-stated.**  The commissioned assertion that the pinned path names
its own audit surface is false: the path does not exist at the literal pin.
Because the page and evidence tree are absent, no mathematical BANDFLOOR
verdict can be inferred beyond this artifact-level refutation.  A replacement
cycle must name a commit that actually contains the page; this verifier will
not silently read a different world.

## L610 (a) Restatement

The spare commissions a re-verification of the card at
`math/g1_tower/L610_smooth_hop_exclusion_import/`, specifically whether its
batch-rule dependency standing reads clean against L591's landed repair at the
pin.  No such rooted card exists at the pin.  The pinned ledger does contain an
L610 row, but it links to the differently named
`math/g1_tower/L610_two_run_hop_ceiling/`; substituting that card would change
the frozen subject and is forbidden.  Thus there is no commissioned statement,
proof page, evidence, or L591 citation to restate.

## L610 (b) Checklist

1. **"almost all" quietly upgraded to "all";** **not applicable.**  The named card
   has no pinned bytes.
2. **induction that presupposes termination;** **not applicable.**
3. **probabilistic or averaging heuristics presented as proofs;** **not
   applicable.**
4. **circular use of a statement equivalent to Collatz;** **not applicable.**
5. **exceptional sets dropped from density arguments;** **not applicable.**
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers;**
   **not applicable.**
7. **finite verification (~2^71) cited as more than base-case coverage;** **not
   applicable.**
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit.** **not applicable.**
9. **Model-class transport instead of entailment** (an instance of circular
   use on the classification side): **not applicable.**
10. **Uniformity over an infinite family asserted from finitely many
    instances** (an instance of finite verification overreach): **not
    applicable.**
11. **Consequence sentences are claim surfaces**: **not applicable.**
12. **Sequence quantifiers carry inventory bounds in the claim text**: **not
    applicable.**
13. **Reproducibility notes are claims**: **triggered.**  The spare instruction
    names a frozen card path that does not exist.
14. **Verdict words spelled in full**: **passes in this report.**
15. **Certified-bracket functions fail loudly**: **not applicable.**
16. **A harness leg with no failing input is decoration**: **passes for the
    verifier leg.**  The same two absence algorithms must find the pinned L614
    control path, and both did.  No author harness exists at the commissioned
    L610 path.

## L610 (c) Weakest steps

1. Direct object lookup of `<pin>:math/g1_tower/L610_smooth_hop_exclusion_import`
   returns nonzero.
2. Archive pathspec resolution fails with “did not match any files,” while the
   L614 control archive has eight members.
3. The L591 dependency edge cannot be inspected: no commissioned card contains
   it.  The differently named ledger card was not substituted.

## L610 (d) Strongest attack

The generic exact-path verifier at `harness/bandfloor/attack.py` was rerun on
the L610 path with L614 as the present negative control.  Direct Git object
lookup and independent archive/tar inspection agreed on absence; both control
checks found L614.  `harness/logs/l610/independent.txt` prints four PASS lines
and `CHECKS=4 FAILURES=0`.  This artifact leg is not orbit-touching and therefore
does not consume the saturation seed family.

## L610 (e) Dependencies

Clause (e) cannot pass for the commissioned subject.  Without card bytes there
is no L591 edge to classify, no proof whose premises can be enumerated, and no
author evidence.  The live ledger's differently named L610 row is not evidence
for a nonexistent frozen card.

## L610 Verdict

**refuted-as-stated.**  The spare's rooted card is absent at the literal pin, so
the requested “reads clean against L591” assertion has no referent.  This is an
artifact-level verdict only; it says nothing about the differently named L610
card that was outside the commissioned path.

## Batch ordering

The batch is adjudicated strictly in dependency order: L600UNLOCK, LIFTBIT,
SURPLUS, THETA, BANDFLOOR.  Every docket row is discharged, with verdicts in
that order: L600UNLOCK **refuted-as-stated**; LIFTBIT
**refuted-as-stated**; SURPLUS **refuted-as-stated**; THETA
**refuted-as-stated** (the root-trigger verdict, with its surviving
import-conditional core stated separately); BANDFLOOR
**refuted-as-stated** at the artifact level.  There is no batch-internal
citation cycle.  L600UNLOCK was checked before all later rows; the later rows'
references to one another were classified as premises, definitions, targets,
or orientation in their respective dependency sections.

The first spare, L610, was reached next and is **refuted-as-stated** at the
artifact level: its commissioned path is absent.  Capacity is reserved for the
independent audit and commit stages rather than starting another mathematical
surface.  The following four spares are therefore handed up explicitly, in
their mandated order: the `sub_kappa` terminating-tape quantifier audit; the
M-plus/N promotion lot; the `undercut_clearance_dictionary` transcription lot;
and the L614 surface re-check.  None has been adjudicated in this report.
