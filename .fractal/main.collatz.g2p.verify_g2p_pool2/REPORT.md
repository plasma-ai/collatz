# Pooled fresh-context verification report

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool2`
- **Frozen author branch:** `main.collatz.g2p`
- **Pinned commit:** `dc7eab8c759a9aad567565a1301e03056373abae`
- **Verification order:** L565, L582, L568, L567, then L566. This differs
  from lot-number order so that the coset target L568 is adjudicated before
  the two target-map rows that name it. Every reference to another lot is
  still classified as target naming or as a substantive batch-internal
  premise; no such reference is silently treated as passing, and there is no
  citation cycle.
- **Frozen-byte read method:** `git archive` from the pin into node scratch,
  never a working tree.
- **Repository-rooted frozen paths read for Lot 1:**
  - `math/g2_divergence/L565_ks_mass_closing_composite/` — `_index.md`,
    `evidence/_index.md`, `evidence/main.py`, all four `doors/*/_index.md`,
    `leads/ks_mass_duplication_tail/_index.md`, and
    `routes/plus_side_linear_cone_occupancy/_index.md`;
  - `math/g2_divergence/div/L343_dwell_cap_theorem/_index.md` and
    `_proof.md` — the read-first tier-1 dependency root, cited and not
    re-proved;
  - dependency cards
    `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
    `math/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`, and
    `math/g2_divergence/div/L341_spray_window_census/_index.md`;
  - source-row cards and code trees
    `math/g2_divergence/div/L536_corridor_entrance_band_package/`,
    `math/g2_divergence/div/L537_corridor_middle_band_wedge_kill/`,
    `math/g2_divergence/div/L538_far_band_window_cap/`, and
    `math/g2_divergence/L539_chain_suffix_visit_cap/` (each `_index.md`,
    `evidence/_index.md`, and `evidence/main.py`);
  - `math/g2_divergence/div/L341_spray_window_census/evidence/_index.md`
    and `evidence/main.py`.
- **Repository-rooted frozen paths read for Lot 5:**
  - `math/g2_divergence/div/L582_finite_word_convergent_completion/` —
    `_index.md`, `_proof.md`, `evidence/_index.md`, and `evidence/main.py`;
  - `math/wall/wallb/d1/L260_schedule_rigidity/` — `_index.md`, `_proof.md`,
    and both evidence code trees. L260(T1) is cited at tier 2 and is not a
    verify target.
- **Repository-rooted frozen paths read for Lot 4:**
  - `math/g2_divergence/L568_coset_minimum_reduction/` — `_index.md`,
    `evidence/_index.md`, and `evidence/main.py`; its `doors/` and `leads/`
    were read only as non-target context;
  - `math/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md`,
    the sole declared corpus dependency;
  - predecessor/context cards under
    `math/g2_divergence/L419_coset_minimum_reduction/`, used only to locate
    the provenance and finite pins that the target statement names.
- **Repository-rooted frozen paths read for Lot 3:**
  - `math/g2_divergence/L567_deep_funnel_identification/_index.md`;
  - dependency cards
    `math/g2_divergence/L543_depth_mantissa_factorization/_index.md`,
    `math/g2_divergence/L544_deep_funnel_single_inequality/_index.md`,
    `math/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md`,
    `math/g2_divergence/L548_pointwise_strata_floor_repair/_index.md`, and
    `math/g2_divergence/L568_coset_minimum_reduction/_index.md`;
  - `math/wall/wallb/connector/L402_am3_arrival_lock/` — `_index.md` and
    its evidence card/code. This missing context root was separately
    extracted by `git archive` from the same pin before it was read.
- **Frozen support tree read by evidence:** `tools/`, archived separately
  from the same pin and injected through `PYTHONPATH`; no editable install
  supplied corpus code to a frozen evidence run.
- **Other frozen lot root, not yet adjudicated:** the L566 root named in the
  frozen-artifact block of `NODE.md`.

## Lot 1 (L565) — restatement

In the shortcut-\(T\)/Syracuse-odd-point convention, L565 asserts an
unconditional theorem about every positive orbit with pairwise distinct
values. If \(N^{bT}_j\) is the lifetime number of level-\(j\), non-dipping
windows beyond the stated corridor threshold, then

\[
  \sum_j (g^*(j)+1)N^{bT}_j2^{-j}<\infty.
\]

It says the corridor wedge cap, far-band cap, and chain-suffix visit cap
finance this sum; says L539 covers every other window class; and then invokes
L343(c) and L330(a) to conclude finite total run mass, the reciprocal-sum
floor, closure of the spray residual, and closure of the DIV face on all
hypothetical divergent orbits. It advertises both an ST route with
\(O(j)\) charge and an ST-free route with \(O(j^2)\) charge.

The same frozen claim surface labels the row `status: proved`, while declaring
four still-open objects: the unassembled window-to-run argument, the
up-window tail after \(j=100000\), the extension of Lemma ST from crossing
windows to every relevant non-dipping window, and the exact
threshold/window-convention pin.

## Lot 1 (L565) — checklist

Canonical modes:

1. **“Almost all” upgraded to “all” — not applicable as a distinct catch.**
   The cited text does not start from an almost-all orbit theorem. Its defect is
   an unproved universal tail and composition, addressed below.
2. **Induction presupposing termination — not applicable.** The displayed
   series comparisons do not use an orbit-termination induction.
3. **Probabilistic or averaging heuristic presented as proof — fails at the
   imported-theorem boundary.** L536 names a tilt/Paley–Zygmund argument but
   its own evidence says it does not reconstruct that argument or the
   entrance-band threshold. L565 spends the resulting Lemma ST and corridor
   closure as financing.
4. **Circular use of a Collatz-equivalent statement — not found.** The
   displayed route is a proposed sufficient mass estimate, not an explicit
   assumption of the Collatz conclusion.
5. **Exceptional sets dropped from density arguments — fails in the
   all-level inventory.** The exact far-band certificate ends at
   \(j=100000\); the infinite up-exit tail is left to an unproved analytic
   law. The claim nevertheless quantifies over the lifetime count at every
   level.
6. **2-adic conjugacy misuse — not applicable.** No shift-to-integers transfer
   is used in the closing chain.
7. **Finite verification cited beyond base-case coverage — fails.** L538's
   finite exact cap covers \(994\le j\le100000\), while KS-MASS is an infinite
   sum. The open G2 door itself asks for an extension or a theorem.
8. **Relaxed or averaged convergence standing in for the orbit — fails as
   evidence coverage.** The author program sums hypothetical envelopes and
   never checks the orbit-window caps or the class-to-run assembly. Its
   convergence output is conditional arithmetic, not convergence of the
   actual lifetime counts.

Named patterns:

1. **Model-class transport instead of entailment — not applicable.** No new
   axiom-system extension is classified by models.
2. **Infinite-family uniformity from finitely many instances — fails.** The
   exact enumeration stops at \(100000\), and the asserted comparison between
   the actual functions \(\Theta_\varepsilon(j)\) and \(r(j)+1\) is replaced
   by arithmetic on two rounded leading slopes. The exact functions are not
   defined in the filing.
3. **Consequence sentences are claim surfaces — fails.** “The (S)-leg closes”
   and “with it the DIV face” are unconditional consequence sentences, even
   though G1–G4 remain open.
4. **Sequence quantifiers require inventory bounds — fails.**
   \(N^{bT}_j\) ranges over lifetime windows for every level, but the exact
   inventory covers only a finite range and selected classes; the missing
   all-class, all-level weld is G1/G2.
5. **Reproducibility notes are claims — survived within their stated narrow
   scope.** The frozen L565 program printed all 15 advertised arithmetic
   checks, and the four dependency programs printed 10, 2, 5, and 5 passing
   checks. Their scope notes explicitly disclaim the missing theorems.
6. **Verdict words spelled in full — applicable to this report, not a
   mathematical inference on the frozen card.** The verdict section uses the
   required unambiguous full form.
7. **Certified-bracket functions fail loudly — no contrary instance found.**
   The relevant evidence uses exact finite arithmetic and does not return a
   cap-exhaustion artifact as a certified bracket.
8. **A harness leg with no failing claim input is decoration — fails for
   whole-statement coverage.** L565's `main.py` can fail if one edits a
   displayed constant, but it consumes no orbit counts and treats every
   financing cap as a named hypothesis. The exact tail countermodel in the
   independent harness leaves all 15 author checks unchanged while making the
   target mass divergent.

The neighbouring dedupe-before-testing discipline is inapplicable because no
orbit-ensemble significance test is used. The evidence-tests-its-own-clauses
discipline fails where it bites: no evidence leg would turn red solely because
the actual up-window cap, Lemma-ST scope extension, or window-to-run
composition were false.

## Lot 1 (L565) — weakest steps

1. **The arithmetic after a genuine cap is sound, but only conditional.**
   With \(g^*(j)+1=O(j)\) and \(N_j\le 2^j/j^3\), the weighted level
   contribution is \(O(j^{-2})\), hence summable. With the ST-free
   \(O(j^2)\) charge and \(N_j\le2^j/j^4\), it is again
   \(O(j^{-2})\). The frozen author program independently reproduces these
   elementary implications. It does not supply either cap.
2. **The threshold calculation proves a proxy statement only.** Exactly,
   \(0.6637-0.6309=41/1250\), so
   \(0.6637j>0.6309j+1\) first holds at \(j=31\). This does not imply
   \(\Theta_\varepsilon(j)>r(j)+1\) for every \(j\ge40\) without the exact
   definitions and additive errors. The G4 door confirms that those data are
   not pinned.
3. **The class-to-run weld cannot be re-derived from the filed premises.**
   L343(c) says that \(\sum_j jR_j2^{-j}<\infty\) suffices for finite run
   mass. L565 still needs a disjoint and exhaustive allocation of every entry
   \(R_j\) to its window classes, with each class's weighting converted to
   \(jR_j2^{-j}\). L539(c) merely quotes that “every other window class” is
   summable, and its evidence says it does not reconstruct the class
   partition or visit cap. The G1 door states that this orbit-run
   decomposition has never been written.

## Lot 1 (L565) — strongest attack

The attack succeeded; it did not fail.

The frozen claim asserts KS-MASS and its DIV-closing consequence at
`math/g2_divergence/L565_ks_mass_closing_composite/_index.md:26-59`, labels
itself proved at lines 60–61, then says at lines 131–146 that the composite has
never been written as one verified argument and that its caps are only named
hypotheses. Each relevant door is `status: open`: G1 says the class-to-run
bookkeeping has never been written, G2 leaves up-exit windows after
\(100000\), G3 leaves the Lemma-ST scope extension, and G4 leaves the
threshold convention.

The programs corroborate the disclosure. L565's evidence begins by saying
that L536–L539 are named hypotheses at tier 0. L536's evidence does not
reconstruct its cocycle/Paley–Zygmund theorems; L537's does not control the
hidden \(O(\log j)\) factor or exact count; L538's does not define \(r(j)\),
enumerate a window, control an asymptotic multiplier, or prove a cap; and
L539's does not reconstruct either its visit cap or class partition. All five
programs reran successfully, so this is not a stale-output mismatch: their
printed scope is narrower than the theorem.

The structurally disjoint harness exhibits two exact entailment
countermodels:

- Let
  \(\widehat\Theta(j)=\lceil6637j/10000\rceil\) and
  \(\widehat R(j)=\lfloor6309j/10000\rfloor+2\). They have the quoted leading
  slopes, but \(\widehat\Theta(40)=\widehat R(40)=27\), so the strict
  all-\(j\ge40\) comparison does not follow from the asymptotics.
- Set an abstract up-window count \(N_j=0\) for \(j\le100000\) and
  \(N_j=\lfloor2^j/j\rfloor\) afterward. It satisfies every finite-range
  zero-count constraint but, since
  \(\lfloor2^j/j\rfloor\ge2^{j-1}/j\), each charged term is at least
  \((664/1000)/2=83/250\); its KS mass diverges.

These are logical countermodels to the *available certificate package*, not
claims about realizable Collatz orbits. They isolate exactly why the missing
G2/G4 premises are load-bearing. The preserved leg is
`harness/l565/verify_l565.py`; its synthetic negative control exits nonzero,
so its passing result is not unconditional decoration.

## Lot 1 (L565) — dependency check

The sanctioned live read is
`git show main.collatz.g2p:math/lemmas.md`, not this frozen worktree's ledger.
The verdict-time read resolved the parent branch at
`c194372133602612a412d3101d74840c0a661b7d`; the ledger snapshot's SHA-256 is
`5848a86fab1a44bf4ca085ceb35a49739ee94e7363a5f33e61fd78ff4449f63e`.

- L325: proved, tier 1, no stale mark — admissible.
- L330: proved, tier 1, no stale mark — admissible.
- L343: proved, tier 1, no stale mark — admissible and cited rather than
  re-proved.
- L536, L537, L538, and L539: each proved, tier 0, no stale mark —
  inadmissible as a load-bearing premise under contract (e).
- L341: proved, tier 0, no stale mark. It is at least definitional context
  directly and is substantive through L539's explicit L341(vi) import cone;
  classifying it as terminology only cannot cure the four direct tier-0
  premises.

The frozen statement expressly says it is “consuming each live filing at its
own tier 0”; thus there is no ambiguity about load-bearing use. On the current
reading, (e) fails outright. On the hypothetical pending-promotion reading,
promoting those source rows would remove only this dependency-grade failure:
G1–G4 and the lack of a whole composition would still refute the pinned
unconditional statement. The batch contains no cycle in which L565 is rescued
by a later lot.

## Lot 1 (L565) — verdict

**refuted-as-stated**

The pinned `statement:` is an unconditional universal KS-MASS theorem with
unconditional DIV-closing consequences. Its proof surface simultaneously
admits four load-bearing open gaps; its only evidence proves conditional
series arithmetic; and four directly consumed dependencies stand below the
contract's tier floor. A conditional target map saying “if G1–G4 and the
source caps hold, then the displayed series arithmetic closes” would be
different, weaker text. That is not the frozen claim.

## Lot 2 (L566) — restatement

PENDING.

## Lot 2 (L566) — checklist

PENDING.

## Lot 2 (L566) — weakest steps

PENDING.

## Lot 2 (L566) — strongest attack

PENDING.

## Lot 2 (L566) — dependency check

PENDING.

## Lot 2 (L566) — verdict

PENDING.

## Lot 3 (L567) — restatement

In the shortcut-\(T\), plus-lane convention, L567 claims that three named
residuals are one and the same object: the unbounded-depth CARRY residual, the
3-adic kernel's pointwise gap, and L568's windowed coset-minimum target. It
offers three mechanisms as witnesses: a 2-adic depth–mantissa factorization,
3-adic arrival canonicalization, and a density/complexity inequality. It adds
the L545 pricing claim that aggregate Fourier, moment, and completion methods
cannot reach the pointwise target, then concludes that one increment on L568
advances all three programs.

The rider sharply limits the only in-tree tier-1 identity. L548 identifies the
\(f=1\) kernel object with a coset-segment minimum modulo \(3^{2k_1}\), while
L568 concerns S-unit conductors \(|2^A-3^K|\). L567 states that no transport
or index-3 descent between those families exists and calls the alleged weld
only “residual NAMING,” not an identity. Thus the frozen surface simultaneously
claims a one-object identification and records its missing identity weld.

## Lot 3 (L567) — checklist

Canonical modes:

1. **“Almost all” upgraded to “all” — not applicable as a literal
   almost-everywhere argument.** The universal-tail defect comes from an
   unwarranted canonicalization import, not an “almost all” premise.
2. **Induction presupposing termination — not applicable.** No terminating
   Collatz induction is displayed.
3. **Probabilistic or averaging heuristic presented as proof — fails at the
   identification step.** A density demand \(1/(a+1)\), available-mass
   comparison \(3/(5a^3)\), and aggregate-pricing statements constrain
   possible methods; they do not prove a bijection or equality among three
   residual objects. L567 supplies no additional implication.
4. **Circular use of a Collatz-equivalent statement — not applicable.** The
   claim is a target map and does not assert the missing target bound.
5. **Exceptional sets dropped from density arguments — does not fail on the
   cited definition.** L543 defines “supply is dead” as *at most one*
   realizer per pinned demand and block, not zero. L567's shorthand is
   dangerous in isolation, but its explicit L543 citation preserves that
   sporadic singleton; no density exception is needed for the adverse
   identity finding.
6. **2-adic conjugacy misuse — fails.** The exact 2-adic pair
   factorization, a separately asserted 3-adic canonicalization, and a
   density inequality do not entail that their global residuals are one
   coset family. The missing conductor weld is precisely the required
   cross-system entailment.
7. **Finite verification beyond base-case coverage — fails through L402.**
   L402's in-tree evidence checks only word determination on bounded starts
   and lengths. Its canonicalization, 100%-tail, and typing clauses are
   adopted from an external source. L567 consumes those clauses as a
   universal witness.
8. **Relaxed or averaged convergence standing in for an actual orbit — not
   applicable as a convergence theorem.** The density objects are misused as
   identification evidence, addressed in item 3, but no averaged dynamical
   convergence is itself asserted.

Named patterns:

1. **Model-class transport instead of entailment — fails.** Three mechanisms
   are said to point toward the same target type, and mechanism-level
   distinctness is then used to earn “ONE object.” Targeting the same model
   class is not an identity theorem; an explicit map in both directions is
   absent.
2. **Uniformity over an infinite family from finitely many instances —
   fails.** The only local L402 computation covers fixed bounded start/length
   ranges and clause (i), while L567 uses the unbounded canonical tail and
   global typing from clauses (ii)–(iv).
3. **Consequence sentences are claim surfaces — fails.** “One increment
   advances” all three lanes and “do not fund the same lane twice” follow
   only if the advertised identity is already proved. The rider says the
   L548-to-L568 identity is not proved.
4. **Sequence quantifiers carry inventory bounds — fails.** “Unbounded-scale
   germ revisits” and “the infinite tail of any hypothetical deep-horn orbit”
   are promoted into one global residual without a stated inventory map
   joining the L543 pair schedules, L402 word classes, and L568 conductor
   windows.
5. **Reproducibility notes are claims — fails.** L567 has no evidence leg of
   its own. Its “How to verify” section says mechanism-level independence is
   checked by reading and explicitly says the page carries no independent
   proof of the quantitative imports. Reading provenance is not a
   reproduction of the identity.
6. **Verdict words spelled in full — not applicable to the frozen
   mathematical statement.** This report uses the mandated full word in the
   verdict section.
7. **Certified-bracket functions fail loudly — not applicable.** No capped
   numerical enclosure is part of L567's own absent evidence.
8. **A harness leg with no failing input is decoration — not applicable to
   an author leg, because there is none.** The verifier leg has a real mutant:
   changing the predicted valuation at \((1,3)\) is detected. The absence of
   a claim leg is handled by the evidence-coverage discipline.

Under the pointed-elsewhere disciplines, no orbit-ensemble significance
calculation is used, so dedupe-before-testing is not a separate issue. The
evidence-tests-its-own-clauses rule fails directly: L567 has no `evidence/`
tree, yet its central identity and consequence are theorem-surface clauses.

## Lot 3 (L567) — weakest steps

1. **Depth–mantissa factorization re-derived.** Write
   \(x+1=2^dm\) and \(x'+1=2^{d'}m'\), with \(m,m'\) odd. If
   \(d<d'\), then
   \(x-x'=2^d(m-2^{d'-d}m')\) has odd bracket, hence valuation \(d\);
   the other unequal-depth case is symmetric. If \(d=d'\), the valuation is
   \(d+v_2(m-m')\). The congruence-expulsion clause follows immediately.
   The independent harness checked all 523,776 distinct positive odd pairs
   through 2047 and every 344,405 nonvacuous expulsion scale.
2. **The conductor rider re-derived.** Suppose
   \(3^{2k}=|2^A-3^K|\), \(k\ge1\), with nonnegative \(A,K\). If
   \(K\ge1\), reduction modulo \(3\) would force \(3\mid2^A\), impossible.
   Thus \(K=0\) and \(2^A-1=3^{2k}\). The cases \(A=0,1,2\) are immediate;
   for \(A\ge3\), the two sides are respectively \(7\) and \(1\bmod8\), a
   contradiction. Moreover LTE gives
   \(v_3(2^{2\cdot3^r}-1)=v_3(4^{3^r}-1)=r+1\); starting from order \(2\)
   modulo \(3\), this yields
   \(\operatorname{ord}_{3^{2k}}(2)=2\cdot3^{2k-1}\). Therefore the order
   of \(8=2^3\) is one third as large, so
   \([\langle2\rangle:\langle8\rangle]=3\). Direct enumeration confirmed the
   index for \(k=1,\ldots,5\), and an independent finite search found no
   S-unit collision in 104,661 \((A,K)\) cells with \(k\le60\).
3. **The claimed identity cannot be re-derived.** L548 stops at the
   power-of-three conductor and explicitly says no S-unit weld is asserted.
   L567's own statement repeats that the weld is only naming and that a new
   conductor-transport or subgroup-descent claim is required. No combination
   of the valid factorization and rider arithmetic supplies that missing
   map.

## Lot 3 (L567) — strongest attack

The strongest attack is the internal contradiction exhibited in
`tmp/execute/l567_statement_warrant_attack.txt`. The IDENTIFICATION clause
says the three residuals “are ONE object” (`_index.md:24-28`). In the same
statement, the rider says the funnel weld to L568 is “only as residual NAMING
under L548, not as an identity with L568's S-unit-conductor family” and that
the missing transport/descent must be a new claim (`_index.md:59-70`). The
card then lists `identity_weld` as an open door and repeats that the bridge is
not filed (`_index.md:89-94`, `142-146`). The two readings cannot both support
the theorem-surface consequence: naming analogous targets is not their
identity.

The provenance audit independently lands. L567 uses L402's canonicalization,
100%-tail, and typing clauses, but L402 says only clause (i) is checked in-tree
and clauses (ii)–(iv) are adopted at source standing. L567 uses L545's exact
kernel pseudorandomness, counting law, and route closures, but L545 says only
its decimal bracket is checked and those objects are not even defined in the
corpus. L544 similarly fences its key objects as undefined source vocabulary.

The structurally disjoint harness `harness/l567/verify_l567.py` attacks the
executable core without author code. It exhausts the L543 factorization,
searches the stated conductor obstruction in a bounded exact box, directly
enumerates \(\langle2\rangle\) and \(\langle8\rangle\), and confirms that the
125-byte arithmetic-rider sentence is byte-identical on L566 and L567. All
checks and the mutant detector passed. These successes validate the rider's
*obstruction*; they cannot turn that obstruction into the absent weld.

## Lot 3 (L567) — dependency check

At verdict filing I reread the live parent ledger by
`git show main.collatz.g2p:math/lemmas.md`; the snapshot is
`tmp/execute/live_ledger_at_l567_verdict.md`.

- L402, L543, L544, and L545 are each `status: proved`, tier 0, with no stale
  mark. L567 expressly says they are consumed, and its identification uses
  their substantive canonicalization, factorization, density, and pricing
  clauses.
- L548 is `status: proved`, tier 1, with no stale mark. Its exact scope,
  however, is the \(f=1\) power-of-three-conductor identity; it affirmatively
  supplies no weld to L568.
- L568 is tier 0 in the live ledger and was adjudicated first in this batch.
  Its verdict above is adverse because its recursive offset-windowed family
  is not established.

Dual reading of L568 does not change the result. If L568 is only the
identification target/terminology, it is exempt from contract (e), but the
four explicitly consumed tier-0 witness rows already fail (e). If L567 needs
L568's recursive family as a substantive premise for “ONE object,” then the
batch-internal rule also fails because L568 did not pass. There is no citation
cycle: L568's statement does not consume L567, and L568 was checked before
L567.

## Lot 3 (L567) — verdict

**refuted-as-stated.** The claim asserts a one-object identity while its own
rider and open door say the essential L548-to-L568 weld is naming only and
does not exist. Its universal canonicalization and pricing witnesses also
come from explicitly consumed tier-0 rows, so contract (e) fails independently.
The valid depth–mantissa and conductor-obstruction arithmetic does not repair
the missing map. This report earns and asserts no tier.

## Lot 4 (L568) — restatement

In the \(T\) plus \(3n-1\)-twin convention, L568 starts with an elementary
arithmetic object. For odd \(D\), a unit \(b\bmod D\) determines the
\(\langle2\rangle\)-coset \(C=b\langle2\rangle\), with least positive
representative \(m(C)\). It asserts exact identities between the periodic
2-adic digits of \(-b/D\), zero runs, \(m(C)\), the negated coset, and the
subgroup test \(-1\in\langle2\rangle\).

The claim then makes a much stronger target-map assertion: every named hover,
corner, locked-wall, periodic-kernel, and twin geometry is *exactly and
bidirectionally* an offset-windowed small-representative event for one
recursively generated family at conductors
\(D=|2^A-3^K|\). It states a hover-coset transport form, eight checked
transitions, nine exact full-period minima, a least-chain-head consequence,
and four finite “shape uniqueness” pins. It explicitly does **not** assert a
lower bound for a windowed minimum; the advertised result is the reduction to
that missing object, not the missing bound.

## Lot 4 (L568) — checklist

Canonical modes:

1. **“Almost all” upgraded to “all” — not applicable as that literal
   move.** No almost-everywhere theorem is quoted. The nearby defect is a
   finite-to-family and full-period-to-windowed jump, checked separately
   below.
2. **Induction presupposing termination — not applicable.** Neither the
   elementary identities nor the stated reduction uses a termination
   induction.
3. **Probabilistic or averaging heuristic presented as proof — fails on the
   shape consequence.** The statement promotes the survival of a
   chain-deduped pooled null, after a raw iid/Poisson null fails on 13 of 64
   conductors, into part of “the unique surviving statement shape.” No
   theorem or target evidence turns that calibration experiment into
   uniqueness.
4. **Circular use of a Collatz-equivalent statement — not applicable.** L568
   does not purport to prove the missing coset bound or a Collatz kill.
5. **Exceptional sets dropped from a density argument — not applicable.**
   No density conclusion is used as the elementary identity proof.
6. **2-adic conjugacy misuse — fails at the composed seam.** The periodic
   rational-digit identities are valid, but they do not by themselves
   identify integer-orbit locked blocks with offset windows. The card itself
   says the transport law is full-period while the wall object is
   offset-windowed, the scope fences do not overlap, and the connecting
   corollary is unwritten. Thus a true rational 2-adic model is being used
   beyond the proved integer/offset entailment.
7. **Finite verification cited beyond base-case coverage — fails.** The
   statement lists 299 blocks, eight rung pairs, nine rungs, 64 conductors,
   and four demonstration conductors, then concludes that one recursively
   generated family is the exact bidirectional target and that its displayed
   shape is unique. The finite qualifications do not establish those
   family-wide/composed conclusions.
8. **Relaxed or averaged convergence standing in for an actual orbit — not
   applicable as a convergence claim.** The pooled-null language is a
   calibration, not a proof that an averaged process converges; its improper
   use is the shape-uniqueness consequence in items 3 and 7.

Named patterns:

1. **Model-class transport instead of entailment — not applicable in its
   axiom-extension form.** The relevant missing entailment is instead the
   explicit full-period-to-offset transport seam.
2. **Uniformity over an infinite family from finitely many instances —
   fails.** Eight consecutive transitions and nine minima are evidence about
   those rungs only. No recurrence theorem in the target evidence yields the
   asserted recursive-domain family.
3. **Consequence sentences are claim surfaces — fails.** “So the family is
   attackable on least chain heads only” is stronger than the proved divisor
   lemma, unless “attackable” and the chain reduction are defined and proved.
   Likewise, the finite null/collapse witnesses do not entail “the unique
   surviving statement shape.”
4. **Sequence quantifiers carry inventory bounds — fails.** The statement
   does not define the rung inventory or the exponent in
   \(\pm3^b(D_{k-1})^{-1}\langle2\rangle\). Its opening \(b\) is an arbitrary
   unit, while the contextual source uses a rung-dependent exponent \(b_k\).
   Thus the recursive-family quantifier is not well-formed on the claim
   surface without importing source-only vocabulary.
5. **Reproducibility notes are claims — fails twice.** There is no target
   evidence leg for the reduction, transport law, nine-rung minima, 299-block
   identity, 13/64 statistic, or \((149,94)\) first-failure assertion. In
   addition, `evidence/_index.md` says every verdict uses exact integers,
   while `evidence/main.py:137` decides a conjunct with
   `int(math.log2(d_mod / m_c))`. The adjacent exact bracket prevents that
   float from creating a false positive for the tested formula, but the
   reproducibility claim itself is false.
6. **Verdict words spelled in full — not applicable to the frozen
   mathematical statement.** This report uses the mandated full word in the
   verdict section.
7. **Certified-bracket functions fail loudly — not applicable.** The author
   leg has no capped enclosure routine. Its exact integer bracket is
   independently reproduced without floating point.
8. **A harness leg with no failing input is decoration — passes for the
   elementary layer only.** Both the author and independent legs can fail on
   bad identities; the independent negative control flips a digit at
   \((D,b)=(7,1)\) and is detected. The problem is absent legs for the
   composed clauses, not tautology in the identity leg.

Under the two pointed-elsewhere disciplines: no orbit-ensemble significance
claim is accepted without the dedupe-before-testing rule; the target does say
“chain-deduped,” but supplies no reproducible statistical leg, so no
significance conclusion is credited. More decisively, the
evidence-tests-its-own-clauses rule fails: the frozen evidence page expressly
excludes the reduction, transport law, nine-rung minima, and every windowed
constant from what `main.py` checks.

## Lot 4 (L568) — weakest steps

1. **Elementary run/minimum identities re-derived.** Ordinary binary long
   division of \((D-b)/D\) gives a purely periodic word. Complementing it
   gives the real period of \(b/D\), and reversing the period changes forward
   powers of \(2\) to inverse powers, yielding the least-significant-first
   2-adic digits of \(-b/D\). At offset \(t\), the state is the representative
   of \(b2^{-t}\bmod D\); a zero digit halves an even representative, so a
   maximal zero block has length \(v_2(b_t)\). Since the coset minimum is odd,
   its successive doublings remain below \(D\) for exactly
   \(\lfloor\log_2(D/m(C))\rfloor\) steps, proving the full-period maximum.
   The independent harness verifies the actual run-closing witness sets, not
   merely equal counts.
2. **Sieve lemma re-derived, but its prose consequence does not follow
   formally.** If a nonprincipal coset minimum \(m\) had a divisor
   \(d>1\) lying in \(\langle2\rangle\), then \(d\) is a unit modulo \(D\)
   and \(m/d\equiv m d^{-1}\pmod D\) would be a smaller positive element of
   the same coset, contradiction. This proves the stated divisor property.
   It does not define or prove that every remaining search may be restricted
   “only” to least chain heads.
3. **The load-bearing offset weld cannot be re-derived.** The statement needs
   a bidirectional map from every named residual geometry to offset-windowed
   events in the ladder family. The target supplies neither definitions nor
   a proof of this map. Its standing paragraph says the relevant scopes “do
   not yet overlap cleanly,” and its roadmap says the
   full-period-to-windowed transport corollary is “unwritten.” That is exactly
   the implication the REDUCTION clause requires.

## Lot 4 (L568) — strongest attack

The strongest attack is an exhibited statement-versus-warrant contradiction,
preserved in `tmp/execute/l568_statement_warrant_attack.txt`.

The frozen statement (`_index.md:24-35`) says every named residual geometry
“is exactly and bidirectionally” an offset-windowed event for one recursive
family. It also asserts the transport and nine exact minima
(`_index.md:47-53`). The frozen evidence page, however, says its leg certifies
*exactly* the elementary identities and that “the residual-geometry reduction,
the transport law, [and] the nine-rung minima” remain unverified
(`evidence/_index.md:31-37`). The target card then acknowledges that the
full-period and offset-window scopes do not overlap
(`_index.md:171-181`) and calls their connecting corollary unwritten
(`_index.md:208-210`). This attack lands: an openly unwritten implication is
load-bearing for the theorem statement.

I separately tried to falsify the portion that *is* executable. The author
quick and full runs each printed eight passing checks. The disjoint harness
`harness/l568/verify_l568.py` uses real binary long division plus
complement/reversal and forward doubling, rather than the author's
inverse-halving recurrence. It exhaustively checked all 13,230 unit pairs for
odd \(3\le D\le255\), then the two signs at \(D=5,13,7153,5077565\).
It checked 2,002,280 digits across the largest rung's two signs, exact closer
witness sets, the sign split, and the sieve; all printed checks passed. It
also independently found \(m=1\) on the plus \((19,12)\) coset, confirming
the principal-coset pin. The negative control was detected. Thus no
counterexample was found to the elementary layer; this makes the absent
composition, rather than a small arithmetic bug, the precise failure.

## Lot 4 (L568) — dependency check

At verdict filing, I read the live ledger from the parent branch's committed
bytes with `git show main.collatz.g2p:math/lemmas.md`; the snapshot is
`tmp/execute/live_ledger_at_l568_verdict.md`.

- L545 is `status: proved`, tier 0, with no stale mark. L568's frontmatter
  declares `depends_on: [L545]`, and the statement twice says L545 is
  “consumed.”
- Source-registry ids L385, L406, L408, L409, and L410 have no claim-ledger
  rows. They are the named warrants for REDUCTION, BOTH PRIMES, RECURSIVE
  DOMAIN, and SHAPE UNIQUENESS.
- L568 itself is `status: proved`, tier 0; that is the audited target, not a
  premise.

Dual reading:

1. **Consumed-premise reading:** contract (e) fails outright because L545 is
   below tier 1, and the other load-bearing source rows are absent from the
   ledger.
2. **Provenance-only/bundled-assertion reading:** treating those names as mere
   provenance makes L568 responsible for proving the clauses itself. Its only
   evidence explicitly excludes them, and the card admits the crucial
   full-period-to-offset implication is unwritten. The claim therefore still
   fails independently of dependency classification.

L567 and L566 are mentioned only in non-statement significance prose and are
not used to prove L568, so there is no batch-internal dependency or cycle.

## Lot 4 (L568) — verdict

**refuted-as-stated.** The elementary coset identities survived a
structurally disjoint exact-arithmetic attack, but the theorem's central
bidirectional offset-windowed reduction has an explicitly unwritten transport
corollary, multiple asserted clauses have no evidence leg, and the sole
declared corpus dependency is tier 0. The finite shape pins do not repair any
of those failures. This report earns and asserts no tier.

## Lot 5 (L582) — restatement

For an arbitrary finite binary word \(u\) of length \(N\) containing
\(O\ge1\) ones, L582 defines the exact affine carry \(c_u\). It asserts that
the last one makes \(c_u\) a unit modulo \(3\), that \(2\) generates
\((\mathbb Z/3^O\mathbb Z)^\times\), and hence that arbitrarily large
exponents \(E\) solve

\[
  2^E\equiv c_u\pmod{3^O}.
\]

For every such \(E\) satisfying the two displayed size conditions, the
positive integer

\[
  n_E=\frac{2^E-c_u}{3^O}
\]

follows exactly the prescribed shortcut-\(T\) branches, lands after \(N\)
steps at \(2^{E-N}\), and reaches \(1\). Finally, the terminal parity tail is
\(0^{E-N}(10)^\infty\). Its scores lie below every nonnegative score already
displayed inside the finite word, so any finite-prefix \(D3\) maximum and
corresponding pd equality are unchanged.

## Lot 5 (L582) — checklist

Canonical modes:

1. **“Almost all” upgraded to “all” — survives.** The proof treats an
   arbitrary finite word with \(O\ge1\); no density-one or almost-all input is
   promoted.
2. **Induction presupposing termination — survives.** The only induction is
   the finite valuation induction
   \(v_3(4^{3^{k-1}}-1)=k\). Convergence of \(n_E\) is then witnessed by the
   explicit power-of-two endpoint, not assumed.
3. **Probabilistic or averaging heuristic presented as proof — not
   applicable.** Every step is a congruence, valuation, residue-class, or
   orbit identity.
4. **Circular use of a Collatz-equivalent statement — survives.** L260(T1)
   supplies only the finite parity-vector bijection. The construction does
   not assume that arbitrary positive orbits converge; it constructs a
   particular seed whose endpoint is a power of two.
5. **Exceptional sets dropped from density arguments — not applicable.**
   There is no density argument. The all-zero word is excluded explicitly by
   \(O\ge1\), exactly where the primitive-root congruence is formulated.
6. **2-adic conjugacy misuse — survives.** The finite
   words-to-residues statement is used only to identify a residue class
   modulo \(2^N\). Positivity and integrality of the chosen ordinary integer
   are checked separately.
7. **Finite verification cited beyond base-case coverage — survives.** The
   author's 502-word run is explicitly fenced at lengths 1--8. Universality
   comes from the symbolic proof. The independent run extends the finite
   attack to 2,036 words through length 10 but likewise does not promote that
   fence into a proof.
8. **Relaxed or averaged convergence standing in for the actual orbit —
   survives.** Both evidence routes use the actual shortcut map through the
   prefix, and the proof gives the exact all-even descent from
   \(2^{E-N}\) to \(1\).

Named patterns:

1. **Model-class transport instead of entailment — not applicable.** No
   extension of an axiom or certificate class is being classified.
2. **Infinite-family uniformity from finitely many instances — survives.**
   The exponent progression has exact modulus \(2\cdot3^{O-1}\) for every
   \(O\ge1\), and the size threshold depends explicitly on \(N\) and \(c_u\).
3. **Consequence sentences are claim surfaces — survives separate attack.**
   The implications “realizes \(u\),” “reaches \(1\),” and “the displayed
   D3/pd certificates survive” were checked separately rather than inferred
   from endpoint algebra alone.
4. **Sequence quantifiers carry inventory bounds — survives.** The inventory
   is all finite words, with arbitrary finite \(N\), and the condition
   \(O\ge1\) is in the statement. No infinite orbit inventory is quantified.
5. **Reproducibility notes are claims — survives as written.** The frozen
   author command printed exactly 502/502 words, the \(O=3039\) order
   certificate, and its advertised final success line. Its scope is narrower
   than clause (iv), as recorded below.
6. **Verdict words spelled in full — applicable to this report.** The verdict
   section uses the required unambiguous form.
7. **Certified-bracket functions fail loudly — not applicable.** Neither
   evidence route returns numerical enclosures or capped brackets.
8. **A harness leg with no failing input is decoration — survives for the
   verifier leg.** With `--negative-control`, the independent program changes
   the composed carry for \(u=(1)\) from \(1\) to \(2\), prints the concrete
   mismatch, suppresses its table, and exits 1. The ordinary run checks both
   sides of that equality.

The two pointed-elsewhere disciplines give one non-mathematical finding.
Deduplication before statistical testing is inapplicable because there is no
statistical sample. The frozen author's evidence does **not** exercise clause
(iv): no D3 or pd calculation occurs in `evidence/main.py`. Thus the author
evidence leaves that statement surface unwatched under
`node_authoring.md`'s evidence rule. This verifier's independent closed-form
tail leg supplies a red-capable reproduction, but it remains in the node seed
unless the commissioner adopts it; no tier is asserted here.

## Lot 5 (L582) — weakest steps

1. **Primitive-root step.** Put
   \(a_k=4^{3^{k-1}}\). The base \(a_1=4=1+3\) is exact. From
   \(a_k=1+q3^k\), \(3\nmid q\), cubing gives

   \[
     a_{k+1}=1+q3^{k+1}+q^2 3^{2k+1}+q^3 3^{3k},
   \]

   and the last two terms vanish modulo \(3^{k+2}\). Hence
   \(v_3(a_k-1)=k\). It follows that \(4\) has order \(3^{O-1}\) modulo
   \(3^O\). Since
   \(\operatorname{ord}(4)=\operatorname{ord}(2)/
   \gcd(2,\operatorname{ord}(2))\), an odd order for \(2\) would equal the
   order of \(4\); but an odd power of \(2\) is \(2\), not \(1\), modulo
   \(3\). Therefore the order of \(2\) is twice that of \(4\), namely
   \(2\cdot3^{O-1}\).
2. **Endpoint congruence versus actual branches.** Endpoint algebra alone
   could be spurious if \(n_E\) followed a different branch word. Realizers
   of \(u\) lie in
   \(3^O x+c_u\equiv0\pmod{2^N}\), a single residue class because \(3^O\)
   is odd. L260(T1) says the realizers of \(u\) themselves form one residue
   class modulo \(2^N\). The former class contains the latter, so the two
   classes coincide; \(E\ge N\) places \(n_E\) in it.
3. **Infinite D3 tail.** For a position \(s<N\), the largest score after the
   cutoff is exactly

   \[
     \max\{-2(N-s),\,3-2(E-s)\}.
   \]

   The first term is the depth-zero value at time \(N\); the second is the
   first visit to \(1\) at time \(E\), and all later cycle terms decrease.
   Since \(E-N\ge2\), this maximum is negative. The \(k=0\) score inside the
   prefix is nonnegative, so the full \(D3\) maximum equals the displayed
   finite-prefix maximum and the pd predicate is unchanged.

## Lot 5 (L582) — strongest attack

The most dangerous implication was “the affine congruence solution realizes
the word.” A composite formula derived under assumed branches does not by
itself force a seed to take those branches. I attacked that implication in
the opposite direction from the author evidence: for each \(N\le10\), the
independent harness enumerates all \(2^N\) residues first, advances each under
the true \(T\), and builds the parity-cylinder table. It then enumerates the
2,036 nonzero words in reverse mask order, derives \(c_u\) by affine branch
composition, solves the discrete logarithm by baby-step/giant-step, and
compares \(n_E\bmod2^N\) with the independently built cylinder. No mismatch
occurred; actual prefix simulation also matched every word and endpoint.

I separately tried to make the periodic terminal tail create a later D3
maximum, an implication the author evidence never tests. The harness does not
truncate that tail: it evaluates its exact supremum by the displayed
two-term formula. Every one of the 2,036 rows has a negative largest
post-cutoff score. The proof above shows why this is uniform in \(N,u,E\), so
the finite run is adversarial corroboration rather than extrapolation.

The preserved output table is
`harness/l582/completion_table.jsonl` (2,036 rows, SHA-256
`aa36d1fd8689fe03b6017ab76713f28b25851bc651b56c481105c2e1709fde77`).
Each row records \(N,u,O,c_u,E\), the residue and endpoint data, all
finite-prefix D3 values and pd positions, and the largest post-cutoff score.
The injected carry error is an exhibited failing input. These attacks found
the author's missing evidence coverage but no false mathematical clause or
unproved load-bearing step.

## Lot 5 (L582) — dependency check

At verdict filing, `git show main.collatz.g2p:math/lemmas.md` resolved the
parent branch at `c194372133602612a412d3101d74840c0a661b7d`; the saved
snapshot has SHA-256
`5848a86fab1a44bf4ca085ceb35a49739ee94e7363a5f33e61fd78ff4449f63e`.

L260, the only `depends_on` row and the only substantive external premise,
stands `proved`, tier 2, with no stale mark. Its T1 clause is exactly the
finite words-to-residue-classes bijection used above. L582 itself stands
proved at tier 0, but it is the audit target rather than a premise.

The D3 and pd symbols are quoted corpus definitions, not imported theorem
assertions. For this constructed eventually periodic orbit their
well-definedness is immediate from the explicit finite prefix followed by a
tail whose scores tend to \(-\infty\); the tail comparison was re-derived
above. The consumption note's route references are applications after the
proof and carry no premise used by clauses (i)--(iv). Contract (e) therefore
passes without a dual reading.

## Lot 5 (L582) — verdict

**refutation-failed.** The universal proof survives the branch-sufficiency,
primitive-root, integer-positivity, and infinite-tail attacks, and its sole
load-bearing citation passes contract (e). The frozen author evidence omits a
D3/pd leg, so it is not by itself whole-statement evidence; the disjoint
verifier harness supplies that missing attack surface but remains a
commissioner-adoption decision. This report earns and asserts no tier.

## Independence

1. **Committed-clean/no-merge PREPARE result.** `git status` showed no tracked
   modification and only this node's own then-uncommitted seed directory;
   there was no `MERGE_HEAD` or conflict marker.
   `git log --merges main.collatz.g2p..HEAD` printed nothing.
2. **Invariant merge base.** First-iteration
   `git merge-base HEAD main.collatz.g2p` printed
   `dc7eab8c759a9aad567565a1301e03056373abae`, equal to HEAD and recorded as
   the literal base for later comparisons.
3. **Pin resolution.**
   `git cat-file -e dc7eab8c759a9aad567565a1301e03056373abae` exited 0.
4. **Committed-byte extraction.** `git archive --format=tar
   dc7eab8c759a9aad567565a1301e03056373abae math/g2_divergence` produced an
   archive with 1,991 entries and SHA-256
   `343199996ee9dd79c51d346224a67ac38d8e10510de130107a743e0656d20be7`;
   the artifact was extracted from that archive, never read from an author
   working tree. The separately archived L260 tree has 17 entries and
   SHA-256
   `bb46d5fe266adaac28582b5adedd7875c1d8a2642f70b9c2d1d66cdab600a5d0`;
   the separately archived `tools/` tree has 45 entries and SHA-256
   `7fb6cc9356bb3ee736c0289658c0feefbb60b92448dd28cdcd094ce100de4739`.
5. **Subscription check.** PREPARE found two auto-wired parent subscriptions
   and removed both before any message was consumed. The first PLAN saw an
   empty table; EXECUTE independently reran `fractal radio subs --json` and
   read `[]`. No subscription has been added.
6. **Inbox UUID log.** `fractal radio messages --all --json` printed `[]`.
   There are no UUIDs to log and no message body was opened.
   At verdict filing, the subscription and inbox metadata commands again
   printed `[]` and `[]`, respectively.
7. **Second PREPARE isolation pass.** Before this verdict pass,
   `git status` was committed-clean; `MERGE_HEAD` did not resolve;
   `git log --merges main.collatz.g2p..HEAD` printed nothing; and the sole
   conflict-marker grep hit was instructional prose in
   `wiki/math_authoring.md`. The merge base remained literal
   `dc7eab8c759a9aad567565a1301e03056373abae`, unchanged from the first
   pass. Both the seed pin
   `f372071c8d662b6387106d16d5453362d52dcf81` and the artifact pin
   `dc7eab8c759a9aad567565a1301e03056373abae` resolved. Artifact reads
   continued from the `git archive` extraction, never a working tree.
   `fractal radio subs` printed an empty table, and inbox metadata printed
   zero messages; there are no second-pass UUIDs to log and no body was
   opened.

## Harness index

- **Independent L565 refutation leg:**
  `harness/l565/verify_l565.py`.
  Exact rerun from repository root:
  `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l565/verify_l565.py --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen`.
  It printed 24 passing checks and `FINDING CONFIRMED`; exit 0. Exact
  arithmetic only (`int`, `Fraction`), no floats.
- **Independent-leg negative control:** the same command with
  `--root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/execute/negative_control_l565`
  printed `FINDING NOT REPRODUCED`; exit 1 as expected.
- **Frozen L565 author evidence:**
  `cd .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen/math/g2_divergence/L565_ks_mass_closing_composite/evidence && PYTHONPATH=../../../../tools ../../../../../venv/bin/python main.py --quick`.
  The canonical absolute-variable form used in the run is recorded in
  `tmp/execute/RECORD.md`; it printed 15 checks pass and exited 0.
- **Frozen dependency evidence:** with
  `PYTHONPATH="$NODE_DIR/tmp/frozen/tools"` and
  `"$NODE_DIR/tmp/venv/bin/python"`, run `main.py --quick` from each frozen
  evidence folder for L536, L537, L538, and L539. The printed counts were
  10/10, 2/2, 5/5, and 5/5; all exited 0. Exact commands and output paths are
  in `tmp/execute/RECORD.md`.
- **Independent L582 reproduction and tail attack:**
  `harness/l582/verify_l582.py`. Exact rerun:
  `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen --max-length 10 --jsonl .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/completion_table.jsonl`.
  It printed 9/9 grouped checks over 2,036 words and exited 0. Python integers
  only; no floats, randomized choices, or cap-returned estimates.
- **L582 table:** `harness/l582/completion_table.jsonl`, one exact witness row
  per checked word; 2,036 rows, 484,827 bytes, SHA-256
  `aa36d1fd8689fe03b6017ab76713f28b25851bc651b56c481105c2e1709fde77`.
- **L582 negative control:** rerun the independent script with
  `--max-length 6 --negative-control` and omit `--jsonl`. It prints the
  \(u=(1)\) carry mismatch and exits 1. The captured output is
  `tmp/execute/l582_negative_control.txt`.
- **Frozen L582 author evidence:** set
  `NODE_DIR="$(pwd)/.fractal/main.collatz.g2p.verify_g2p_pool2"` and run
  `(cd "$NODE_DIR/tmp/frozen/math/g2_divergence/div/L582_finite_word_convergent_completion/evidence" && "$NODE_DIR/tmp/venv/bin/python" main.py)`.
  It printed 502/502 words and the \(O=3039\) order certificate, then exited
  0. It does not test D3/pd preservation.
- **Independent L568 identity attack:**
  `harness/l568/verify_l568.py`. Exact full rerun:
  `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l568/verify_l568.py --max-d 255 --full`.
  It printed an exhaustive 13,230-unit-pair small-conductor sweep plus both
  signs at the four selected S-unit conductors, including period 1,001,140
  at \(D=5077565\), and exited 0. It uses Python integers only:
  long division, forward doubling, exact divisor enumeration, and
  shift-based logarithmic floors; no floats or author code.
- **L568 negative control:** rerun the same script with
  `--max-d 255 --negative-control` (omit `--full`). It corrupts one
  long-division digit at \((D,b)=(7,1)\), printed the detected
  long-division/parity disagreement, and exited 0 because detection is the
  expected control result.
- **Frozen L568 author evidence:** set
  `NODE_DIR="$(pwd)/.fractal/main.collatz.g2p.verify_g2p_pool2"` and run
  `(cd "$NODE_DIR/tmp/frozen/math/g2_divergence/L568_coset_minimum_reduction/evidence" && PYTHONPATH="$NODE_DIR/tmp/frozen/tools" "$NODE_DIR/tmp/venv/bin/python" main.py --quick)`,
  then rerun without `--quick`. Both modes printed eight passing checks and
  exited 0. Its advertised exact-integer discipline is contradicted by
  `main.py:137`'s float `math.log2` conjunct; the exact adjacent bracket
  keeps that defect from causing a false positive on the tested identity.
- **Independent L567 factorization/rider attack:**
  `harness/l567/verify_l567.py`. Exact rerun:
  `.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l567/verify_l567.py --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen --max-x 2047 --max-A 400 --max-K 260 --max-k 60 --subgroup-k 5`.
  It printed 523,776 checked odd pairs, 344,405 nonvacuous expulsion
  scales, 104,661 S-unit search cells, five direct subgroup-index rows, and
  a 125-byte L566/L567 rider match; exit 0. It imports no author code and
  uses Python integers only.
- **L567 negative control:** rerun the same command with
  `--negative-control`. It adds one to the predicted valuation at
  \((x,x')=(1,3)\), printed the resulting \(1\ne2\) detection, and exited 0
  because detection is the expected control result.
