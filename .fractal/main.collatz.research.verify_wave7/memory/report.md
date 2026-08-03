---
name: report
desc: |
  Fresh-context adversarial verification of the frozen WSTAR, KAPPA,
  DICHOTOMY, and BUNDLE packages at commit
  27137c35e2cb7dfd60c4ffee7f9b9add303ec276.
tags: [verification]
sources: []
created: 2026-07-31T23:59:00Z
updated: 2026-08-01T00:16:47Z
---

# report

**Outcome label: Partial result.**  WSTAR survived the required attacks, while
KAPPA, DICHOTOMY, and BUNDLE each fell on an explicit statement surface.  The
four candidate package verdicts are, in docket order: **refutation-failed**,
**refuted-as-stated**, **refuted-as-stated**, **refuted-as-stated**.  These are
verifier findings only; this node asserts no tier move.

## Header block

- **Verify vehicle:** `main.collatz.research.verify_wave7`, a fresh-context
  verify steward with no author role.
- **Frozen branch:** `main.collatz.research`.
- **Frozen commit:**
  `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`.
- **Lot W claim/proof page:**
  `math/spine_potential/L527_g1_tower_kill/leads/rj_affine_rigidity_program/_index.md`.
- **Lot W code tree:**
  `math/spine_potential/L527_g1_tower_kill/leads/rj_affine_rigidity_program/evidence/`.
- **Lot K claim/proof page:**
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/_index.md`.
- **Lot K code tree:**
  `math/spine_potential/L527_g1_tower_kill/leads/tail_fed_floor_instrument/evidence/`.
- **Lot D route page:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/_index.md`.
- **Lot D principal claim/proof page:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/receiver_dichotomy.md`.
- **Lot D code tree:**
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/`.
- **Lot E claim/proof page:**
  `math/spine_potential/L527_g1_tower_kill/routes/event_stream_cap/_index.md`.
- **Lot E code tree:**
  `math/spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/`.
- **Frozen context pages/trees read:**
  `math/spine_potential/L527_g1_tower_kill/_index.md`;
  `math/spine_potential/L528_g2_prime_top_density_kill/_index.md`;
  `math/g1_tower/L577_anchor_clearance_reduction/`;
  `math/wall/wallb/d1/L260_schedule_rigidity/`;
  `math/spine_potential/L683_garcia_tal_floor/`;
  `math/g1_tower/L600_post_tape_universality/`;
  `math/g1_tower/L601_tape_infinitude_form/`; and the frozen
  `math/lemmas.md`.
- **Read method:** one `git archive` extraction, path-bounded to exactly the
  rooted target and context paths listed above, produced 106 files.  Every
  target read and every author-code run used those extracted committed bytes,
  never a mathematical working-tree file.  The excluded BARRIER and STEPCL
  lead trees were neither requested nor read.
- **Verifier code:**
  `.fractal/main.collatz.research.verify_wave7/memory/harness/`.  The four
  drivers import no frozen code, are explicitly bounded by command-line
  parameters, and use only Python integers and, in Lot D, exact
  `fractions.Fraction`.  Python 3.14.6 was used; there are no third-party
  dependencies.
- **Live-ledger capture:** the filing-time read-only command
  `git show main.collatz.research:math/lemmas.md` used parent commit
  `5a027f16d92dd1021b27169d87cd275f3c6c84da`; the captured bytes have SHA-256
  `2bc8c40cd0ffb68a5e6481c45be1951543b79d1b5116f43090ba734dcfc794d0`.

## Independence

The four required isolation facts were read from command output at PREPARE and
again at verdict filing.

1. **Committed-clean/no merge.**  `git status --short --branch` showed no
   tracked edit; its sole entry was this vehicle's pre-existing untracked seed
   directory, `.fractal/main.collatz.research.verify_wave7/`.  `MERGE_HEAD` was
   absent, and `git log --merges main.collatz.research..HEAD` printed no merge
   commit.  This is the node canon's committed-clean condition, not a claim
   that the literal porcelain output was empty.
2. **Merge-base.**  The first recorded merge-base and the verdict-time
   merge-base against `main.collatz.research` are both
   `27137c35e2cb7dfd60c4ffee7f9b9add303ec276`.  The parent ref moved outward
   to `5a027f16d92dd1021b27169d87cd275f3c6c84da`, but no parent commit entered
   this worktree and the baseline did not move.
3. **Pin resolution.**  `git cat-file -t
   27137c35e2cb7dfd60c4ffee7f9b9add303ec276^{commit}` printed `commit`.
4. **Archive isolation.**  All frozen artifacts were extracted by
   `git archive` from that pin into node scratch, with the rooted paths listed
   in the Header block as the complete request surface; no target was read
   from a working tree.

`fractal radio subs` printed only its header at both checks, so the subscription
table was and remains **empty**.  Inbox metadata printed zero unread, zero
total, and `[]` at both checks.  The inbox-arrival UUID list is therefore
**empty**; no body was opened and there was no KILL/STOP directive.

The commissioning chain authored all four packages.  This verifier did not
consult that chain, did not subscribe to any channel, spawned no agent, and
honored the process fence: no host-wide `ps`, `top`, or `pgrep` command was
run.  Prior verification records and `evidence/verify/` trees were read only
far enough to identify forbidden algorithmic routes; they were neither targets
nor evidence.  The verification ordering was W, K, D, E solely because that is
the docket order.  The four claims share no file and consume no other claim in
this batch, so there is no batch dependency or citation cycle.

## Lot W claim WSTAR — (a)–(e)

