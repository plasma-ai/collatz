# Verification report: frozen G2P pool 7

**Vehicle:** `verify_g2p_pool7` (isolated verify steward)  
**Verifier branch:** `main.collatz.g2p.verify_g2p_pool7`  
**Frozen source branch:** `main.collatz.g2p`  
**Pinned commit:** `9b36b5b9bea603d9a4b19902368e6f029dd66905`

Frozen bytes read by `git archive`:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence/` (`_index.md`, `main.py`, `extension_main.py`, `t7_main.py`)
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index.md` and its `evidence/main.py`
- `math/g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/_index.md` and its `evidence/main.py`

The plan named the last page as lot 1's sibling "section 5" bridge, but that
page has no such numbered section. The frozen criterion's own Dependencies
block instead consumes sections 1--2 and 5 of
`shift_coordinate_constant2_kill`; that is the page actually containing the
shift coordinate, reverse construction, and corrected bridge. I audited the
semantic dependency from the same pin and retained the plan-named page as a
literal-seed reading. For dependency classification only, I also read the
frozen `parity_transfer_law/_index.md`, which the actual bridge page expressly
consumes. No working-tree copy of a subject page was used.

The live-ledger checks below used the parent branch's committed bytes, never a
merge: `git show main.collatz.g2p:math/lemmas.md`.

## Lot 1 (goc_T1_coset_clause_and_bridge) — restatement

For a supercritical depth word
\(\pi=(d_0,\ldots,d_{L-1})\in\{1,2\}^L\), put
\(\Delta=\sum d_i\), \(S=L+\Delta\), \(F=3^\Delta-2^S>0\), let
\(C_\pi\) be the displayed affine numerator, and set
\(G=\gcd(C_\pi,F)\), \(M_\pi=F/G\). If a reachable plus-lane state
\(u=-A/3^M\), with \(A=3^{d_{\rm prev}}b+1\) and \(b\) odd, starts a
\(\pi\)-sustaining tail, then the shifted stream

\[
x=\frac{u-C_\pi/(F3^M)}2=-\frac{AF+C_\pi}{2F3^M}
\]

has reduced odd denominator \(M_\pi3^r\), where
\(r=M-\min(M,v_3((AF+C_\pi)/2))\). Its reduced positive numerator modulo
\(M_\pi\) belongs to the one coset
\((C_\pi/(2G))\langle3\rangle\).

The corrected bridge says that the same subtraction uses the reduced
traveling point \(C_\pi/(F3^M)\), not a universal full conductor: after
division by 2, sustaining is equivalent to every base-\(2^S\) digit lying
in the mixed-radix set \(Q_\pi\). The bridge stands on the shift-coordinate
renewal and reverse construction of the actual sibling page. Its frozen rung
is candidate proof, explicitly capped by tier-0 ground.

## Lot 1 (goc_T1_coset_clause_and_bridge) — checklist

Canonical modes:

1. **Almost all upgraded to all:** no such move in the integer derivation;
   the quantifier is pointwise in \(\pi,M,A\).
2. **Induction presupposes termination:** no termination induction is used.
   The bridge is a finite block identity followed by compatible 2-adic digit
   recursion.
3. **Probabilistic/averaging heuristic as proof:** absent.
4. **Circular Collatz-equivalent input:** absent from the T1 algebra. The
   reachability form is an explicit hypothesis, not a conclusion smuggled in.
5. **Exceptional sets dropped:** no arithmetic exception was found. The
   degenerate \(M_\pi=1\) row is separated on the criterion page; modulo 1 the
   coset clause carries no sharpening.
6. **2-adic conjugacy misuse:** not found. The reverse construction links each
   allowed digit to legal hop remainders; the argument does not infer integer
   realizability from a bare shift conjugacy.
7. **Finite verification overreach:** the gates are presented as checks of a
   symbolic proof, not as the source of its universal quantifier.
8. **Relaxed/averaged system substituted:** absent.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** attacked by deriving the
    formulas symbolically; the finite harness is corroboration only.
11. **Consequence sentences:** the claims that the base residue is a unit, the
    coset is orbit-invariant, and the full-conductor correction is necessary
    were attacked separately and survived.
