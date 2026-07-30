# Pooled fresh-context verification report

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool2`
- **Frozen author branch:** `main.collatz.g2p`
- **Pinned commit:** `dc7eab8c759a9aad567565a1301e03056373abae`
- **Batch order:** L565, L566, L567, L568, L582. Each earlier claim is
  adjudicated before any later claim could consume it. In particular, later
  references to L568 must be classified as target naming or as a substantive
  batch-internal premise when their lots are reached; no such reference is
  silently treated as passing.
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
- **Frozen support tree read by evidence:** `tools/`, archived separately
  from the same pin and injected through `PYTHONPATH`; no editable install
  supplied corpus code to a frozen evidence run.
- **Other frozen lot roots, not yet adjudicated:** the L566, L567, and L568
  roots named in the frozen-artifact block of `NODE.md`.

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

PENDING.

## Lot 3 (L567) — checklist

PENDING.

## Lot 3 (L567) — weakest steps

PENDING.

## Lot 3 (L567) — strongest attack

PENDING.

## Lot 3 (L567) — dependency check

PENDING.

## Lot 3 (L567) — verdict

PENDING.

## Lot 4 (L568) — restatement

PENDING.

## Lot 4 (L568) — checklist

PENDING.

## Lot 4 (L568) — weakest steps

PENDING.

## Lot 4 (L568) — strongest attack

PENDING.

## Lot 4 (L568) — dependency check

PENDING.

## Lot 4 (L568) — verdict

PENDING.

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