**(a) Restatement.**  Enumerate finite binary words by repeated finite
shortlex passes, so each word is listed infinitely often.  Before the \(j\)-th
gadget \(0u_j0\), insert a guard \(1^{D_j}\), where
\(D_1=1\) and \(D_{j+1}=2|u_j|+2j+2\).  The package claims that every gadget
time is killed as a possible pd time by the next guard, every pd time remaining
in a guard has depth tending to infinity, and these two facts assemble into
L577(E)'s positional H1 condition.  Since every finite word occurs infinitely
often, the inverse parity vector \(\xi^*=Q^{-1}(w^*)\) visits every nonempty
finite-level 2-adic cylinder infinitely often.  Consequently no such cylinder
event can satisfy “infinitely many hits imply not-H1” over the positional
\(\mathbb Z_2\) universe.

**Per-part findings.**

- **Guard-drop display:** survived.  For a gadget position \(k\), the next
  guard has score margin at least
  \(3D_{j+1}-5q_j-4=q_j+6j+2>0\).
- **pd-depth pinch in guards:** survived.  If a guard position of remaining
  depth \(a\) is pd, comparison with the next guard gives
  \(5a\ge4q_j+6j+2\ge6j+2\).
- **Assembly/horizon:** survived.  Given \(V\), a single block threshold \(J\)
  makes every later gadget time non-pd and every later guard pd time deeper
  than \(V\); no uniform-in-\(k\) quantifier is missing.
- **Every-word-infinitely-often count:** survived.  A word of length \(\ell\)
  appears once in every pass with ceiling at least \(\ell\), hence literally as
  infinitely many gadgets.
- **Finite-cylinder corollary:** survived.  L260(T1)'s finite parity-vector
  bijection turns an accepted residue class modulo \(2^N\) into one accepted
  length-\(N\) prefix, which occurs at infinitely many shifts.
- **Scope fences:** survived.  The page does not assert that \(\xi^*\) is a
  positive integer; the integer-restricted variant remains open, and the DIV*
  sketch/evidence is outside WSTAR.
- **Evidence leg:** reproduced from archived bytes.  It built 240 blocks and
  61,439 bits, reported zero Claim-1/Claim-2 violations, certified the
  Claim-3 floor and every factor through length six, fired its short-guard
  mutation in 235/238 blocks, and printed
  `RJ_AFFINE_ALL_EVIDENCE_LEGS_PASSED`.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not present.  The construction and the cylinder conclusion are universal at their explicitly positional scopes. |
| induction that presupposes termination | Not applicable; the proof is a direct block comparison. |
| probabilistic or averaging heuristics presented as proofs | Not present.  The measured one-density belongs only to the excluded DIV* bonus. |
| circular use of a statement equivalent to Collatz | Not present. |
| exceptional sets dropped from density arguments | Not applicable; no density argument proves WSTAR. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | Passed.  The corollary stays on the positional/\(\mathbb Z_2\) universe and explicitly refuses the positive-integer upgrade. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | Passed.  The infinite claims follow from displayed inequalities and the enumeration formula, not the finite probe. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not applicable. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Passed.  The uniform tail bound is proved symbolically from \(j\ge J\). |
| **Consequence sentences are claim surfaces** | Passed.  The finite-cylinder consequence was attacked separately and follows from the accepted prefix plus L260(T1). |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed.  The block inventory is the repeated-pass enumeration and the H1 tail inventory is all times in blocks \(j\ge J\). |
| **Reproducibility notes are claims** | Passed.  The archived evidence command printed every advertised sentinel and count range. |
| **Verdict words spelled in full** | Satisfied throughout this report. |
| **Certified-bracket functions fail loudly** | Not applicable; no numerical enclosure routine is used. |
| **A harness leg with no failing input is decoration** | Passed.  The short-guard mutation produces hundreds of nonpositive local certificates and exits nonzero. |

The dedupe-before-testing discipline is not applicable: no orbit-ensemble
significance claim supports WSTAR.  The evidence-tests-its-own-clauses
discipline passes at the finite-shadow level, while the proof rather than the
probe carries the infinite quantifiers.

**(c) Weakest steps re-derived.**

1. If \(e_j\le k<r_{j+1}\), the run at \(k\) has \(a_k\le q_j\) and
   \(r_{j+1}-k\le q_j+2\).  Thus the next guard beats it by at least
   \(q_j+6j+2\); this is an explicit later score witness, not a suffix-max
   heuristic.
2. For \(k=r_j+D_j-a\) inside a guard, pd implies
   \(3a\ge3D_{j+1}-2(a+q_j+2)\), hence
   \(5a\ge4q_j+6j+2\).  This implication remains valid if still later guards
   kill more positions.
3. A nonempty event decided modulo \(2^N\) contains an accepted residue and
   hence, by L260(T1), an accepted length-\(N\) parity prefix.  Literal gadget
   occurrences of that prefix yield infinitely many event hits.  This uses no
   assertion that the 2-adic realizer is an ordinary integer.

**(d) Strongest attack.**  I attacked the two boundary locations at which the
proof could lose a quantifier: the last position of a gadget before its next
guard and the shallowest potentially-pd position inside a guard.  The exact
margins above are positive, and exhaustive local certificates over 240
generated blocks (239 transitions) found minimum margins 12 and 1.  I
separately tried to break the
cylinder consequence by distinguishing word occurrence from an orbit hit;
finite parity-vector inversion is a bijection, so that attack also failed.
Shortening the guards does break the certificate (minimum margin \(-12\), 327
failures), showing that the successful proof is using its stated guard law.

**(e) Dependency check.**  The filing-time ledger records L577 proved/tier 1
and L260 proved/tier 2, with no stale-standing marker.  Those are exactly the
two consumed premises: L577 supplies the pd score characterization/tending H1
form and L260(T1) supplies parity-vector transport.  L527 is an open shell and
is context only, never a premise.  No tier-0 row is load-bearing, and WSTAR has
no batch-internal dependency.  Thus part (e) passes on the live rows.

## Lot W — disjoint reproduction leg