12. **Sequence inventory bounds:** \(\pi\), its block indices, the prefix
    exponent \(M\), and the allowed remainder inventory are explicit.
13. **Reproducibility notes:** all three relevant committed gates reran from
    pinned bytes. The plan's sibling-page identification is wrong, and is
    disclosed in the header rather than silently normalized.
14. **Verdict-word discipline:** conforming; the sole lot disposition appears
    in the verdict section.
15. **Certified-bracket functions:** not applicable; every decision is exact.
16. **Decoration/no failing input:** the verifier leg fails under the explicit
    twin-coset mutation, and the old full-conductor statement fails on the
    \(G=7\) witness.

The neighbouring deduplication rule is inapplicable. The evidence-tests-its-own-
clauses discipline was tested by the two mutations just named.

## Lot 1 (goc_T1_coset_clause_and_bridge) — weakest steps

1. Let \(N=(AF+C_\pi)/2\). Both \(A\) and \(C_\pi\) are even and \(F\)
   is odd. Since 2 is invertible modulo \(F\),
   \(\gcd(N,F)=\gcd(C_\pi,F)=G\). Also \(3\nmid F\), so
   \(\gcd(N,F3^M)=G3^v\), where \(v=\min(M,v_3(N))\). Cancellation gives
   exactly \(q=M_\pi3^{M-v}\). Dividing
   \(N/G\equiv C_\pi/(2G)\pmod {M_\pi}\) by the unit \(3^v\) gives the
   asserted coset. Prime-wise removal of the common minimum exponent proves
   \(\gcd(C_\pi/G,F/G)=1\), so the coset base is a unit.
2. For legal even reverse remainders \(r_i\), direct composition of the
   one-hop reverse law gives
   \[
   u_0=2^S u_L+C_\pi3^{-(M+\Delta)}+
        R,\qquad R=\sum_i2^{s_i}r_i.
   \]
   The traveling points \(u_0^*=C_\pi/(F3^M)\) and
   \(u_L^*=C_\pi/(F3^{M+\Delta})\) satisfy the same affine equation because
   \(F+2^S=3^\Delta\). Hence
   \((u_0-u_0^*)/2=2^S(u_L-u_L^*)/2+R/2\), and \(R/2\in Q_\pi\).
   Disjoint bit blocks make the remainder tuple unique, proving both
   directions of the digit bridge.
3. The correction is essential, not cosmetic. At
   \(\pi=(1,1,2,2,2,2,2,2)\), the exact values are
   \(C_\pi=49350364\), \(F=588665\), and \(G=7\). Thus \(C_\pi/2\)
   is not a unit modulo the full conductor, while
   \(C_\pi/(2G)\) is a unit modulo \(F/G=84095\).

## Lot 1 (goc_T1_coset_clause_and_bridge) — strongest attack

The independent leg generated the subgroup \(\langle3\rangle\) by repeated
multiplication, cancelled denominators prime-by-prime on 10,108 reachable-form
states over 14 small supercritical patterns, and rebuilt 378 bridge blocks
backward. No counterexample occurred. Replacing the plus coset by the twin coset
failed exactly at \((1,2,2,2,2)\), \(M_\pi=3299\); replacing the reduced
conductor by the old full conductor failed at the \(G=7\) witness. Thus the
quantifier and correction attacks confirm that both restrictions are genuinely
load-bearing.

The successful audit attack is instead structural: the actual bridge page
expressly says it consumes the `parity_transfer_law` lead, whose frozen rung is
tier 0 and which is outside this batch. Its recurrence is mathematically
plausible and the local algebra above can be rederived, but the frozen proof's
load-bearing citation does not acquire a live-ledger warrant from this lot.
The candidate label honestly advertises that cap; it does not make the strict
dependency leg pass.

Harness and printed records:
`harness/lot1/independent_coset_bridge.py`,
`harness/lot1/independent_run.log`,
`harness/lot1/mutation_sign_flip.log`, and the three author-gate logs in that
directory. Exact commands are in `harness/lot1/README.md`.

## Lot 1 (goc_T1_coset_clause_and_bridge) — dependency check

