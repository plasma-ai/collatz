---
name: verify_report
desc: |
  Fresh-context adversarial verification report for the five frozen
  TRANSPORT, BARRIER, STEPCL, DRIFT, and FLOOR packages.
tags: []
sources: []
---

# Five-lot frozen-package verification

## Header block

- **Verify vehicle:** `verify_postrepair`.
- **Vehicle branch:** `main.collatz.research.verify_postrepair`.
- **Frozen author branch:** `main.collatz.research`.
- **Pinned commit:** `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`.
- **Repository-rooted Lot A / Lot D page and code tree:**
  `/math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index.md`
  and
  `/math/g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/evidence/`.
- **Repository-rooted Lot B page and code tree:**
  `/math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/_index.md`
  and
  `/math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/`.
- **Repository-rooted Lot C page and code tree:**
  `/math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index.md`
  and
  `/math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/`.
- **Repository-rooted Lot E page and code tree:**
  `/math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`
  and
  `/math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/`.
- **Repository-rooted context pages read from the same pin:**
  `/math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `/math/spine_potential/L315_reaching_one_iff_kills/_index.md`,
  `/math/spine_potential/L527_g1_tower_kill/_index.md`,
  `/math/spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/_index.md`,
  `/math/g1_tower/L601_tape_infinitude_form/_index.md`, and
  `/math/spine_potential/L683_garcia_tal_floor/_index.md`.

Every path above was extracted from the pinned commit with `git archive`; no
`math/` byte was read from a working tree. The historical L419 directory name
and Lot E's two stated post-freeze path de-localizations are treated as supplied
data, not findings.

## Independence

- **Committed-clean/no-merge state:** the printed `git status` contained no
  modified tracked file, `MERGE_HEAD`, or conflict marker; it listed only this
  vehicle's pre-first-commit seed directory. The printed
  `git log --merges main.collatz.research..HEAD` was empty.
- **Invariant merge-base:** `git merge-base HEAD main.collatz.research` printed
  `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`, identical to the first recorded
  value in `memory/merge_base.md`.
- **Resolving pin:** `git cat-file -t
  cfc37e3c8924eb6e78bffca9d633a8fa09be3c10` printed `commit`.
- **Archived artifact:** bounded `git archive <pin> <path> | tar -x` commands
  produced 41 files; the printed inventory and SHA-256 sweep included every
  retained file, including `three_twist.py`, `sigma_itinerary.json`, Lot B's
  `run.log`, Lot C's `prune_census.json`, and Lot E's complete
  `evidence/output/` tree.
- **Subscriptions:** `fractal radio subs --json` printed `[]`; nothing was
  unsubscribed because no row existed, and no subscription was created.
- **Inbox arrivals:** sealed metadata listings printed `0 unread (0 total)`.
  There are no UUIDs to log and no message body was opened.
- **Structural separation:** this vehicle did not author, build on, or receive
  a route summary for any package; it spawned no child and made no merge.

These facts are re-run once more at filing time below; any changed value
supersedes this provisional recording.

## Lot A claim TRANSPORT — (a)–(e)

### (a) Restatement

For consecutive recorded conductors \(D_p,D\), the package claims that every
strictly guarded signed \(3^\beta2^t\)-section member has a canonical carry
\(s_t\in\{1,\ldots,D_p-1\}\), with an explicit transported residue, exact
normalized drift, and asymmetric sign floors. It also claims the precise
limits of this device: same-offset guard iteration cannot carry a natural
window through a second rung (and reaching conductor \(5\) requires \(T\le2\));
\(\gcd(e',D_p)=1\) is redundant; raw and reduced carries satisfy
\(s=r+\lambda D_p\); the cap-32 predecessor representation census has 36
cells of the declared shapes and no current \(\beta=0\) cell; seven phase/order
certificates are exact; changing the representing denominator cannot improve
the mechanism beyond the \(D/D_p\) scale; and any consumer still owes the five
separate ANCHOR-ID, SIDE, GUARD-COVER, DOMINANCE, and
POSITION/COHERENCE obligations.

### (b) Audit-checklist verdicts

**Canonical modes.**

1. **“almost all” quietly upgraded to “all”: not applicable.** No density-one
   set is used. The defect below is finite-family coverage overreach, not an
   exceptional-density deletion.
2. **induction that presupposes termination: not applicable.** The
   anti-telescope argument is a direct strict-guard calculation and invokes no
   Collatz termination.
3. **probabilistic or averaging heuristics presented as proofs: not
   applicable.** All displayed evidence is deterministic modular arithmetic.
4. **circular use of a statement equivalent to Collatz: not found.** L568 is a
   target/coordinate setting and its missing bound stays an open obligation;
   no Collatz-equivalent conclusion is assumed.
5. **exceptional sets dropped from density arguments: not applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers: not found.** The transport claims are finite modular
   identities and do not infer integer-orbit realization from a shift model.
7. **finite verification cited as more than base-case coverage: found.** The
   denominator section advertises a whole-family/mechanism ceiling and a search
   box \(i\le40,j\le4000\), while its sole cited checker executes only
   `i=0..30` and `j=0..T_k`, with \(T_k\le142\). This is not the stated
   computation and cannot certify the whole family.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit: not applicable.** No convergence result is claimed.

**Named patterns.**

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
2. **Uniformity over an infinite family asserted from finitely many instances:
   found.** The finite denominator grid is promoted to “the whole
   coset-representing family” and a dead improvement direction. The package
   supplies neither an exhaustive-period argument nor a theorem bridging its
   actual loops to that quantifier.
3. **Consequence sentences are claim surfaces: found.** “Hence
   \(D_k/D_{k-1}\) is the ceiling” is unsupported by the cited run. In addition,
   the sentence that the natural guarded floor “sits at exponent
   \(1-\log D_p/\log D\)” is false on its own listed minus cell:
   \(D=7153,D_p=13,T=12\) gives floor \(236\), whereas equality of those
   exponents would force \(236\cdot13=7153\), not \(3068\).
4. **Sequence quantifiers carry inventory bounds in the claim text: passed.**
   The transport spine, cap-relative beta census, strict guards, natural
   windows, and five consumer obligations are stated. No omitted position
   inventory was found in the generic lemma.
5. **Reproducibility notes are claims: found.** `loss_law.py` contradicts the
   advertised \(40\times4000\) bounds. Its description says “exact integers
   throughout,” but its exponent verdict computes binary floating-point
   quotients and compares to the float literal `0.7`.
6. **Verdict words spelled in full: passed.** The frozen prior fold and this
   report use `refuted-as-stated` / `refutation-failed` in full.
7. **Certified-bracket functions fail loudly: not applicable.** No capped
   bracket routine enters the package.
8. **A harness leg with no failing input is decoration: failed for the
   whole-family clause.** The finite rigidity loop can fail if a sampled
   denominator improves a floor, but no input outside its much smaller grid can
   make it red. It therefore does not test the clause it is cited to certify.
   Other main legs have concrete failing inputs: a changed carry, census cell,
   factor, order cofactor, or phase residue makes their checks fail.

**Pointed-elsewhere disciplines.**

- **Merged-orbit deduplication:** not applicable; no orbit-ensemble statistic is
  used.
- **Evidence tests every statement clause:** failed. The whole-family ceiling
  and exact-exponent consequence have no exit-determining exact leg. This is the
  same defect identified above, not an additional unsupported allegation.

### (c) Weakest steps re-derived

1. Put \(u=3^\beta2^t<D\) and let
   \(yD_p=\sigma u+sD\), \(0<y<D\). For \(\sigma=+1\),
   \(-D<yD_p-u<DD_p\); \(s=0\) would force \(D_p\mid u\). For
   \(\sigma=-1\), positivity is immediate, \(s=D_p\) would again force
   \(D_p\mid u\), and hence \(1\le s<D_p\). Reducing
   \(D=\varepsilon(2^{a}e_p+3^{K_p}e')\) modulo \(D_p\) gives the claimed
   residue. Dividing the defining equality by \(DD_p\) gives the drift and both
   sign floors. This part survives.
2. A second same-offset use at the predecessor requires its own strict guard
   \(3^{\beta'}2^T<D_p\), hence at least \(2^T<D_p\). At the current natural
   window \(2^T>D/2\), conductor doubling implies \(2^T\ge D_p\); to retain
   the same window down to the smallest nonunit conductor \(5\), strictness
   forces \(2^T<5\), i.e. \(T\le2\). This qualified anti-telescope statement
   survives.
3. The denominator-ceiling step does not follow from the checker. The frozen
   source loops over 31 values of \(i\) and at most 143 values of \(j\), not
   the page's 41 and 4001 values and not a proved full orbit. Thus the earliest
   unsupported implication is the jump from that grid to the
   mechanism-wide ceiling.

### (d) Strongest attack

The strongest attack was source-to-claim coverage reconstruction, followed by
an exhaustive independent guard-domain computation. It succeeded against the
package as filed: the page's claimed search scope is not the code's scope, its
whole-family conclusion has no proof, and its exact-exponent consequence fails
on a listed cell. As an adversarial control, the independent leg then exhausted
all signed guard-admissible multipliers \(\pm3^i2^j\) on the seven recorded
pairs; it found zero aggregate improvements. That failed to produce an opposite
finite count, but it cannot repair the frozen filing's false reproducibility
statement or unsupported quantifier.

### (e) Dependency check

The live parent-branch ledger was read from committed bytes. L261, explicitly
consumed for its certified convergents, stands at tier 2; L146, used for the
orientation atom classification, stands at tier 1. L260 is analogy/context.
L337 and L568 stand at tier 0 but are used only for well-defined coordinates
and the target setting; all displayed algebra was re-derived and L568's missing
bound remains an open condition, not a premise. L580 stands at tier 0 and is
explicitly disclaimed as a premise; under the alternative reading that consumes
it, (e) fails, exactly as the page itself says. The sibling STEPCL evidence file
is a shared finite certificate carrier rather than an assumed package verdict:
the seven phase/order statements were reconstructed independently in the Lot A
leg. Consequently no external tier-0 mathematical assertion is needed for the
surviving transport identities. This dependency reading does not cure the
intrinsic findings above.

## Lot A — disjoint reproduction leg

Run from the repository root:

`python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_a_transport.py`

The leg uses Python integers only. The author routes data forward by transport
and checks phase factors by complete trial division. This leg constructs each
section independently with its own extended-Euclidean inverse, exhausts the
entire finite guard-admissible signed multiplier domain without a search box,
and certifies primes by deterministic Miller–Rabin plus global order-cofactor
tests. A shared transport-recursion error or trial-division stopping error
therefore cannot make both legs agree. It printed 20,544 direct guarded cells,
1,580,062 admissible denominator bounds, zero aggregate improvements, seven
independent certificates, and both expected filing defects.

Failing inputs are explicit: changing any conductor, guarded carry, phase,
order, or prime factor makes the arithmetic leg nonzero; changing either frozen
source loop to the advertised bounds or removing the overbroad prose makes the
source-finding assertion nonzero. The normal run ends
`LOT_A_RESULT=refuted-as-stated`.

## Lot A — verdicts

- **Strengthened transport lemma, exact drift/asymmetric loss,
  reconciliation, redundancy, guarded anti-telescope, cap-32 beta census,
  structural degeneracies, and seven certificates:** refutation-failed in the
  attacks recorded here.
- **Denominator-rigidity whole-family ceiling, advertised reproduction scope,
  and exact-exponent consequence:** refuted-as-stated.
- **Lot A / TRANSPORT package as filed:** **refuted-as-stated**.

## Lot B claim BARRIER — (a)–(e)

Pending fresh-context audit.

## Lot B — disjoint reproduction leg

Pending fresh-context audit.

## Lot B — verdicts

Pending fresh-context audit.

## Lot C claim STEPCL — (a)–(e)

Pending fresh-context audit.

## Lot C — disjoint reproduction leg

Pending fresh-context audit.

## Lot C — verdicts

Pending fresh-context audit.

## Lot D claim DRIFT — (a)–(e)

Pending fresh-context audit.

## Lot D — disjoint reproduction leg

Pending fresh-context audit.

## Lot D — verdicts

Pending fresh-context audit.

## Lot E claim FLOOR — (a)–(e)

Pending fresh-context audit.

## Lot E — disjoint reproduction leg

Pending fresh-context audit.

## Lot E — verdicts

Pending fresh-context audit.

## Attacks that failed

The Lot A signed exhaustive denominator search found no counterexample on the
entire finite guarded multiplier domain at the seven recorded pairs. Direct
transport algebra, phase certificates, and the cap-32 beta census also survived.
Further failed attacks are filed as later lots are completed.

## Verdict summary

- Lot A / TRANSPORT: **refuted-as-stated**.
- Lots B–E: not yet filed.