The frozen author route builds a long prefix and classifies global pd times by
a right-to-left suffix maximum.  The verifier route never classifies a global
pd set: it scans each gadget forward, checks only the local next-guard score
certificate, proves Claim 2 by its local contrapositive, and independently
inverts the parity-vector map by enumerating input residues rather than words.
These routes cannot share a prefix-boundary/suffix-maximum bug or a
word-to-residue generation bug.

Exact standard-library rerun from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.research.verify_wave7/memory/harness/lot_w/verify_wstar.py \
  --passes 6 --cylinder-depth 9
```

It prints 240 generated blocks / 239 checked transitions with minimum margins
12 and 1, the
finite inventory formula with zero failures, a 512/512 parity-cylinder image,
`short_guard_failures=327`, and `WSTAR_DISJOINT failures=0`.

Named failing input: append `--mutate-short-guard`.  It prints minimum gadget
margin \(-12\), `failures=327`, and exits 1.

## Lot W — verdicts

- Guard-drop, pd-depth pinch, horizon assembly, and infinite-language count:
  survived attack.
- Finite-cylinder corollary and its positive-Haar wording: survived attack at
  the stated positional/\(\mathbb Z_2\) scope.
- Positive-integer nonclaim and DIV* bonus fence: scope-honest.
- Archived evidence leg: reproduced; the disjoint verifier and its mutation
  also reproduced.
- **WSTAR package verdict: refutation-failed.**

## Lot K claim KAPPA — (a)–(e)

**(a) Restatement.**  For a parity word with infinitely many ones, write the
Bernstein/FLOOR series

\[
B_R(w)=\sum_{p\ge0}\frac{2^{e_p}}{3^{p+1}}
      =\frac13\sum_{p\ge0}2^{-\delta_p}.
\]

The package identifies this as the real-place reading of the same series that
defines the inverse parity map 2-adically (I); proves that real convergence is
equivalent to bounded multiplicative distortion of a realized orbit and gives
an L683-based effective bound (II)--(III); constructs the critical pair
\(w_1,w_2\), complete-prefix washout, and a conditional reformulation price
(IV)--(VI); then records natural-partial-sum, cylinder-count, cross-place carry,
periodization, band, and compression obstructions (VII)--(IX).  Clauses
(IX)(a), (c), (e), and the exact estimates explicitly labeled proved are
mathematical claims; (IX)(d) remains conditional on its unsupplied tail bound.

**Per-part findings.**

- **(I), interface:** survived.  Regrouping at one-positions gives
  ν(w) as the negative Bernstein series in \(\mathbb Z_2\), while real convergence
  forces the individual terms to zero and hence \(P_N\to\infty\).
- **(II)--(III), bounded distortion/effective form:** survived.  The cylinder
  identity gives \(x_N/P_N=n+S_N\), so the supremum is \(n+B_R\).  The
  left-endpoint Riemann sum gives
  \(F\ge3\log(1+B_R/n)\), with L683 supplying \(F<\infty\) on a hypothetical
  divergent positive orbit.
- **(IV), critical pair:** survived the defining-floor, run, H1, DIV*, and
  convergence-threshold checks.  The \(c=1\) series diverges and the \(c=2\)
  series converges.
- **(V), complete-prefix washout:** survived.  A finite prefix changes every
  sufficiently late summand by one fixed power of 3 and preserves the H1/DIV*
  tail conditions, so grafting the \(w_2\) tail realizes every prefix.
- **(VI), conditional price:** survived only as filed: conditional on L601's
  positionality inventory and its tier-0 corollary, not as an unconditional
  theorem or a consumed tier-0 premise.
- **(VII), natural partial sums:** survived.  The reduced denominator is
  exactly \(3^{p+1}\), and \(T_pq_p\ge2^{p+1}/3\to\infty\).  The page correctly
  limits this to the natural approximants.
- **Sparse Liouville control and (VII‴) periodization control:** survived their
  exact rational bounds and stated non-integrality/nonrealizability fences.
- **(VII′), levelwise cylinder count:** **false as stated at its target-sign
  sentence.**  The count “one prefix per integer target per depth” is true,
  but the target is misidentified.
- **(VII″), carry identity:** the displayed conditional algebra survives,
  but it concerns a nonnegative 2-adic limit of the *positive* partial sums,
  i.e. \(-\nu\), not the positive Collatz seed ν.  Its \(B=n=5\), period `110`
  control has plus-lane seed \(-5\), not \(+5\).
- **(VIII), band separation:** survived at its stated word-coordinate scope.
- **(IX), compression law:** (a), (c), and the exact triangle/carry estimates
  survived.  Clause (d) stays explicitly conditional.  Clause (e)'s algebra
  survives given \(B=n\ge0\), but that hypothesis is not the positive-enemy
  condition under the page's own ν convention.
- **Evidence battery:** all nine archived drivers ran and printed their stated
  PASS-row counts (218/285/38/11/12/6/1/1/18), zero FAIL lines, every named
  sentinel, and final `RESULT PASS`.  Its purported coverage of (VII′) does
  not test the sign sentence and therefore does not protect the package from
  this counterexample.

The decisive calculation is elementary.  The Setting defines

\[
\nu(w)=\lim_N\bigl(-C_N3^{-O_N}\bigr)=\lim_N(-S_N).
\]

For a positive realizing seed \(n\), the cylinder identity implies
\(S_N\equiv-n\pmod {2^N}\), hence \(\nu(w)=n\ge0\), while
\(-\nu(w)=-n\le0\).  Clause (VII′) instead says “the target is \(-\nu(w)\), and
the enemy demands it be a non-negative integer.”  Seed \(n=1\) is an explicit
counterexample: ν=1, whereas the compatible residues of \(-\nu\) are
\(2^A-1\), the 2-adic integer \(-1\), not \(+1\).  The evidence's correct
condition \(|S_A+n|_2\le2^{-A}\) confirms the opposite sign.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not present in the surviving algebra; all quantified word classes are explicit. |
| induction that presupposes termination | Not applicable. |
| probabilistic or averaging heuristics presented as proofs | Not present.  The finite censuses are not used to prove the analytic statements. |
| circular use of a statement equivalent to Collatz | The page calls (VI) an equivalent-in-truth-value conditional price, not a proof of L527.  It passes only under that explicit conditional reading. |
| exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Failure.**  (VII′) flips ν to \(-\nu\) and then calls the latter the nonnegative integer enemy.  Seed 1 refutes that identification. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | The proved analytic clauses have proofs.  The battery nevertheless misses the false target-sign sentence it says is covered. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not present; FLOOR is stated as a word condition and only supplied to actual divergent orbits through L683 in (III)/(VI). |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Passed for the symbolic bounds; constants and word-class hypotheses are stated. |
| **Consequence sentences are claim surfaces** | **Failure.**  The “enemy's demand” and downstream target-class readings do not follow from the true levelwise bijection. |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed for natural partial sums, critical blocks, and truncate-periodize approximants.  The sign failure is not an inventory omission. |
| **Reproducibility notes are claims** | The advertised commands/counts reproduced, but the statement that `new_work.py` covers all of (VII′) is false: it checks multiplicity, not target sign. |
| **Verdict words spelled in full** | Satisfied throughout this report. |
| **Certified-bracket functions fail loudly** | The exact critical brackets use integer comparisons; no capped enclosure is silently certified. |
| **A harness leg with no failing input is decoration** | Passed.  `--expect-page-sign` demands the filed sign and exits 1 on seed 1. |

The dedupe-before-testing discipline is not applicable to any proof here.  The
evidence-tests-its-own-clauses discipline **fails** at (VII′)'s sign/target
sentence: the author checker exercises only the true target-blind multiplicity
statement.

**(c) Weakest steps re-derived.**

1. Writing \(b_p=2^{e_p}/3^{p+1}\), the exact odd-point relation is
   \(1/x_{e_p}=3b_p/(n+B_{p-1})\).  Since the left-endpoint rectangle exceeds
   the integral of \(dB/(n+B)\),
   \(F\ge3\log(1+B_R/n)\).  This validates (III) without any sign inference.
2. Under a finite prefix replacement, the number of early ones changes by a
   constant; every sufficiently late \(b_p\) is therefore multiplied by one
   fixed power of 3.  Real convergence and the tail H1/DIV* conditions are
   preserved, which is the whole washout mechanism.
3. If \(S^{(p)}=N_p/3^{p+1}\) converges 2-adically to an integer \(n\), then
   \(2^{e_{p+1}}\mid N_p-n3^{p+1}\).  Dividing gives
   \(B-n-T_p=k_p/R_{p+1}\).  This proves (VII″) under its written hypothesis,
   but the positive Collatz seed is \(\nu=-\lim S^{(p)}\), so the hypothesis is
   on the opposite sign.

**(d) Strongest attack.**  I traced the sign through all three interfaces
instead of recomputing the author's series: affine-cylinder identity,
finite-level inverse parity map, and periodic control.  The attack did not
fail.  For every positive input residue \(n\), direct integer recurrence gives
\(\nu\equiv n\pmod{2^A}\), and seed 1 gives \(-\nu\equiv2^A-1\).  Independently,
the `110` block has affine composite \((9x+5)/8\), fixed seed \(-5\), and real
sum \(B=5\).  Both witnesses contradict the package's target identification
while leaving its conditional algebra intact.

**(e) Dependency check.**  Live rows: L683 is proved/tier 2 (the live row
supersedes the frozen page's tier-1 wording), and L577 is proved/tier 1; neither
has a stale marker.  They support (III), (IV), and the tail-H1 statements.
L600 and L601 are proved/tier 0.  L600's finite prefix-residue formula was
re-derived directly here and is definitional setting, not a load-bearing
tier-0 citation.  L601 in (VI) is explicitly a **condition**.  On the filed
conditional reading, no tier-0 claim is consumed and part (e) passes.  On an
unconditional reading that treats L601's positionality/corollary as an
established premise, part (e) fails outright; this is the required dual
reading, and L601's upstream fidelity-DEFECT record forbids collapsing the two.
L527 is the open shell, L568 is a tier-0 coordinate/census row, and both are
context only.  There is no batch dependency.

## Lot K — disjoint reproduction leg

The frozen author battery uses Bernstein sums, closed forms, and
periodization.  The preserved
`evidence/verify/wave5_lot_a_disjoint.py` uses direct exponent enumeration
with common denominators and literal periodization;
`evidence/verify/lot_c_disjoint.py` uses closed residue multiplicities and
direct sparse summation.  The verifier does none of those things: it enumerates
**input residues** and propagates the integer
affine cylinder numerator

\[
2^Nx_N=3^{O_N}n+C_N
\]

forward, then recovers the two residues ±ν without forming a Bernstein sum.
Thus it cannot share a summation, common-denominator, closed-multiplicity, or
periodic-tail bug with any forbidden route.

Exact standard-library rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.research.verify_wave7/memory/harness/lot_k/verify_kappa.py \
  --depth 12
```