At filing, `git show main.collatz.g2p:math/lemmas.md` was read from parent
commit `612956f914b9df5efccc34c33508f15a4df57634`. The criterion and sibling
objects are ladder entries, not live claim-ledger rows. L568 is a vocabulary/
successor link, not a premise; L527/L528 are target shells; none is consumed as
a theorem here. The classical order formula is independently elementary and
was checked for \(v=1,\ldots,9\).

Two readings were required by the seed defect. On the literal plan reading,
`periodic_conductor_order_import` supplies no section 5 bridge at all, so the
named dependency cannot close. On the frozen criterion's own reading, the
actual shift page and its sections 1--2 and 5 were audited in this lot, but that
page in turn consumes the out-of-batch tier-0 `parity_transfer_law` lead. It has
no tier-at-least-1, non-stale ledger row. Under contract (e), the load-bearing
dependency therefore fails on both readings; the result is not eligible for a
survival filing even though its conditional algebra survived.

## Lot 1 (goc_T1_coset_clause_and_bridge) — verdict

**refuted-as-stated** — no counterexample to the conditional algebra was found,
but the frozen proof does not pass the mandatory dependency clause: its actual
bridge rides an out-of-batch tier-0 premise, while the plan's literal named page
does not contain that bridge.

## Lot 2 (goc_period32_boundary) — restatement

On the gap-one depth-\(\{1,2\}\) grammar, no canonical all-odd tail is
eventually periodic with a supercritical primitive depth pattern of least
period at most 32. Nonprimitive patterns reduce to their primitive roots. Each
cyclic class is assigned to one of three exhaustive branches: an all-\(r\)
phase-cover kill (T7); otherwise T4 supplies a finite prefix range and T3 kills
individual \(r\)'s by a strict cardinality/order comparison; every remaining
pair is decided on a safe CRT coset superset by one representative of each
\(\langle(\Delta,S)\rangle\)-orbit. The page reports zero survivors and zero
unresolved pairs in its period table. Its separate twin statement closes the
sign-flipped lane through 26 and explicitly leaves periods 30 and 32 open.

## Lot 2 (goc_period32_boundary) — checklist

Canonical modes:

1. **Almost all upgraded to all:** the procedure is class-by-class, not a
   density argument. No such upgrade was found in the formal case split.
2. **Induction presupposes termination:** the abstract exact walk is finite
   because multiplication by \(2^S\) has finite order; however the heavy-run
   assertions need an executable cap check. That check is absent from the
   committed period-16--32 surface.
3. **Probabilistic/averaging heuristic as proof:** the density heuristic is
   labeled a self-check and is not used as a decision.
4. **Circular Collatz-equivalent input:** absent.
5. **Exceptional sets dropped:** primitive roots, rotations, cancellation
   conductors, all \(r<r_0\), and the safe CRT superset are explicitly covered.
6. **2-adic conjugacy misuse:** the integer reachability bridge is delegated to
   lot 1 rather than silently inferred from the shift.
7. **Finite verification overreach:** period 33 and the aperiodic bulk are
   expressly excluded. The theorem itself is finite, so exact computation can
   prove it only if the reported finite computation is reproducible.
8. **Relaxed/averaged system substituted:** emptiness on the safe CRT superset
   is stronger than reachable-set emptiness, so this relaxation is sound.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** no claim beyond period 32;
    the T4 tail is proved symbolically per pattern.
11. **Consequence sentences:** primitive-root reduction, HNF index, lane
    symmetry, and the period-33 exclusion were attacked separately. The twin
    30/32 gap is stated honestly.
12. **Sequence inventory bounds:** the pattern, cyclic-class, \(r\), CRT, and
    orbit inventories are explicit and finite.
13. **Reproducibility notes:** **failed.** The committed gates reproduce the
    period-15 row and limited lower-period overlaps, not the exact-decision
    totals on which periods 16--32 depend.
14. **Verdict-word discipline:** conforming; the sole lot disposition appears
    below.
15. **Certified-bracket functions:** not applicable to the exact integer
    routines; the stated walk cap nevertheless needs fail-loud coverage in the
    missing heavy harness.
