---
name: report
desc: |
  Verdict-bearing draft for the frozen G1 verification docket, with the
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
- **Ledger context:** `math/lemmas.md` from the pin; dependency standing is checked separately against `git show main.collatz.g1:math/lemmas.md` at each verdict filing.
- **Preserved verifier harness:**
  `.fractal/main.collatz.g1.verify_unlock_wave/harness/`.

## Independence

- `git status --short --branch` printed only the verifier node seed as
  untracked; `MERGE_HEAD` was absent. `git log --merges
  main.collatz.g1..HEAD` printed no merge commit.
- `git merge-base HEAD main.collatz.g1` printed
  `f4816b2f15ec147d54bce68bf83b4954917bea10`, identical to the baseline
  recorded before the claim reads.
- `git cat-file -e
  02207a9aca110aeca5ac89d8998ac1cb7b52a886^{commit}` resolved the literal
  pin.
- The three rows and ledger were read only through `git archive` of that pin.
  The resulting 39-entry tar archive has SHA-256
  `2c2586861de92cc5d782825451dbf687593d996dac490c0646a4a1903184ad4e`.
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
   that it adds no realized-orbit purchase survived as one object.
4. **Wall witnesses versus wall rhetoric.** Put
   `Y_J=2^{e_J}/3^{A_J}`, so `Phi_J<=Y_J`. On the linear ray,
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

Pending-101.2; untouched under the current plan.

## THETA (b) Checklist

Pending-101.2; untouched under the current plan.

## THETA (c) Weakest steps

Pending-101.2; untouched under the current plan.

## THETA (d) Strongest attack

Pending-101.2; untouched under the current plan.

## THETA (e) Dependencies

Pending-101.2; untouched under the current plan.

## THETA Verdict

Pending-101.2; untouched under the current plan.

## BANDFLOOR (a) Restatement

Pending-101.2; untouched under the current plan.

## BANDFLOOR (b) Checklist

Pending-101.2; untouched under the current plan.

## BANDFLOOR (c) Weakest steps

Pending-101.2; untouched under the current plan.

## BANDFLOOR (d) Strongest attack

Pending-101.2; untouched under the current plan.

## BANDFLOOR (e) Dependencies

Pending-101.2; untouched under the current plan.

## BANDFLOOR Verdict

Pending-101.2; untouched under the current plan.

## Batch ordering

The batch is adjudicated strictly in dependency order: L600UNLOCK, LIFTBIT,
SURPLUS, THETA, BANDFLOOR. L600UNLOCK, LIFTBIT, and SURPLUS are complete in the
current pass. THETA and BANDFLOOR remain named for the next pass. Spares
remain, in order and unreached: L610; the sub_kappa
terminating-tape quantifier audit; the M-plus/N promotion lot; the
undercut-clearance dictionary transcription; L614.