It prints 4096 distinct parity words from 4096 residues, zero
affine/residue failures, the tail residues
`[255, 511, 1023, 2047, 4095]` for \(-\nu(1)=-1\), the `110` fixed seed
\(-5\), and `KAPPA_SIGN_REFUTATION_PASS`.

Named failing input: append `--expect-page-sign`.  It prints
`EXPECTED_PAGE_SIGN_FAIL seed=1 gives -nu=-1, not +1` and exits 1.

## Lot K — verdicts

- (I)--(V), (VII), the sparse/periodization controls, (VIII), and the scoped
  compression estimates: survived attack.
- (VI): survived only as its stated L601-conditional assertion; it is not an
  unconditional theorem.
- (VII′) target identification: fell to positive seed 1.
- (VII″)/(IX)(e): conditional algebra survived, but their \(B=n\ge0\) class
  is the negative-plus-seed class, not the positive Collatz enemy.
- Evidence commands/counts: reproduced; advertised sign coverage did not.
- **KAPPA package verdict: refuted-as-stated.**

## Lot D claim DICHOTOMY — (a)–(e)

**(a) Restatement.**  For shortcut-prefix matrices

\[
g_k=\begin{pmatrix}3^{a_k}/2^k&\rho_k/2^k\\0&1\end{pmatrix},
\]