16. **Decoration/no failing input:** both independent legs have named failing
    mutations. The committed bounded gates also carry teeth, but teeth do not
    replace missing period coverage.

The neighbouring deduplication rule is inapplicable. Under the evidence-tests-
its-own-clauses rule, the period-16--32 exact-decision clauses are unwatched in
the committed artifact; that is the decisive failure.

## Lot 2 (goc_period32_boundary) — weakest steps

1. Every eventually periodic word has a primitive least-period root. Repeating
   a root multiplies \(\Delta\) and \(S\) by the same factor, so
   \(3^\Delta>2^S\) is invariant. A primitive word has exactly \(L\) distinct
   rotations. Recursive subtraction of repeated roots independently reproduces
   every pattern/class count in the table through 32.
2. The branch procedure is logically exhaustive. If T7 fires for every
   stabilized \(r\), stop. Otherwise the strict T4 inequality eventually holds
   because increasing \(r\) multiplies its two sides by \(3^\Delta\) and
   \(3^S\), with \(\Delta<S\). Thus only \(r<r_0\) remain; each either meets
   the T3 inequality or enters exact decision. There is no fourth case.
3. For \(A=\operatorname{ord}_{M}(3)\), \(E=\varphi(3^r)\), the exact branch
   quotients \(\mathbb Z/A\times\mathbb Z/E\) by translation
   \((\Delta,S)\). Eliminating the second coordinate first gives the independent
   transversal
   \[
   0\le b<\gcd(E,S),\qquad
   0\le a<\gcd\!\left(A,\frac{E}{\gcd(E,S)}\Delta\right).
   \]
   Literal orbit partitions on 8,100 artificial product groups verify one and
   only one such point per orbit. Its size agrees with the page's HNF index.

## Lot 2 (goc_period32_boundary) — strongest attack

The disjoint harness first computed every table pattern/class count for
\(15\le L\le32\) without scanning masks. It then brute-forced all
\(2^{15}\) masks, used the reverse-coordinate transversal above, and advanced
by modular multiplication by \(B^{-1}\). It independently reproduced the full
period-15 row

\[
1935/129/116/756/506/250/4176
\]

with zero survivors and zero unresolved pairs. Thus the three-way partition,
HNF index, and pinned period-15 implementation survived a genuinely different
algorithm.

The attack succeeds against the claimed period-32 product as an evidentiary
proof. The frozen page says the heavy sweeps are outside the bounded gates. The
actual reruns confirm that limitation: `main.py` covers through length 8 with
fused omissions; `extension_main.py` decides bounded L=6 and L=11 overlaps;
`t7_main.py` gives T7 at 15--16 and the full boundary only at 15. No committed
driver, certificate, digest, or independently checkable transcript executes
the reported exact pairs and orbit walks for periods 16--32 (nor the complete
periods 9--14 heavy totals). The 975,915 exact pairs and 233,539,848 candidate
orbits at period 30 are therefore a load-bearing assertion, not a reproducible
finite proof in the frozen artifact. The page's honest disclosure prevents a
misleading coverage reading; it does not supply the missing proof object.

Harness and printed records:
`harness/lot2/independent_period15_boundary.py`,
`harness/lot2/independent_run.log`,
`harness/lot2/mutation_bad_count.log`, and the three author-gate logs in that
directory. Exact commands are in `harness/lot2/README.md`.

## Lot 2 (goc_period32_boundary) — dependency check

The same live parent-ledger read and parent commit as lot 1 were used. L568 is
context/vocabulary and the theorem does not consume its conditional reduction.
The classical order formula is external elementary input. Within this batch,
lot 2 consumes lot 1's bridge and its own T7 lemma. Contract (e) requires cited
batch results to pass first. Lot 1 fails above, and lot 3 (the dedicated T7/P1
audit) is still pending. Hence (e) independently fails at filing time. Even a
later successful T7 audit cannot repair the missing committed period-16--32
computation without a new verification pass.

## Lot 2 (goc_period32_boundary) — verdict