the package claims: (A) every left \(S\)-arithmetic quotient with \(2\in S\)
erases the unipotent/additive coordinate; (B) the two place sets
\(S_3=\{\infty,2,3\}\), \(S_2=\{\infty,2\}\), crossed with left/right
conventions, yield two constant \(S_3\) readings, an exact
\(3^{-a_k/2}\) left-\(S_2\) reading, and a contentful right-\(S_2\) lattice;
(C) the orbit's own integral vector \((x_k,1)\) makes that last lattice cusp;
and (D), using L683, every divergent positive orbit has total escape of mass.
The thick phase is only pointwise finite, with explicit dependence on
\(A(n)\), and the six reopening requirements are consequences of those facts.

**Per-part findings.**

- **Theorem A, unipotent erasure:** survived.  The factor
  \(u_k=\left(\begin{smallmatrix}1&\rho_k/2^k\\0&1\end{smallmatrix}\right)\)
  belongs to \(GL_2(R_S)\) whenever \(2\in S\), and the remaining \(2^{-k}\)
  diagonal factor is also an \(S\)-unit.
- **Theorem B on the principal page:** survived.  Over
  \(R_6=\mathbb Z[1/6]\), \(g_k\in GL_2(R_6)\), so both sides are constant.
  Over \(R_2=\mathbb Z[1/2]\), the left height is exactly
  \(3^{-a_k/2}\), while the right lattice is the displayed congruence lattice
  modulo \(3^{a_k}\).
- **Theorem C:** survived.  The affine identity gives
  \(g_k(n,1)^T=(x_k,1)^T\); its \(S_2\)-height is \(x_k\), yielding the exact
  upper bound \(m^R_{S_2}(g_k)\le x_k3^{-a_k/2}\).
- **Corollary D:** survived under the live L683 input.  Discrete Gronwall
  bounds the divergence shadow \(s_k\); since \(a_k\le k\), the height then
  decays at least as \(2^{-(1-\log_2(3)/2)k}\).
- **Pointwise thick phase:** survived.  The bound retains its explicit
  \(A(n)\) term and makes no uniform \(O(\log n)\) assertion.
- **Reopening consequences:** survived once the convention is repaired to the
  principal page's \(R_2\) module.
- **Whole-package convention inventory:** **false as filed.**  The route
  `_index.md` says that the right object in both place-set crossings is
  \(g_k\mathbb Z[1/6]^2\).  The principal theorem necessarily and correctly
  replaces this by \(g_k\mathbb Z[1/2]^2\) for \(S_2\).  These are different
  objects.
- **Evidence probes:** all four archived commands reproduced: 7,222 checks / 0
  failures with the diagonal-collapse sentinel; 21,260 / 0 with
  `KILL_RECORDED_RECEIVER_ALL_FOUR_CONVENTIONS`; 6,881 / 0 with
  `LEFT_RIGHT_SEPARATION_PASS`; and 7 / 0 with
  `THICK_PHASE_DEMONSTRATION_ONLY`.  The “four conventions” probe tests the
  corrected principal \(R_2\) object, not the literal route-face \(R_6\)
  sentence.

The mismatch has a one-step witness.  For seed \(3\) at \(k=1\),

\[
g_1=\begin{pmatrix}3/2&1/2\\0&1\end{pmatrix},\qquad
g_1^{-1}=\begin{pmatrix}2/3&-1/3\\0&1\end{pmatrix}.
\]

Thus \(g_1\in GL_2(\mathbb Z[1/6])\), so
\(g_1\mathbb Z[1/6]^2=\mathbb Z[1/6]^2\); but
\(g_1\notin GL_2(\mathbb Z[1/2])\), and the \(R_2\) lattice can carry the
3-adic residue.  In fact every \(g_k\) is an \(R_6\)-automorphism.  The
literal route-face object is constant and cannot simultaneously be the unique
contentful/escaping \(S_2\) reading.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not present in Theorems A--C or the pointwise Corollary D. |
| induction that presupposes termination | Not applicable.  Prefix identities and escape bounds are direct. |
| probabilistic or averaging heuristics presented as proofs | Not present.  Cesàro escape follows from pointwise eventual exclusion of every thick part. |
| circular use of a statement equivalent to Collatz | Not present.  The theorem is conditional on a divergent orbit and kills a receiver; it does not prove orbit divergence. |
| exceptional sets dropped from density arguments | Not applicable; every fixed divergent orbit is treated pointwise. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | Not applicable. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | The elementary proofs carry the universal statements.  The route-face convention mismatch is hidden rather than repaired by the finite probe. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not present; L683 is applied to the actual positive orbit's odd reciprocal sum. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Passed.  The page explicitly rejects a uniform \(O(\log n)\) conclusion and retains \(A(n)\). |
| **Consequence sentences are claim surfaces** | **Failure.**  The route's “two place sets crossed with the moving lattice \(g_k\mathbb Z[1/6]^2\)” sentence is incompatible with its later claim that the \(S_2\)-right convention is contentful. |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed for the pointwise thick phase and all \(k\); no finite-orbit demonstration is promoted to a divergent-orbit inventory. |
| **Reproducibility notes are claims** | The advertised commands/counts reproduced.  The claimed four-convention coverage fails literally because the probe silently uses \(R_2\) where the route sentence writes \(R_6\). |
| **Verdict words spelled in full** | Satisfied throughout this report. |
| **Certified-bracket functions fail loudly** | Not applicable; no capped bracket routine is load-bearing. |
| **A harness leg with no failing input is decoration** | Passed.  `--pretend-r6-is-contentful` exits 1 on the literal route convention. |

The dedupe-before-testing discipline is not applicable: no ensemble
significance statement is used.  The evidence-tests-its-own-clauses discipline
**fails** specifically at the route face's \(R_6\)-for-\(S_2\) convention; the
author evidence tests the corrected \(R_2\) theorem instead.

**(c) Weakest steps re-derived.**

1. Left erasure is ring-sensitive but exact: \(\rho_k/2^k\in R_S\) whenever
   \(2\in S\), so left multiplication removes the unipotent.  It removes no
   \(3^{a_k}\) diagonal factor when \(3\notin S\), which is why \(R_2\) and
   \(R_6\) must not be conflated.
2. For the right \(R_2\) lattice, the explicit vector \((n,1)\) maps to
   \((x_k,1)\).  Dividing its exact height \(x_k\) by determinant height
   \(3^{a_k/2}\) proves Theorem C without assuming it is the shortest vector.
3. At an odd step,
   \(s_{k+1}-s_k=2^k/3^{a_k+1}=(n+s_k)/(3x_k)\).  Summation plus discrete
   Gronwall gives \(s_k\le(n/3)A(n)e^{A(n)/3}\).  L683 supplies only
   \(A(n)<\infty\), so the resulting thick-phase bound is pointwise, exactly as
   the repaired principal page says.

**(d) Strongest attack.**  I varied the coefficient ring while holding the
rational prefix matrix fixed.  This attack did not fail: localization-unit
arithmetic shows \(g_kR_6^2=R_6^2\) for every \(k\), whereas \(3^{a_k}\) is a
nonunit over \(R_2\) once \(a_k>0\).  The seed-3 one-step matrix is a complete
counterexample to the route page's literal fourth convention.  The attack does
not refute the principal Theorems A--D; it proves that the whole filed lead tree
contains two incompatible statements of the object those theorems analyze.

**(e) Dependency check.**  The live ledger records L31 and L146 proved/tier 1
and L683 proved/tier 2, all without a stale marker.  L31/L146 supply the
shortcut affine identity (also independently checked in the harness), and
L683 supplies the sole non-elementary orbit input \(A(n)<\infty\) in Corollary
D.  The live L683 row, not the frozen page's “tier 1” parenthetical, controls
this filing.  The cited \(S\)-arithmetic Mahler compactness criterion is an
external standard interface used only to translate \(m_S\to0\) into the words
“escapes every compact”; all quantitative height and zero-thick-mass
statements are proved directly.  L528 is an open shell and context only.
There is no tier-0 consumed premise and no batch dependency, so part (e)
passes for the principal theorem.  It cannot repair the independent
whole-package convention contradiction.

## Lot D — disjoint reproduction leg

The frozen author route computes exact shortest vectors by Lagrange--Gauss
reduction.  The preserved `evidence/verify/wave5_lot_d_disjoint.py` scans a
Minkowski-bounded residue box using `Fraction` matrices.  The present verifier
performs **no minimization or
box enumeration**.  It checks localization units/ideals and the explicit
Theorem-C vector, which alone decide whether the module is constant and provide
the height upper bound.  Hence it cannot share a shortest-vector reduction,
search-bound, or residue-box bug with either forbidden route.

Exact standard-library rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.research.verify_wave7/memory/harness/lot_d/verify_dichotomy.py \
  --steps 24