**refuted-as-stated** — the combinatorial procedure and full period-15 row
survived disjoint reproduction, but the period-32 theorem depends on heavy
finite computations absent from the committed evidence surface, and its
batch-internal dependency chain does not pass at this filing.

## Lot 3 (goc_T7_phase_cover_P1) — restatement

PENDING — attacked in a later iteration.

## Lot 3 (goc_T7_phase_cover_P1) — checklist

PENDING — attacked in a later iteration.

## Lot 3 (goc_T7_phase_cover_P1) — weakest steps

PENDING — attacked in a later iteration.

## Lot 3 (goc_T7_phase_cover_P1) — strongest attack

PENDING — attacked in a later iteration.

## Lot 3 (goc_T7_phase_cover_P1) — dependency check

PENDING — attacked in a later iteration.

## Lot 3 (goc_T7_phase_cover_P1) — verdict

PENDING — attacked in a later iteration.

## Lot 4 (L647) — restatement

PENDING — attacked in a later iteration.

## Lot 4 (L647) — checklist

PENDING — attacked in a later iteration.

## Lot 4 (L647) — weakest steps

PENDING — attacked in a later iteration.

## Lot 4 (L647) — strongest attack

PENDING — attacked in a later iteration.

## Lot 4 (L647) — dependency check

PENDING — attacked in a later iteration.

## Lot 4 (L647) — verdict

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — restatement

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — checklist

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — weakest steps

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — strongest attack

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — dependency check

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — verdict

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — restatement

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — checklist

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — weakest steps

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — strongest attack

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — dependency check

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — verdict

PENDING — attacked in a later iteration.

## Independence

- **Committed-clean/no-merge at PREPARE:** `git status` printed a clean tree;
  there was no `MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` printed
  nothing. All later writes are confined to this verifier's seed.
- **Invariant merge-base:** first and current checks give
  `9b36b5b9bea603d9a4b19902368e6f029dd66905` against `main.collatz.g2p`.
  The parent has advanced, but no upstream commit was merged here.
- **Pin resolution:** `git cat-file -e
  9b36b5b9bea603d9a4b19902368e6f029dd66905` succeeded.
- **Archive read:** `git archive
  9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -tf -` streamed the
  committed tree successfully; every subject was extracted with `git archive`,
  never copied from a working tree.
- **Subscriptions:** two auto-wired parent subscriptions were found before any
  message consumption and removed at PREPARE; `fractal radio subs --json` then
  printed `[]` and remained empty.
- **Inbox UUID log:** PREPARE and EXECUTE metadata listings showed zero total
  messages, so there are no UUIDs to record. No inbox body was opened.

## Harness index

All decision arithmetic is exact. The Python legs use stdlib integers and
`Fraction`; floats are never used in a verdict comparison.

- `harness/check_report_contract.py` and its printed record
  `harness/report_contract_check.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/check_report_contract.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/report_contract_check.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/report_contract_check.log
  ```

- `harness/lot1/README.md`, `harness/lot1/independent_coset_bridge.py`, and
  `harness/lot1/independent_run.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_coset_bridge.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_run.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_run.log
  ```

- `harness/lot1/mutation_sign_flip.log` (expected-failure tooth):

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_coset_bridge.py --inject-sign-flip > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/mutation_sign_flip.log 2>&1; test "$?" -eq 1'
  ```

- `harness/lot2/README.md`, `harness/lot2/independent_period15_boundary.py`,
  and `harness/lot2/independent_run.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_run.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_run.log
  ```

- `harness/lot2/mutation_bad_count.log` (expected-failure tooth):

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py --expect-l15-patterns 1934 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/mutation_bad_count.log 2>&1; test "$?" -eq 1'
  ```

- `harness/rerun_pinned_author_gates.py` regenerates
  `harness/lot1/author_shift_gate.log`,
  `harness/lot1/author_order_import_gate.log`,
  `harness/lot2/author_main_gate.log`,
  `harness/lot2/author_extension_gate.log`, and
  `harness/lot2/author_t7_gate.log`. It invokes `git archive` at the pin,
  hashes each extracted driver, caps each subprocess, records all printed
  output and exit status, and fails if any gate fails:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/rerun_pinned_author_gates.py
  ```