```

It prints 75 prefix certificates,
`r6_lattice_constant=True`, `r2_nonunit_seen=True`, zero failures, the explicit
seed-3 witness, and `DICHOTOMY_CONVENTION_REFUTATION_PASS`.

Named failing input: append `--pretend-r6-is-contentful`.  It prints
`EXPECTED_LITERAL_R6_FAIL the written Z[1/6] lattice is constant` and exits 1.

## Lot D — verdicts

- Principal Theorems A, B, C: survived attack with \(R_2\) in the fourth
  convention.
- Corollary D and pointwise/nonuniform thick-phase statement: survived attack
  under live tier-2 L683.
- Reopening-condition consequences: survived under the principal convention.
- Route-face four-convention inventory: fell; its literal \(R_6\) right lattice
  is constant even when the place-set label says \(S_2\).
- Evidence commands/counts: reproduced, but they test the corrected \(R_2\)
  object rather than the filed route sentence.
- **DICHOTOMY package verdict: refuted-as-stated.**

## Lot E claim BUNDLE — (a)–(e)

**(a) Restatement.**  Decompose

\[
A_N=C_N+2^N=M_Nh_N+2^Nq_N,
\qquad n+h_N=2^Nk_N,
\]

with \(M_N=3^{O_N}\) and canonical \(0\le q_N<M_N\).  The bundle gives the
five-row odd/even, pin-parity transition table; proves that on every positive
seed \(k_N\) becomes zero and \(h_N=-n\) by an explicit clock independent of
convergence; identifies \(-h_N\) with the least nonnegative ν-cylinder
representative exactly when \(h_N\le0\), with local and final-tail jump
criteria; and proves that an archimedean size count cannot obstruct the
gap-one H1 corridor at any admissible asymptotic ratio ρ≤5/3.

**Per-part findings.**

- **Five-row supply table:** survived.  Substituting the odd/even recurrences
  for \(A,M,q\) gives the four ordinary halving rows and the unique
  maximal-pin even wrap \(k'=(k+1)/2,\ h'-h=+2^N\).
- **SUPPLY-ZERO theorem:** survived, but its displayed two-line proof contains
  a false strict inequality.  The correct estimate is
  \(k_N\le n/2^N+1<2\) once \(2^N>n\).  The one-step argument excluding
  persistent \(k=1\) and the stated bit-length clock then go through.
- **IDENT:** survived.  Reduction of
  \(C_N+2^N=M_Nh_N+2^Nq_N\) modulo \(2^N\) gives
  \(-h_N\equiv\nu(w)\pmod {2^N}\), and the strict upper bound
  \(-h_N<2^N\) makes it the least nonnegative representative exactly when
  \(h_N\le0\).
- **IDENT-local/IDENT-tail:** survived.  The endpoint sign hypothesis is
  necessary locally; on a positive orbit the final nonpositive stretch has
  \(h=-n\), so its jumps equal the finite seed support.
- **Positive-realization consequence:** **false as stated.**  Eventual
  pin-parity lock is equivalent to eventual constancy of \(h_N\), not to that
  constant being negative.  The claimed “equivalently iff” drops the sign
  condition present in the preceding clause.
- **Gap-one archimedean-corridor impossibility:** survived.  The necessary size
  condition limits only ρ to
  \(\rho<1+\log_2 3\approx2.585\), while every admissible H1 ratio satisfies
  \(\rho\le5/3\).  The seven corner signs and the \(8/3\) control are exact integer
  power comparisons.
- **Evidence pack:** both archived commands reproduced.  They printed
  `DEAD-READING` and `RESIDUE-INCREMENT-OK`, all five absorption clocks,
  zero IDENT/local/tail violations, all 56 gap schedules, all exact corner
  comparisons, and both firing mutations.  They do not test the false strict
  inequality or the missing sign in the later equivalence.

There are two literal counterexamples.  First, for positive seed \(n=2\) at
\(N=1\), \(x_1=1\), \(M_1=1\), \(q_1=0\), \(h_1=2=2^1\), and \(k_1=2\).
Thus

\[
k_1=n/2^1+1,
\]

not the strict inequality printed in the SUPPLY-ZERO proof.  This damages the
proof display but not the theorem after replacing “<” by “≤”.

Second, take the 2-adic parity word \(w=1^\infty\).  Closed form gives

\[
C_N=3^N-2^N,\qquad A_N=3^N=M_N,
\qquad q_N=0,\quad h_N=+1
\]

for every \(N\).  Therefore the required pin-parity lock holds at every odd
letter, yet
\(\nu(w)=-(3^N-2^N)3^{-N}\to-1\) in \(\mathbb Z_2\).  The unique realizing seed is
\(-1\), not a positive integer.  This refutes the claimed equivalence while
leaving IDENT and its sign-aware first formulation intact.

**(b) Audit checklist, item by item.**

| Checklist item | Verdict |
| --- | --- |
| “almost all” quietly upgraded to “all” | Not present.  SUPPLY-ZERO genuinely quantifies over every positive seed after its one-character repair. |
| induction that presupposes termination | Not present.  Absorption follows from an explicit bounded state and two deterministic steps. |
| probabilistic or averaging heuristics presented as proofs | Not present.  The measured pin distribution is explicitly corroboration only. |
| circular use of a statement equivalent to Collatz | Not present. |
| exceptional sets dropped from density arguments | Not applicable. |
| 2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers | **Failure.**  Eventual parity lock admits the 2-adic fixed word \(1^\infty\) with seed \(-1\); it does not imply positive-integer origin without the omitted sign condition. |
| finite verification (~\(2^{71}\)) cited as more than base-case coverage | The main table, corrected absorption, IDENT, and corridor comparison have symbolic proofs.  The evidence pack does not justify the false equivalence. |
| convergence of a relaxed or averaged system standing in for the actual orbit | Not applicable; SUPPLY-ZERO expressly needs no convergence hypothesis. |
| **Model-class transport instead of entailment** | Not applicable. |
| **Uniformity over an infinite family asserted from finitely many instances** | Passed for the gap-one theorem: its ρ-inventory and \(O_{r_i}/d_i\) hypothesis are explicit.  The 56 schedules remain evidence only. |
| **Consequence sentences are claim surfaces** | **Failure.**  The “equivalently iff eventual pin-parity lock” consequence drops eventual negativity and is refuted by \(1^\infty\). |
| **Sequence quantifiers carry inventory bounds in the claim text** | Passed for SUPPLY-ZERO and the gap-one ratio theorem; multi-gap schedules are explicitly excluded. |
| **Reproducibility notes are claims** | The advertised commands/counts reproduced, but their coverage omits both the strict-boundary case and the later lock/sign consequence. |
| **Verdict words spelled in full** | Satisfied throughout this report. |
| **Certified-bracket functions fail loudly** | Not applicable; every threshold sign is an exact power comparison. |
| **A harness leg with no failing input is decoration** | Passed.  `--accept-lock-as-positive` exits 1 on the all-ones counterexample. |

The dedupe-before-testing discipline is not used to support any claim; the
finite schedule sweep is correctly fenced as corroboration.  The
evidence-tests-its-own-clauses discipline **fails** at the strict inequality
and the positive-realization equivalence, neither of which has a red-capable
author leg.

**(c) Weakest steps re-derived.**

1. In each of the five cases, write the updated canonical division before
   dividing \(n+h_{N+1}\) by \(2^{N+1}\).  Only the even maximal pin wraps
   \(q=M-1\) to \(q'=0\), adding \(2^N\) to \(h\); this independently recovers
   the complete table.
2. Because each increment of \(h_N\) is 0 or \(\pm2^j\) at clock \(j\),
   \(|h_N|\le2^N\), hence
   \(0\le k_N\le n/2^N+1\).  Once \(2^N>n\), \(k_N\in\{0,1\}\).  A maximal-pin
   wrap can retain 1 for one step only; it resets the pin to zero, and the next
   ordinary even row sends 1 to 0.  Thus the theorem survives without the
   false strict inequality.
3. At gap-one run start \(r_i\), the demand \(2^{d_i}\mid q_{r_i}\) and
   \(0<q_{r_i}<3^{O_{r_i}}\) imply \(2^{d_i}<3^{O_{r_i}}\).  If
   \(O_{r_i}/d_i\to1/(\rho-1)\), this requires
   \(\rho-1<\log_2 3\), much weaker than \(\rho\le5/3\).  The size count
   therefore cannot close the admissible corridor.

**(d) Strongest attack.**  I solved the boundary words in closed form rather
than iterating the supply automaton.  The seed-2 state achieves equality in
the proof's supposedly strict estimate.  More decisively, \(1^\infty\) has
\(q_N=0\) and \(h_N=+1\) forever, so it obeys every local parity-lock condition
but realizes \(-1\).  This attack did not fail: it is an exact counterexample
to the package's “equivalently iff” consequence.  Adding “and the eventual
constant \(h\) is negative” repairs it.

**(e) Dependency check.**  The five-row table, SUPPLY-ZERO, IDENT, and the
gap-one power comparison are derived entirely from displayed definitions and
integer algebra.  L527 is the open route shell and not a premise.  L600/L601
and the tracking/pin-deficit pages are used only to name coordinates or prior
restatements; no tier-0 theorem is required for the claims checked here.  The
false all-ones consequence is already decidable from its own definitions.
There is no external or batch-internal consumed claim, so part (e) passes; it
does not rescue the false statement surface.

## Lot E — disjoint reproduction leg

The frozen author routes iterate positive seeds through the five-row automaton
or recompute each pin by Euclidean division.  The verifier performs neither:
it uses the closed polynomial identities
\(C_N(1^N)=3^N-2^N\), \(A_N(1^N)=3^N\), plus the single algebraic seed-2
boundary.  It shares no transition-state, schedule enumeration, or division
primitive with the author evidence.

Exact standard-library rerun:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 \
  .fractal/main.collatz.research.verify_wave7/memory/harness/lot_e/verify_bundle.py \
  --depth 24
```

It prints the seed-2 equality, \(q=0,h=+1\) for all-ones depths 1 through 24,
the last five \(-1\) residues, the missing-sign diagnosis, and
`BUNDLE_REFUTATION_PASS`.

Named failing input: append `--accept-lock-as-positive`.  It prints
`EXPECTED_LOCK_SIGN_FAIL lock admits the negative seed -1` and exits 1.

## Lot E — verdicts

- Five-row table: survived attack.
- SUPPLY-ZERO theorem and explicit clock: survived after replacing one false
  strict inequality by the proved weak inequality; its filed proof display
  nevertheless fell at seed 2.
- IDENT, IDENT-local, and IDENT-tail: survived attack.
- Positive-realization/eventual-lock equivalence: fell to \(1^\infty\).
- Gap-one archimedean-corridor impossibility: survived at its explicit scope.
- Evidence commands/counts: reproduced; clause coverage was incomplete.
- **BUNDLE package verdict: refuted-as-stated.**

## Attacks that failed

- **WSTAR:** every attempted attack failed.  The worst gadget position and
  shallowest guard candidate retain positive exact margins; the horizon
  quantifiers commute correctly; repeated passes genuinely give infinitely
  many literal occurrences; and L260(T1) transports exactly the finite
  cylinders claimed.  The short-guard mutation identifies why the real guards
  are load-bearing.
- **KAPPA:** attempts to break the real-series interface, Riemann-sum bound,
  critical-pair floor brackets, finite-prefix washout, natural-denominator
  lower bound, sparse and growing-run Liouville controls, band separation, and
  compression inequalities failed.  The successful sign refutation should
  not be overread as a refutation of those word-algebra clauses.
- **DICHOTOMY:** direct attacks on unipotent erasure, the principal four
  conventions with \(R_2\) in the fourth, the explicit integrality vector,
  discrete Gronwall, total escape, and the nonuniform thick-phase fence failed.
  Only the route/principal module mismatch fell.
- **BUNDLE:** direct attacks on the five transitions, the repaired absorption
  theorem, IDENT/local/tail, and every exact gap-one corner comparison failed.
  The finite distributional evidence was not treated as proof in either
  direction.

## Verdict summary

| Docket lot | Package | Candidate verifier verdict | Decisive ground |
| --- | --- | --- | --- |
| W | WSTAR | **refutation-failed** | All guarded-corridor, horizon, language, and finite-cylinder attacks failed. |
| K | KAPPA | **refuted-as-stated** | (VII′) calls \(-\nu\), rather than ν, the nonnegative integer enemy; seed 1 gives \(-\nu=-1\). |
| D | DICHOTOMY | **refuted-as-stated** | The route uses \(g_k\mathbb Z[1/6]^2\) for its \(S_2\)-right convention, while that lattice is constant; the principal theorem uses \(\mathbb Z[1/2]\). |
| E | BUNDLE | **refuted-as-stated** | The SUPPLY-ZERO proof has a false strict boundary, and eventual pin lock admits \(1^\infty\) with seed \(-1\), so it is not equivalent to positive realization. |

All four claims received (a)--(e), a distinct red-capable exact-arithmetic
reproduction leg, and a whole-package verdict.  W's integer-restricted
successor remains open.  K's target sign, D's module declaration, and E's
eventual-negativity condition are exact repair obligations; no repair is made
or promoted by this verifier.
