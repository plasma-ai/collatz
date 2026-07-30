---
name: report
desc: Independent frozen-artifact verification report for the G1 five-row docket.
tags: []
sources: []
created: 2026-07-30T03:48:09Z
updated: 2026-07-30T05:57:57Z
---

# report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_mint_wave_a`.
- **Vehicle branch:** `main.collatz.g1.verify_mint_wave_a`.
- **Judged branch:** `main.collatz.g1`.
- **Pinned commit:** `70354aa19b6aa4987e52373e1a79f5f6dce4df49`.
- **Vehicle HEAD at filing:** `78a2b8a124a19f2c156932f7b89771905723da6d`.
- **Judged-branch HEAD at filing:**
  `50899090312dc8f9b7c58a5a8370ece59bca76c8`.
- **Read discipline:** committed bytes were extracted with `git archive` from
  the pin into the vehicle's scratch tree. No judged page was read from the
  working tree.
**Frozen docket roots:**

- `math/g1_tower/L591_linear_forms_import_row/`: `_index.md`,
  `evidence/_index.md`, `evidence/main.py`,
  `evidence/assets/SHA256SUMS`, and `evidence/results.json`.

- `math/g1_tower/L592_moving_threshold_bridge_height/`: `_index.md`,
  `_proof.md`, and both legs under `evidence/`.

- `math/g1_tower/L593_first_attainer_financing_law/`: `_index.md` and
  all files under `evidence/`.

- `math/g1_tower/L598_nonincreasing_bank_trio/`: `_index.md`, `_proof.md`,
  and all files under `evidence/`.

- `math/g1_tower/L597_saturated_flat_family/`: `_index.md`, `_proof.md`,
  and all files under `evidence/`; the cited
  `math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/`
  obstruction record was extracted beside it.

- `math/lemmas.md` for pinned context; `main.collatz.g1:math/lemmas.md`
  for the sanctioned live dependency read.

- **Verifier harness:** `.fractal/main.collatz.g1.verify_mint_wave_a/harness/`.
  Its exact-arithmetic and disjointness contract is
  `.fractal/main.collatz.g1.verify_mint_wave_a/harness/README.md`.

This report adjudicates all five rows in the binding order L591, L592, L593,
L598, L597.

## Independence

The docket-closing isolation output is preserved verbatim at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L598_L597_independence_filing.txt`.
The earlier per-lot records remain at
`harness/logs/L591_independence_filing.txt` and
`harness/logs/L592_L593_independence_filing.txt`.

1. **Worktree and merge isolation.** `git status --short` printed only this
   verifier's own `harness/`, `memory/report.md`, and current `plans/`
   surfaces, awaiting the authorized commit; there was no modification
   outside this node's seed. The resolved `MERGE_HEAD` path was absent, and
   `git log --oneline --merges main.collatz.g1..HEAD` printed nothing.
2. **Merge base.** `git merge-base HEAD main.collatz.g1` printed
   `70354aa19b6aa4987e52373e1a79f5f6dce4df49`, unchanged from the initial
   isolation baseline and equal to the frozen pin. `HEAD` was
   `78a2b8a124a19f2c156932f7b89771905723da6d`; the judged branch was
   `50899090312dc8f9b7c58a5a8370ece59bca76c8`. No merge commit or parent
   integration entered the vehicle.
3. **Pin resolution.** `git cat-file -t` identified the pinned object as a
   commit.
4. **Frozen read route.** `git archive` at that pin listed the exact L592
   and L593 lots in the earlier extraction, and the exact L598/L597 claim,
   proof, evidence, and cited-door trees in the fresh `36.3` extraction.
   Its sorted 50-file listing is
   `harness/logs/L598_L597_pin_extraction.txt` (SHA-256
   `4c569d3a2584e87020036cfae3c6b71944edfab955e8a39f49642d078180904b`).
   Every judged copy came from these archive extractions, never a corpus
   working tree.

`fractal radio subs --json` printed `[]`; no subscription was created.
At both initial planning and docket close, the sealed inbox metadata listed
only unread UUID `89CBF5E6`, from commissioning parent `main.collatz.g1`,
priority 6, subject
`Commissioning: docket #2A (L591,L592,L593,L598,L597) @ pin 70354aa1`.
No inbox body was opened.

Before any PDF was read, the pinned `SHA256SUMS` manifest was obtained with
`git show` and checked in two-space form. All three lines printed `OK`:

- `arxiv_1707.07229v1.pdf`:
  `9af6c7636eed929d8e24008d2969da3718ed53cf7091daf15d09dd7dd585dcef`;
- `de_weger_1989_cwi_tract_65.pdf`:
  `581a3632f6b2467282bc912dc3d1a6ee651d3df011fe0e50518487e21e38499c`;
- `bugeaud_laurent_1996_padic_distance_powers.pdf`:
  `6eb97121480918ce93b957d26e6f2817779478aecc7debe17c5551f9de1a7318`.

The command and printed output are at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L591_source_authentication.txt`.

## L591 (a) Restatement

L591 has three imported theorem faces and three derived consumer interfaces.

1. **Archimedean face.** For a nonzero multiplicative form in \(l\) algebraic
   numbers, the Ddamulira--Luca--Rakotomalala quotation of Matveev gives
   (A.1), with integer \(A_j\) above the stated height/logarithm floors and
   first-power dependence on \(\log(eD_0)\). In the rational \(l=2,3\)
   cases the row derives additive bounds (A.2)--(A.4), deliberately retaining
   integer \(A_j\)'s. Its three-log specialization controls
   \[
   r\log 3-s\log 2-\log(b/a)
   \]
   for distinct coprime positive odd endpoints.
2. **General two-adic face.** De Weger's Lemma 2.6 supplies (B.2) under all
   printed valuation, Kummer-degree, coefficient-order, and nonvanishing
   hypotheses. The row reproduces the full printed constant table. Its
   displayed specialization (B.3) uses the \(56e/15\) branch only for
   \(2\le n\le7\); the card annotation expressly replaces it by \(8e/3\)
   and \(C_1(2,n)=2770008\) at \(n\ge8\).
3. **Sharper two-log two-adic face.** Bugeaud--Laurent Theorem 3 supplies
   (C.1) for multiplicatively independent units. The row specializes it to
   \(v_2(3^dm-1)\) in (C.2) and closes the dependent \(m=3^r\) face by exact
   LTE in (C.3).

Interface C1 is the explicit archimedean bridge lower bound (I.1)--(I.2).
Interface C2 consists of the rider-free squared-log two-log cap and the
first-\(\log B\) de Weger alternative with all of its riders retained.
Interface C3 claims an effective finite ceiling for every fixed positive
type
\[
2^a\mu=3^b\mu'+c
\]
by combining (I.6)--(I.8) with the independent two-adic ceiling (I.9).
The statement ends with a five-item ledger purporting to close every
vanishing or dependent face.

The two commissioned annotations say, respectively, that the \(21/10\)
coefficient-conversion bound is tightest at \(B=1\), with margin about
\(0.0014\), and that (B.3) is only the \(n\le7\) branch.

## L591 (b) Checklist

The following labels reproduce every canonical mode and named pattern in the
governing checklist.

- **"almost all" quietly upgraded to "all": not-applicable.** No density or
  almost-everywhere premise occurs. Universal source theorems retain their
  printed hypotheses.
- **induction that presupposes termination: not-applicable.** No orbit
  termination induction is used.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  Every asserted bound is imported from a named theorem or
  derived deterministically.
- **circular use of a statement equivalent to Collatz: not-applicable.**
  The imported results are Diophantine inequalities and no Collatz
  conclusion is assumed.
- **exceptional sets dropped from density arguments: not-applicable.** There
  is no density argument.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: no defect found.**
  The two-adic theorems are applied to explicit rational
  odd units and integer exponents; no shift-space conclusion is transported
  to integer orbits.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found.**
  The card says explicitly that finite evidence does not
  verify the imported theorems. The author and verifier computations check
  transcription, algebra, brackets, and finite stress inputs only.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  No relaxed dynamics appears.
- **Model-class transport instead of entailment: not-applicable.** L591 does
  not classify an axiom extension or claim novelty from a shared model class.
- **Uniformity over an infinite family asserted from finitely many instances: no defect found.**
  The de Weger branches are separated at \(n=8\), source
  constants retain their \(n,q,V_j\) dependence, and the annotation prevents
  (B.3) from being read uniformly beyond \(n=7\). The deliberately uniform
  replacement went red in the verifier harness.
- **Consequence sentences are claim surfaces: refuting defect found.**
  Degenerate-ledger item 5 says that, at \(c=0\), a fixed type can have an
  infinite affine family. For fixed \(\mu,\mu'\), two exponent pairs imply
  \(2^{a-a'}=3^{b-b'}\), hence are equal. There is at most one pair.
- **Sequence quantifiers carry inventory bounds in the claim text: not-applicable.**
  L591 has no claim over an orbit-position inventory. Its
  infinite algebraic families are fenced directly by theorem hypotheses.
- **Reproducibility notes are claims: no defect found.** From the archive
  extraction, `python3 main.py` printed all 23 `PASS` lines and exit 0.
  The stronger `--frozen` run additionally printed
  `PASS source_sha256_pins` and exit 0. Full output is preserved in
  `harness/logs/L591_evidence_rerun.txt` and
  `harness/logs/L591_evidence_frozen_rerun.txt`.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below uses the required full word.
- **Certified-bracket functions fail loudly: no defect found.** The author's
  exact brackets and the verifier's disjoint inverse-exp brackets raise on
  cap exhaustion. The verifier independently certifies
  \[
  0.001387711331890
  <\frac{21}{10}-(1+\log3)
  <0.001387711331891.
  \]
- **A harness leg with no failing input is decoration: no defect found.**
  The source leg fails first at
  \(N=50,k=1,m=2^{50}-1\) under `--mutate height_factor2`; the interface leg
  fails at \(N=50,k=5,m=2^{50}-5,O=3654389\), where
  \(v_2(3^Om-1)=27\), under `--mutate fake_cap10`. The \(n=8\) false-uniform
  branch also fails under `--mutate yu_uniform`.

## L591 (c) Weakest steps

1. **Source transcription and branch conditions.** Rendered PDF pages, rather
   than OCR text alone, were checked against every displayed hypothesis and
   factor. Substitution of \(l=2,3\) in
   \(1.4\cdot30^{l+3}l^{4.5}\) gives exactly \(K_2,K_3\). De Weger's
   \(B_0,B_n,B',B,W\), Kummer condition, coefficient-order condition, all
   21 table entries, and both terminal factors in (B.2) agree with the
   print. At \(p=2,d=e_P=f_P=1\), the remaining power is
   \(3^n(\log2)^{-(n+2)}\); \(56e/15\) applies only through \(n=7\).
   Bugeaud--Laurent's coefficient \(24pg/(p-1)\), \(D^4\), squared maximum,
   height factors, and weak inequality also agree.
2. **The additive conversion.** Put
   \(X=K_lA_1\cdots A_l\log(e\max(B,3))\). The split
   \(B=1,2,\ge3\) gives
   \(\log(e\max(B,3))\le(21/10)\log(eB)\). When \(|L|<1\),
   \(|e^L-1|<e|L|\); enlarging the exponent coefficient from \(21/10\)
   to \(4\) absorbs the additive 1. For (A.4),
   \(A_1A_2A_3=2\lceil\log\max(a,b)\rceil<4H(a,b)\), while
   \(24\log3\log2>16\), yielding the displayed \(C_A\) bound. A disjoint
   inverse-exp calculation reproduced these inequalities.
3. **The fixed-type ceiling and its boundary.** For \(c>0\), (I.5) makes the
   logarithmic form equal
   \(\log(1+c/(3^b\mu'))>0\). The elementary bound
   \(\max(a,b)\le R_T(b+1)\) and monotonicity beyond
   \(b\ge\lceil\kappa_T\rceil+1\) give \(b<b_T\), hence the asserted finite
   archimedean ceiling. The valuation split leading to (I.9) is also exact.
   This derivation cannot justify the later \(c=0\) infinite-family sentence:
   at that boundary the fixed-type equation has at most one exponent pair.

A full display-by-display audit table is preserved at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/L591_SOURCE_AUDIT.md`.

## L591 (d) Strongest attack

The strongest attack was to relax the positive-carry face exactly where the
claim's own degenerate ledger does and negate its consequence. It succeeds.
Assume two positive exponent pairs solve the same fixed \(c=0\) type:
\[
2^a\mu=3^b\mu',\qquad 2^{a'}\mu=3^{b'}\mu'.
\]
After cancellation,
\[
2^{a-a'}=3^{b-b'}.
\]
Taking the 2-adic and 3-adic valuations, or using unique factorization,
forces \(a-a'=b-b'=0\). Thus a fixed type has at most one exponent pair and
cannot carry the asserted infinite affine family. Allowing
\((\mu,\mu')\) to vary would change the object that the sentence calls
fixed; it is not a repair of the pinned wording.

The separate attack on source fidelity failed to find a source defect:
(A.1), (B.2), (C.1), their specializations, all three interfaces, the tight
\(21/10\) annotation, and the \(n\le7\) annotation survived. The finding is
therefore localized to a claim-surface consequence, not to the three imported
theorems or their interfaces. It does not alter L577(C)'s max entries or
L577(D)'s hop form.

Independent reruns, all from the vehicle directory:

```sh
python3 harness/l591_source_constants.py
python3 harness/l591_source_constants.py --mutate height_factor2
python3 harness/l591_source_constants.py --mutate yu_uniform
python3 harness/l591_interface_stress.py
python3 harness/l591_interface_stress.py --mutate fake_cap10
```

The green runs exit 0 and the three mutations exit nonzero. Leg A uses
rational bisection against certified Taylor enclosures for \(\exp\), not the
author's forward atanh series. Leg B constructs an exponent by target-first
two-adic bit lifting, not the author's forward rectangular enumeration.
Both cover \(2^N-1,2^N-3,2^N-5\) at \(N=50,100,500\). Printed outputs are
under `.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/`.

The refuting finding was sent to the commissioning parent at priority 7 as
radio UUID `E3FF87BC`.

## L591 (e) Dependencies

The sanctioned filing-time read was
`git show main.collatz.g1:math/lemmas.md`; its parsed output is preserved at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L591_live_ledger_dependencies.txt`.
The docket-closing re-read at judged-branch commit
`50899090312dc8f9b7c58a5a8370ece59bca76c8`, preserved in
`harness/logs/L598_L597_live_ledger_filing.txt`, shows no movement in any
L591 dependency.

- **L328:** conservatively treated as consumed by the statement that the
  \(u=1\) slice is served there. Its live row is proved, non-stale, and clears
  the dependency acceptance floor.
- **L381:** consumed in degenerate-ledger item 3 for the positive odd bridge
  carry and consequent nonvanishing. Its live row is proved, non-stale, and
  clears the dependency acceptance floor.
- **L579:** cited only to identify the positive Mersenne-carry scope, not as a
  premise of any imported inequality.
- **L428:** an orientation/roadmap target, not a premise.
- **L592 and L595:** named consumers of L591, not premises of L591.
- **L591:** self-identification only.

The three published theorems are sources rather than claim-ledger rows. Their
bytes, theorem locations, hypotheses, and specializations were audited
directly as described above.

The pinned frontmatter nevertheless says `depends_on: []`, while the full
statement uses L381 and, on the conservative reading, L328. The live rows
clear the validity threshold, so the omission does not add a dependency-floor
failure, but the metadata/provenance description is inaccurate. This was
radioed to the commissioning parent at priority 7 as UUID `0B812D1B`.
There is no batch-internal premise for L591.

## L591 Verdict

**refuted-as-stated.**

The fixed-type \(c=0\) infinite-affine-family consequence is false. The
source imports, their displayed specializations, all three consumer
interfaces, and both commissioned annotations survived the audit. A localized
repair is to replace the false consequence by: the logarithmic form can
vanish at the matching \(\langle2,3\rangle\)-ratio, but for fixed
\((\mu,\mu')\) there is at most one exponent pair.

## L592 (a) Restatement

L592 is explicitly a candidate proof, and its \(u\ne1\) face is explicitly
conditional on L591 C1. Its \(u=1\) face instead consumes L328.

For an \(H\)-hop anchor pair, it first combines the positive iterated
Mersenne-carry identity with the endpoint logarithmic form. If both endpoint
mantissas are at most \(M\), it claims
\[
 X<\frac{14427}{10000}H(eB_w)^{C_M}\quad(u\ne1),
 \qquad
 X<520H O^{133/10}\quad(u=1).
\]
The first inequality uses L591 C1 once, after all intermediate mantissas have
cancelled; the second is import-free apart from L328.

On a late stretch of \(J\) consecutive-pd witness windows, with \(H\ge J\)
all-anchor hops and exit-height extrema \(t_-,t_+\), the row claims
\[
\begin{aligned}
B_w&<153\sum_{i<J}t_i+134J, &
X&>2^{(2/5)t_--1},\\
t_{i+1}&<102t_i+89, &
t_{i+1}&>(2/5)t_i,\\
t_+&<102^{J-1}(t_-+1),&
B_w&<2H102^H(t_-+1).
\end{aligned}
\]
It then defines
\[
 K_M(t)=\left\lfloor
 \frac{(2/5)t-C_M(\log_2(t+1)+5)}{9C_M}
 \right\rfloor
\]
and claims \(H>K_M(t_-)\). If the stretch starts with clearance \(Q\), the
geometric floor
\[
T(H,Q)=\frac{19}{60}\left(\frac25\right)^{H-1}Q
\]
defines \(H_0^M(Q)=\max\{H\ge1:H\le K_M(T(H,Q))\}\), and no bounded-bank
\(u\ne1\) return occurs within that many hops. The thresholds grow,
respectively, linearly in height and logarithmically in clearance.

The scope paragraph calls this a spacing law, not a payment, supply, density,
or effective-onset law. Its four blockers are single-sided low returns,
high-bank excursions, only logarithmic \(H_0^M\) growth, and the ineffective
H1 onset.

## L592 (b) Checklist

- **"almost all" quietly upgraded to "all": not-applicable.** The late
  quantifier comes from TENDING, not a density-one premise.
- **induction that presupposes termination: not-applicable.** The finite
  recurrences are over a given stretch; termination is never assumed.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  Every displayed estimate is deterministic.
- **circular use of a statement equivalent to Collatz: not-applicable.**
  Neither endpoint face assumes convergence or the desired G1 exclusion.
- **exceptional sets dropped from density arguments: not-applicable.** There
  is no density argument.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not-applicable.**
  All objects are actual positive shortcut-\(T\) orbit
  anchors; no symbolic or 2-adic model is transported to integers.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found in the theorem derivation.**
  The finite evidence tests identities,
  constants, schedules, and mutations, not the universal claims.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  The height inequalities use exact odd/even accounting.
- **Model-class transport instead of entailment: not-applicable.** The scope
  is a direct implication on actual anchor pairs and pd stretches.
- **Uniformity over an infinite family asserted from finitely many instances: refuting defect found in the reproducibility sentence.**
  The proof reports a value for the actual family
  \(C_M\), while the evidence substitutes one strict lower surrogate. At
  \(M=3\), the printed value is false.
- **Consequence sentences are claim surfaces: refuting defect found.** The
  proof consequence “the evidence prints \(K_M(200C_M)=3\)” asserts the
  displayed definition's value, but the exact value at \(M=3\) is 2.
- **Sequence quantifiers carry inventory bounds in the claim text: no defect found.**
  \(J\), \(H\), the endpoint pair, the late stretch, and the
  eventual-onset qualification are explicit. The four blockers prevent a
  spacing statement from being read as a supply statement.
- **Reproducibility notes are claims: refuting defect found.** Fresh archive
  reruns reproduce the committed JSON and `RESULT GREEN`, but the code
  evaluates `C_M_lower()`, not \(C_M\). Its unrestricted \(H_0^M\) helper
  also silently returns 400 at a cap-exhausting input.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below uses the mandated full word.
- **Certified-bracket functions fail loudly: refuting defect found.**
  `H0_M(Q,cm,cap=400)` returns `best` without testing \(H=401\). At
  \(C=\texttt{C_M_lower()}\) and \(Q=10^{200}C\), it returns 400 although
  its defining inequality still holds at 401. This attacks the evidence
  helper's fail-loud contract, not the uncapped mathematical definition.
- **A harness leg with no failing input is decoration: no defect found.**
  The disjoint verifier goes red at \(m'=2^{50}-1\) when the carry is
  deleted; at \(C=10^{12},t=200C,H=27\) when the threshold denominator is
  changed; at \(M=3,t=200C_3\) when the false note is repaired; and at
  \(Q=10^{200}C,H=401\) when the cap defect is repaired.

## L592 (c) Weakest steps

1. **Endpoint cancellation and sign.** The target-first reverse-ledger
   verifier reconstructed actual hops and checked
   \(2^{g+d'}m'=3^dm+(2^g-1)\), including every boundary target
   \(m'=2^N-1,2^N-3,2^N-5\) for \(N=50,100,500\). The positive carry
   gives \(0<\epsilon\), and the \(u\ne1\) C1 composition and
   \(143/10\mapsto133/10\) exponent change on \(u=1\) both survived.
2. **Height recursion and collision.** Exact power comparisons give
   \(\log_2(19/12)<663/1000\),
   \(1+455(663)/3000<102\), and
   \(400(663)/3000<89\), so H-REC's constants are safe. H-DROP follows
   from the even-step budget. Iterating from the minimum in both directions
   gives (2.5), and the coefficient bounds in the \(K_M\) collision leave
   the claimed strict margin. The proof's separate numerical note does not:
   at \(M=3\),
   \[
   C_3=24(7/5)30^6\,3^{9/2}(\log3)^2\log2.
   \]
   The strict bounds \(5/3<\sqrt3<2\), \(1<\log3<2\), and
   \(2/3<\log2<1\) imply
   \[
      2^{48}<200C_3+1<2^{57},
      \qquad
      2<\frac{75-\log_2(200C_3+1)}9<3.
   \]
   Thus \(K_3(200C_3)=2\), not 3. The evidence calls `C_M_lower()` and
   labels its result as the actual \(C_M\).
3. **Clearance threshold.** \(T(H,Q)\) decreases in \(H\); on the positive
   range \(K_M\) increases in its argument. Thus membership at
   \(H_0^M(Q)\) gives the collision for every earlier actual return. The
   asymptotic scale is logarithmic, and the four scope blockers are honest.
   This mathematical argument is distinct from the unsafe evidence cap.

## L592 (d) Strongest attack

The strongest semantic attack is the exact \(M=3\) calculation above. It
refutes a sentence in the required `_proof.md`, while localizing the failure
away from the endpoint and threshold theorems. The independent harness is
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/l592_bridge_height.py`.
It uses only integers and `Fraction`, prescribes terminal mantissas and solves
the hop ledger backwards, and bounds \(\log2\) by a right-Riemann sum. The
author's legs enumerate forward orbits and use atanh logarithm series, so both
generation direction and analytic primitive are structurally disjoint.

Exact bounded reruns from the vehicle directory are:

```sh
tmp/venv_36_2/bin/python harness/l592_bridge_height.py --search-cap 12 --riemann-n 300000 --scale-bits 80
tmp/venv_36_2/bin/python harness/l592_bridge_height.py --mutate drop_carry --search-cap 12 --riemann-n 300000 --scale-bits 80
tmp/venv_36_2/bin/python harness/l592_bridge_height.py --mutate threshold_denominator --search-cap 12 --riemann-n 300000 --scale-bits 80
tmp/venv_36_2/bin/python harness/l592_bridge_height.py --mutate repair_km_note --search-cap 12 --riemann-n 300000 --scale-bits 80
tmp/venv_36_2/bin/python harness/l592_bridge_height.py --mutate repair_h0_cap --search-cap 12 --riemann-n 300000 --scale-bits 80
```

The first exits 0 and every mutation exits 1; output is in
`harness/logs/L592_disjoint_*.txt`. Fresh author reruns are
`L592_evidence_rerun_aggregate.txt`, `L592_evidence_rerun_endpoint_law.txt`,
and `L592_evidence_rerun_height_recursion_law.txt`; both regenerated JSON
files byte-match the pin.

A direct frozen-helper attack is:

```sh
tmp/venv_36_2/bin/python harness/l592_author_cap_probe.py \
  --author-dir tmp/audit/36.2_execute_frozen/math/g1_tower/L592_moving_threshold_bridge_height/evidence/height_recursion_law \
  --q-power 200 --cap 400
```

It exits 1 after printing
\(K_M(T(401,Q))=938461290553460971907534696471880726985\ge401\)
despite a returned value of 400. Findings were radioed as UUIDs
`0723B614`, `33D192FD`, and `29EAE1CE`; precision clarification
`F37170CD` records that the cap input uses the frozen rational
`C_M_lower()`. None touches L577(C)'s max entries or L577(D)'s hop form.

## L592 (e) Dependencies

The sanctioned live-ledger read was made at parent commit
`50899090312dc8f9b7c58a5a8370ece59bca76c8`; exact rows and the parsed table
are in `harness/logs/L592_L593_live_ledger_dependencies.txt` and
`L592_L593_live_ledger_compact.txt`. The docket-closing re-read at the same
commit is `harness/logs/L598_L597_live_ledger_filing.txt` and confirms no
movement.

- L328 clears the \(u=1\) face; L379 and L381 clear the hop/fiber
  identities; L29 clears the divergent-orbit value-floor use.
- L577 supplies eventual positive clearance, L578 the window
  budgets/recurrences, L579 the telescope estimate, and L580 the iterated
  endpoint identity. None clears clause (e) at filing time.
- L580 is a material premise of (1.1) but is absent from frontmatter
  `depends_on`.
- Under the batch rule, L591 does not clear because its preceding verdict is
  refuted-as-stated. Under the localized alternative reading, L592 uses only
  C1, and that interface survived L591's audit. Both readings are recorded.

Thus clause (e) fails even under the localized C1 reading, independently of
the false numerical note.

## L592 Verdict

**refuted-as-stated.**

The required proof contains the false universalized numerical consequence
\(K_M(200C_M)=3\), contradicted exactly at \(M=3\); its evidence helper also
silently certifies a cap artifact. Clause (e) independently fails. The core
endpoint laws, height recurrences, moving-threshold inequalities, explicit
import conditionality, spacing-only scope, and all four named blockers
survived the strongest attacks.

## L593 (a) Restatement

For every anchor \(i\), let \(j\) be the first future anchor attaining the
maximum future absolute score \(B_{\rho_h}=3d_h-2\rho_h\). L593 identifies
\(j\) in both directions with the first pd anchor after \(i\), and asserts
four equivalent financing faces:
\[
\begin{aligned}
Q_i&=\max(0,3d_j-2(\rho_j-e_i)),\\
Q_i&=\max(0,\Theta_i),\qquad
\Theta_i=2d_i+3d_j-2(\rho_j-\rho_i),\\
\sum_{h<s}Q_{i_h}
 &=5\sum_{h\le s}d_{i_h}-3d_{i_0}-2d_{i_s}
   -2(\rho_{i_s}-\rho_{i_0}),\\
3d_j-2g_h&=Q_i+2(e_h-e_i)\qquad(Q_i>0),
\end{aligned}
\]
where the third identity holds on every positive sub-stretch of consecutive
pd anchors and, in the fourth, \(h\) is the anchor immediately before \(j\).
Because \(Q_i=\max(0,\Theta_i)\), the two quantities tend to infinity
termwise together along consecutive pd anchors.

The statement includes two boundary repairs. The reset and carry entries in
L577(C)'s maximum may tie, so a case split gives reset tie priority; seed 27
at anchor time 18 has both entries equal to \(Q=1\). The raw terminal and
reset-attainer readings require \(Q_i>0\); seed 3 at anchor time 0 has
\(Q=0\) and raw margin \(-3\).

Its scope claim is that the record ledger is L578(e)'s existing telescope,
not a new object. The marginal content is the clipped all-anchor form, the
two-direction first-attainer identification, and the repairs. On the
positive-clearance tail, the L305 strict-interior identity compresses
reversibly to the same financing equation and supplies no second bound.

## L593 (b) Checklist

- **"almost all" quietly upgraded to "all": not-applicable.** There is no
  density or almost-everywhere premise.
- **induction that presupposes termination: not-applicable.** The record
  argument is pointwise; the finite telescope is over a specified
  sub-stretch.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  All four faces are exact integer identities.
- **circular use of a statement equivalent to Collatz: not-applicable.** H1 is
  composed only to restate its demand; it is not used to prove a Collatz
  conclusion.
- **exceptional sets dropped from density arguments: not-applicable.** No
  exceptional-set or density argument occurs.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not-applicable.**
  The record algebra and direct hop checks use actual
  positive integer orbits.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found in the mathematical claim.**
  The universal result follows from suffix-record
  algebra. The seed sweeps are reproducibility checks, not its proof.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  No relaxed dynamics appears.
- **Model-class transport instead of entailment: not-applicable.** The L305
  join is derived as an identity, not inferred from sharing a model class.
- **Uniformity over an infinite family asserted from finitely many instances: no defect found in the theorem.**
  The formula is proved for an arbitrary attained suffix
  maximum. The finite probe is not cited as universal proof.
- **Consequence sentences are claim surfaces: no defect found in the scope consequences.**
  Direct expansion of L578(e) gives exactly the displayed
  ledger, so “sharpening, not a new object” is honest. The TENDING
  equivalence follows termwise from \(Q_i=\max(0,\Theta_i)\).
- **Sequence quantifiers carry inventory bounds in the claim text: no defect found.**
  The inventory is the consecutive-pd-anchor stream, the ledger
  is restricted to positive sub-stretches, and the terminal raw form carries
  \(Q_i>0\).
- **Reproducibility notes are claims: refuting defect found.** Both fresh
  evidence runs reproduce every pinned total. However, the evidence card says
  the first-attainer equality is checked “for every tested anchor,” while
  `first_arg[i]` is constructed only when `Q[i] > 0`. Seed 259 supplies a
  concrete accepted but unchecked zero-clearance role.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below is spelled in full.
- **Certified-bracket functions fail loudly: no defect found.** There is no
  numeric bracket routine; the author orbit probe raises on its explicit step
  cap, and the verifier's direct stream does the same.
- **A harness leg with no failing input is decoration: no defect found.**
  Named red inputs exist for clipping, tie choice, attainer priority, the
  coefficient 5, and the \(Q>0\) terminal guard. In particular seed 27 at
  time 18 kills exclusive branching, and seed 259 at time 0 kills the
  advertised all-role evidence coverage. The standing-family subleg itself
  fails at the first hop from \(2^{50}-1\) when its positive carry is deleted.

## L593 (c) Weakest steps

1. **First attainer.** Let \(M=\max_{h>i}B_{\rho_h}\), and let \(j\) be its
   first attainer. Every \(k\) with \(i<k<j\) has
   \(B_{\rho_k}<B_{\rho_j}\), hence is not a suffix record; \(j\) is a
   suffix record because no later score exceeds \(M\). Thus \(j\) is exactly
   the first pd anchor. From the definition at \(e_i=\rho_i+d_i\),
   \[
   Q_i=\max(0,M+2e_i)
      =\max(0,3d_j-2(\rho_j-e_i))
      =\max(0,\Theta_i).
   \]
   This proof includes \(Q_i=0\), the face the author probe fails to test.
2. **Ledger and terminal spike.** For consecutive pd anchors with positive
   clearance, the clip opens and
   \(Q_{i_h}=2d_{i_h}+3d_{i_{h+1}}
   -2(\rho_{i_{h+1}}-\rho_{i_h})\). Summation collects endpoint
   coefficients \(2,3\) and interior coefficient 5, yielding the stated
   identity on every sub-stretch, not only maximal ones. If \(h\) immediately
   precedes \(j\), then
   \(\rho_j-e_i=(e_h-e_i)+g_h\), which gives the terminal spike. This last
   substitution fails with clipped \(Q=0\), exactly as the guard says.
3. **Repairs and predecessor scope.** Splitting L577(C)'s future maximum into
   the next anchor and all anchors beyond it gives an inclusive maximum, so a
   reset/carry tie is possible. Direct anchor-block replay gives the stated
   seed-27 tie and seed-3 raw margin. Expanding
   \(\sum(5d-Q)=S_a-S_b\), \(S_h=3d_h-2\rho_h\), reproduces the record
   ledger verbatim; hence the claimed relation to L578(e) is a sharpening,
   not novelty. The L305 strict-interior equation is the same suffix-record
   recurrence on the positive-clearance tail and adds no bound.

## L593 (d) Strongest attack

The strongest mathematical attacks targeted precisely the repaired faces:
zero clearance, equal reset/carry branches, tied future maxima, non-maximal
positive sub-stretches, and the strict-interior versus adjacent L305
convention. They failed to refute the four identities. The exact disjoint
harness is
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/l593_financing.py`.
It exhausts 40,000 finite depth/gap words using pairwise record comparisons,
then advances actual repair and boundary orbits by the whole-anchor hop
identity. The author's route iterates \(T\) one step at a time and constructs
suffix-max arrays, so both generation and record-search primitives differ.

Exact bounded reruns are:

```sh
tmp/venv_36_2/bin/python harness/l593_financing.py --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate drop_clip --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate latest_attainer --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate ledger_5_to_4 --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate drop_q_guard --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate exclusive_tie --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
tmp/venv_36_2/bin/python harness/l593_financing.py --mutate drop_boundary_carry --depth-cap 5 --gap-cap 4 --word-length 4 --hop-cap 400 --boundary-hops 16
```

The green run checked 26,775 zero-clearance roles, 825 ties, and 133,610
positive sub-stretch ledgers, plus 144 direct hops on
\(2^N-1,2^N-3,2^N-5\), \(N=50,100,500\). Every mutation exits 1 at a
printed input. Logs are `harness/logs/L593_disjoint_*.txt`.

The evidence claim itself did fall. The bounded frozen-code attack

```sh
tmp/venv_36_2/bin/python harness/l593_author_blindspot.py \
  --author-file tmp/audit/36.2_execute_frozen/math/g1_tower/L593_first_attainer_financing_law/evidence/probe_cluster.py \
  --seed 259 --step-cap 10000 --tail-steps 16
```

exits 1. At anchor time 0, \(Q=0\); the immediate future anchor has score
\(-7\), while the true first attainer and first pd anchor is at time 7 with
score \(-5\). Both candidate formulas clip to zero, `first_arg` remains
`None`, and frozen `analyze()` reports no failure. Thus the claimed
every-anchor cross-check is false even though the theorem survives.

The fresh author `main.py` rerun itself printed both expected `RESULT GREEN`
lines, every pinned total, and final `RESULT GREEN`; see
`harness/logs/L593_evidence_rerun.txt`. Findings were radioed as UUIDs
`EB053B8F` and `0A975550`. The repaired L577(C) maximum was confirmed, so no
L577(C)/(D) repair tripwire is triggered.

## L593 (e) Dependencies

The filing-time sanctioned ledger read, at parent commit
`50899090312dc8f9b7c58a5a8370ece59bca76c8`, is preserved in
`harness/logs/L593_live_ledger_filing.txt`; no relevant stale mark appeared.
The docket-closing re-read at the same commit is
`harness/logs/L598_L597_live_ledger_filing.txt` and confirms no movement.

- L577(A)/(B)/(C)/(E) supplies the attained anchor record, clearance,
  inclusive max recursion, run-point law, and TENDING composition. It is
  load-bearing and does not clear clause (e) at filing time.
- L305(b), including its strict-interior convention, clears the join's
  dependency check.
- L578(e) is most naturally a quoted predecessor/refutation target used to
  audit the marginal-content claim, not a premise: the ledger is derived
  directly above. On the conservative reading that treats it as a premise,
  it independently does not clear clause (e).
- The attained-maximum fact is described as the kernel-held
  `d3_isGreatest`, housed on L527's statement module. On the direct
  kernel-fact reading it is an independently certified primitive; on the
  claim-row reading L527 is open and fails clause (e). Both readings are
  filed.
- L428 is a machinery/provenance citation on the surrounding page rather
  than a premise of the stated identities. If treated conservatively as a
  premise because it appears in `depends_on`, its open row also fails.

L577 alone makes clause (e) fail under every reading.

## L593 Verdict

**refuted-as-stated.**

The pinned evidence description falsely claims all tested anchors receive a
first-attainer cross-check; seed 259 proves that its \(Q=0\) face is skipped.
Clause (e) independently fails on the load-bearing L577 citation. The four
mathematical identities, both repairs, the termwise TENDING equivalence, the
L578(e)-sharpening scope correction, and the no-second-bound L305 join
survived independent re-derivation.

## L598 (a) Restatement

L598 deliberately places three rungs on one card. Its setting is the positive
shortcut-\(T\) anchor stream: an anchor has
\(x+1=2^d m\), \(m\) odd, and consecutive anchors obey
\[
  m'2^{d'+g}=3^d m+(2^g-1).
\]
A hop is frozen when \(m'=m\), strict when \(m'<m\), and a length-\(N\)
non-increasing run consists of \(N\) consecutive hops with
\(m_{n+1}\le m_n\).

**NBT**, a proved rung, excludes an infinite non-increasing anchor tail on a
divergent orbit; equivalently the mantissa bank rises infinitely often.
**NBT-F**, also a proved rung, says every frozen hop satisfies
\[
  2^{10d'}<1080^{10}d^{133},
\]
so its landing depth is logarithmic in its source depth. On the stated finite
box \(m\le2000,\ g\le64,\ d\le400\), it additionally reports exactly the
three frozen solutions
\((1,1,1,1),(1,2,3,1),(3,3,4,1)\), and reports 330 non-frozen violations
of the crash bound on the census corpus.

**NBT-Q** is expressly labeled a candidate proof in the statement. With
\[
 E(D)=\min\{s\ge1:1080^{10}s^{133}>2^{10D}\},
\]
it records \(E(99),E^2(99),E^3(99),E^4(99)\) as
\(103,127,444,6627434399\). A non-increasing run has at most
\((m_0-m_N)/2\) strict hops; every frozen hop satisfies
\(d_n\ge E(d_{n+1})\); and a frozen block of length \(k\) in the
all-depth-\(\ge99\) regime begins at depth at least \(E^k(99)\). Thus, if
\(T=\max\{k:E^k(99)\le D_{\max}\}\),
\[
 N\le \frac{m_0-1}{2}+\frac{m_0+1}{2}T.
\]
Under the strict physical ceiling \(D_{\max}<E^4(99)\), this gives
\(N\le2m_0+1\). The statement expressly leaves shallow runs and bank-rising
configurations outside this rung.

The N1/N2 ruling says the frozen condition removes the mantissa freedom used
by both door no-gos: the L328 form becomes \(A-d\log_2 3\), while the result
claims a structural exclusion/run length, not a per-hop bank payment or a
rate law.

## L598 (b) Checklist

- **"almost all" quietly upgraded to "all": not-applicable.** No density-one
  input appears. NBT is proved by contradiction from an arbitrary infinite
  tail, and NBT-F is pointwise.
- **induction that presupposes termination: no defect found.** NBT-Q's
  backward induction is over a specified finite frozen block. NBT's
  eventually-constant step uses a non-increasing sequence of positive
  integers, not termination of the orbit.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  Every theorem step is an exact identity, inequality, or finite block count.
- **circular use of a statement equivalent to Collatz: not-applicable.** The
  proof assumes a divergent orbit only to derive a contradiction with the
  proposed non-increasing tail; it does not assume the tower kill.
- **exceptional sets dropped from density arguments: not-applicable.** There
  is no density argument.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not-applicable.**
  All hop identities and anchor streams are on positive integer orbits.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found in the theorem rungs.**
  NBT, NBT-F, and the NBT-Q ledger are argued symbolically. The three-solution
  and corpus-reality sentences retain their explicit finite domains.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  No relaxed dynamics is used.
- **Model-class transport instead of entailment: not-applicable.** The N1/N2
  ruling checks the frozen equation directly rather than transporting a
  conclusion between model classes.
- **Uniformity over an infinite family asserted from finitely many instances: no defect found.**
  The universal frozen crash comes from L328, not the finite solution table.
  The enumeration and census statements name their boxes; the disjoint
  landing-first enumeration reproduces the entire stated box.
- **Consequence sentences are claim surfaces: no defect found in the rung consequences.**
  The strict ceiling is essential and is retained in the statement, card
  description, and door summary. Weakening \(D_{\max}<E^4(99)\) to
  \(D_{\max}\le E^4(99)\) fails on the exact abstract ledger
  \([E^4(99),E^3(99),E^2(99),E(99),99]\), so the filed strictness is
  meaningful. The N1/N2 ruling also says only structural length is obtained,
  never rate-law payment.
- **Sequence quantifiers carry inventory bounds in the claim text: no defect found.**
  The run inventory \(n=0,\ldots,N\), all-depth-\(\ge99\) hypothesis,
  \(D_{\max}\), and strict physical ceiling are explicit. The finite census
  has a stated domain.
- **Reproducibility notes are claims: refuting defect found.** The documented
  default rerun reproduces every printed total and the committed JSON.
  However, the exposed `--step-cap` silently truncates streams: at cap 100,
  12,750 seeds exhaust, the headline counts change, and the control still
  prints `failure_count: 0` and `GREEN`. Separately, changing only
  \(E(444)\) by one leaves the Q2 failure list empty and `GREEN`, because
  exact iterate values are printed but only strict escalation is asserted.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below is spelled in full.
- **Certified-bracket functions fail loudly: not-applicable as written to brackets.**
  L598 has no bracket/enclosure routine. The analogous silent exhaustion in
  its capped orbit enumeration is nevertheless a real reproducibility defect
  filed immediately above.
- **A harness leg with no failing input is decoration: refuting defect found in the author Q2/Q4 coverage.**
  A wrong \(E^4(99)\) value and cap-truncated Q4 totals both leave the author
  control green. The verifier leg is non-decorative: it goes red at
  \(2^{50}-1\) when the carry is dropped, at the genuine frozen hop
  \((1,1,1,1)\) when the constant is dropped, at \(D=444\) for a wrong
  iterate, and at the exact \(D_{\max}=E^4(99)\) ceiling boundary when
  strictness is weakened.

## L598 (c) Weakest steps

1. **Frozen-hop Diophantine step.** When \(m'=m\), put
   \(A=d'+g\) and \(k=2^A-3^d\). THEOREM U gives
   \(mk=2^g-1\), hence \(0<k<2^g\). Therefore, with
   \(u=k/2^A<2^{-d'}\le1/2\),
   \[
     0<A-d\log_2 3=-\log_2(1-u)<3\,2^{-d'}.
   \]
   L328 at \((p,q)=(A,d)\) then gives
   \(2^{d'}<1080d^{133/10}\), whose tenth power is exactly NBT-F.
   No NBT-Q assertion enters this derivation.
2. **Tail exclusion and effectivity.** A non-increasing positive-integer
   tail has only finitely many strict drops and is eventually frozen. At a
   frozen hop, the crash bound and the exact crossover at 99 imply
   \(d_{n+1}<d_n\) when \(d_n\ge99\), and \(d_{n+1}<99\) when
   \(d_n<99\). Thus the tail is eventually confined to \(d<99\);
   its constant \(m\) then bounds every anchor value by \(2^{99}m\),
   contradicting divergence. The constants are explicit, and this rung does
   not consume the candidate NBT-Q rung.
3. **Run combinatorics and the ceiling.** If \(S\) hops are strict then
   \(S\le(m_0-1)/2\). There are at most \(S+1\) maximal frozen blocks.
   Backward application of \(d_n\ge E(d_{n+1})\) makes every block length
   at most \(T\), so
   \(N\le S+(S+1)T\), yielding the displayed formula. Under the strict
   \(E^4(99)\) ceiling, \(T\le3\) and the right side is \(2m_0+1\).
   The verifier's equality-boundary mutation confirms why `<`, rather than
   `<=`, is required.

## L598 (d) Strongest attack

The mathematical attack targeted candidate-rung leakage, the N1/N2 ruling,
the crossover \(98/99\), all four \(E\)-iterates, block counting, and the
physical-ceiling boundary. It did not refute the three mathematical rungs.
NBT and NBT-F are independent of NBT-Q; the statement, proof, evidence card,
ledger row, and standing paragraph consistently label NBT-Q as the candidate
rung. Frozen cancellation removes the mantissa-height freedom used by N1,
and no displayed conclusion claims the per-hop bank payment barred by N2.

The strongest artifact attacks succeeded. The pinned `anchor_stream` returns
silently at `step_cap`; at cap 100, 12,750 streams are incomplete, but the
author control prints `GREEN` with changed totals. The preserved direct probe
is `harness/l598_author_cap_probe.py`. A second preserved probe,
`harness/l598_author_coverage_probe.py`, changes only \(E(444)\) to
\(6627434400\); the author script prints that false value with zero failures
and `GREEN`. These are exhibited coverage failures, not hypothetical style
complaints. Findings were radioed as UUIDs `BBCA1BCF` and `D6690BD0`.

The structurally disjoint mathematical leg is
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/l598_bank_trio.py`.
It generates frozen solutions landing-depth first by bisecting the short
power-of-three interval, computes \(E\) via exact 133rd-root Newton descent,
and checks the NBT-Q combinatorics on abstract strict/frozen ledgers. The
author instead scans source triples or multiplicative orders, uses binary
search for \(E\), and scans actual orbits forward. Exact reruns are:

```sh
tmp/venv_36_2/bin/python harness/l598_bank_trio.py
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate drop_carry
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate drop_frozen_constant
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate wrong_e4
tmp/venv_36_2/bin/python harness/l598_bank_trio.py --mutate weaken_ceiling
```

The first exits 0; all mutations exit 1 at the named inputs above. The
standing family \(2^N-1,2^N-3,2^N-5\), \(N=50,100,500\), contributes 72
whole-anchor-hop checks and goes red at \(2^{50}-1\) under the carry
mutation. Full author reruns and all green/red outputs are under
`harness/logs/L598_*`.

## L598 (e) Dependencies

The sanctioned filing-time read,
`git show main.collatz.g1:math/lemmas.md`, was made at judged-branch commit
`50899090312dc8f9b7c58a5a8370ece59bca76c8` and is preserved in
`harness/logs/L598_L597_live_ledger_filing.txt`; the compact relevant-row
read is beside it as `L598_L597_live_ledger_filing_summary.txt`.

- L328 is load-bearing in the frozen crash. Its live row is proved,
  non-stale, and clears clause (e).
- L379 supplies THEOREM U and the positive carry. Its live row is proved,
  non-stale, and clears clause (e).
- L29(i) supplies the archimedean divergence conclusion used against the
  bounded frozen tail. Its live row is proved, non-stale, and clears
  clause (e).
- L577 supplies the anchor tiling/recurrence and the exact stream convention.
  It is load-bearing and does not clear clause (e) at filing time.
- L580 is comparative positioning only; neither the proof nor any theorem
  display consumes it. NBT-Q is internal to L598 and is not used to establish
  NBT or NBT-F.

Thus clause (e) fails independently of the two evidence defects. No
batch-internal citation is used by L598.

## L598 Verdict

**refuted-as-stated.**

The pinned NBT-Q evidence silently certifies cap-truncated censuses and cannot
go red when the exact fourth \(E\)-iterate is wrong; clause (e) independently
fails on the load-bearing L577 citation. The NBT tail exclusion, NBT-F crash,
NBT-Q block argument, exact constants and iterates, strict physical ceiling,
candidate-rung separation, and N1/N2 fence ruling survived the strongest
mathematical attacks. Neither evidence finding forces any repair to L577(C)'s
max entries or L577(D)'s hop form.

## L597 (a) Restatement

For every integer \(d\ge1\), L597 chooses the unique
\(g\in\{2,3,4\}\) with \(d+g\equiv0\pmod3\), and defines
\[
 d'=\frac{5d+2g}{3},\qquad A=d'+g=\frac{5(d+g)}3,\qquad
 s=2^g-1.
\]
Interpreting the proof's convention, \(b\) is the unique odd representative
of \(2^{-A}\pmod{3^d}\) in \([1,2\cdot3^d)\), and
\[
 a=\frac{2^A b-1}{3^d},\qquad m=sa,\qquad m'=sb.
\]
The five local bullets assert that this is a genuine anchor hop
\((m,d)\to(m',d')\) with exact gap \(g\); that
\(\gcd(m,m')=s\); that
\[
 m'2^{d'+g}=3^d m+(2^g-1);
\]
that the hop is flat, \(5d+2g-3d'=0\); that its local reset entry is
\(3d'-2g=5d\), hence unbounded; and that \(m'<m\). Consequently its two
displayed cofactor-novelty-shaped payment factors are both exactly one.

The claim then adds a substantially stronger `WHAT IT WALLS` consequence:
no finite adaptive-coset counting or equidistribution argument can force
novelty above one, and *any* exit-price bar obtained from finitely many
adaptive congruences is dead. Its scope paragraph simultaneously says that
the construction is only a local hop family, claims neither global pd nor
divergence, and cannot be naively chained.

## L597 (b) Checklist

- **"almost all" quietly upgraded to "all": not-applicable.** The
  construction is symbolic for every \(d\); it does not begin with an
  almost-everywhere result.
- **induction that presupposes termination: not-applicable.** No induction
  over an orbit or assumed stopping time occurs.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  The five local bullets are exact algebra. The wall paragraph mentions
  counting and equidistribution but supplies no probabilistic proof at all;
  its defect is the missing implication filed below.
- **circular use of a statement equivalent to Collatz: not-applicable.** No
  Collatz conclusion is assumed.
- **exceptional sets dropped from density arguments: not-applicable.** There
  is no density calculation from which an exceptional set is removed.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: not-applicable.**
  The constructed values are positive integers, and the hop is certified
  directly.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found in the five bullets.**
  Their universal quantifier is proved algebraically rather than inferred
  from the runs through \(d=300\) and \(d=400\). Those runs do not, however,
  verify the wall consequence.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  The local family consists of genuine integer anchor hops.
- **Model-class transport instead of entailment: refuting defect found.**
  Existence of one local saturated hop at each source depth is transported
  into a prohibition on every finite adaptive-congruence argument, with no
  theorem making the constructed family compatible with an arbitrary
  argument's cosets, exit conditions, history, or divergent-H1 domain. The
  cited door itself says its local/convergent witnesses do not refute the
  divergent-H1 conditional inequality.
- **Uniformity over an infinite family asserted from finitely many instances: no defect found in the construction, but it does not repair the wall.**
  The construction is uniform in \(d\) by formula. The logical problem is
  not extrapolation from \(d\le400\); even the proved infinite family lies
  in one saturated residue face and says nothing universal about disjoint
  faces.
- **Consequence sentences are claim surfaces: refuting defect found.** The
  payment-one consequence for the displayed hop follows. The subsequent
  `WHAT IT WALLS` sentence does not: for each \(D\ge2\), the finite
  congruence construction in part (d) gives a genuine \(d=1,g=2\) hop in
  the fixed source coset \(m\equiv7\pmod{24}\), landing at depth \(D\), with
  novelty exactly \(3\).
- **Sequence quantifiers carry inventory bounds in the claim text: refuting defect found.**
  “Any exit-price bar” and “finitely many adaptive congruences” quantify
  over an undefined argument class: the allowed cosets, conditioning data,
  exit domain, and transport to a global tail are not inventoried. On the
  literal quantifier, the single adaptive coset family in part (d) is a
  counterexample.
- **Reproducibility notes are claims: refuting defect found.** Fresh runs
  reproduce both committed JSON files and all local headline values.
  Nevertheless, the evidence card says the attack driver checks “every
  displayed property”; both drivers test only the five construction bullets
  and the local payment. Neither contains a predicate that can fail when
  the displayed universal wall is false.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below is spelled in full.
- **Certified-bracket functions fail loudly: not-applicable.** L597 uses no
  analytic bracket or certified enclosure.
- **A harness leg with no failing input is decoration: refuting defect found in the author wall coverage.**
  The planted author mutations damage the carry sign or cofactor, so they
  exercise only the local algebra; no author mutation attacks the wall
  inference. The verifier is non-decorative: its five mutations fail at
  named inputs, including the fixed-coset tuple
  \((D,t,m,m')=(2,3,79,15)\) when novelty \(3\) is denied and
  \(2^{50}-1\) when the hop carry is dropped.

## L597 (c) Weakest steps

1. **Slots and parity.** The three allowed \(g\)'s form a complete residue
   system modulo three, and \(5d+2g\equiv2(d+g)\equiv0\pmod3\), so \(d'\)
   and \(A\) are positive integers. The proof's interval
   \([1,2\cdot3^d)\) contains exactly one odd representative \(b\) of the
   invertible residue \(2^{-A}\pmod{3^d}\). Then \(a\) is a positive odd
   integer, as are \(m,m'\). The disjoint verifier certifies the inverse by
   Bézout coefficients rather than Python's modular-inverse primitive.
2. **Identity, exact hop, and saturation.** Substitution gives
   \[
   3^d m+s=s(3^d a+1)=s2^A b=2^{d'+g}m'.
   \]
   Starting at \(2^{d'}m'-1\), multiplying by \(2^g\), and applying the
   inverse odd move \((2y-1)/3\) exactly \(d\) times recovers
   \(2^d m-1\); every inverse numerator and parity check succeeds. Also
   \(2^A b-3^d a=1\), so \(\gcd(a,b)=1\) and
   \(\gcd(m,m')=s\). This independently discharges the exact depth, gap,
   and landing claims.
3. **Local consequences and the fatal wall leap.** The flatness and reset
   identities are
   immediate from the definition of \(d'\). Since \(g\ge2\) and
   \(2^5>3^3\), the proof's strict estimate \(2^A>8\cdot3^d\) gives
   \(a>b\), hence \(m'<m\). Saturation and this strict bank drop make the
   two stated payment factors \(s/s\) and
   \(\max(1,m'/m)\) exactly one. None of that algebra says arbitrary finite
   adaptive cosets must contain a saturated member. The construction always
   has \(s\mid m\); a congruence argument may occupy a disjoint face such as
   \(m\equiv1\pmod s\), where saturation is impossible. The exact family in
   part (d) makes this fatal obstruction non-vacuous at unbounded landing
   depth.

## L597 (d) Strongest attack

The decisive attack is an explicit fixed-coset counterfamily to the literal
wall sentence. Fix \(D\ge2\). Because \(9\) is invertible modulo \(2^D\),
choose \(t\) satisfying
\[
  9t+3\equiv2^{D-1}\pmod{2^D},
\]
and put \(d=1\), \(m=24t+7\), \(x=2m-1\). Then
\[
 T(x)=3m-1=72t+20=4(18t+5).
\]
The parenthesized factor is odd, so the gap is exactly \(g=2\). After those
two halvings the landing is \(18t+5\), and
\[
 v_2((18t+5)+1)=1+v_2(9t+3)=D.
\]
Writing \(m'=(18t+6)/2^D\) therefore gives a genuine anchor hop landing at
depth \(D\), with
\[
 m'2^{D+2}=3m+3.
\]
Any common divisor of \(m\) and \(m'\) divides \(3\), while
\(m=24t+7\equiv1\pmod3\). Hence
\[
 \gcd(m,m')=1,\qquad
 \frac{2^2-1}{\gcd(m,m')}=3>1.
\]
Moreover \(m'=(18t+6)/2^D<m\), so its bank factor is one and its full
displayed payment is three. Its local reset entry \(3D-4\) is unbounded.
This uses the single fixed source coset \(m\equiv7\pmod{24}\) and one finite,
explicitly displayed adaptive landing-depth coset for each \(D\). At \(D=2\)
it gives \((t,m,m')=(3,79,15)\). Thus the statement that no finite
adaptive-congruence argument can force novelty above one is false on its
literal quantifiers. If “adaptive cosets” was intended to denote a narrower
class, that class and the required compatibility/transport theorem are
absent from both statement and proof.

This does not attack the useful, narrower fact that the saturated family
rules out a pointwise payment lower bound depending only on local reset size
over *all* local hops. It attacks the stronger class-wide sentence actually
included in the claim. The door record confirms the distinction:
`.fractal/main.collatz.g1.verify_mint_wave_a/tmp/pin_36_3/math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index.md:442`
says the local/convergent witnesses do not refute the divergent-H1
conditional inequality and only purport to refute a proposed derivation.
The assertion that every finite-congruence proof transports to the finite
proxy is an additional premise, not one of L597's five bullets.

The structurally disjoint executable leg is
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/l597_flat_family.py`.
It uses extended Euclid plus backward odd-run reconstruction, whereas both
author drivers use modular inversion plus forward shortcut replay. It checks
all saturated rows \(d=1,\ldots,500\), all fixed-coset rows
\(D=2,\ldots,500\), and one whole anchor hop from each
\(2^N-1,2^N-3,2^N-5\), \(N=50,100,500\). Exact reruns are:

```sh
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 --mutate wrong_residue
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 --mutate skip_parity
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 --mutate cofactor_plus_two
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 --mutate drop_carry
tmp/venv_36_2/bin/python harness/l597_flat_family.py --d-max 500 --coset-D-max 500 --boundary-N 50 100 500 --mutate deny_coset_force
```

The first exits 0; all mutations exit 1 at the named inputs documented in
`harness/README.md`. Fresh author reruns and every verifier output are under
`harness/logs/L597_*`. The finding was radioed immediately as UUID
`BA2EF324`; a notation-only correction restoring the target-mantissa prime
marks in that radio is UUID `27CE944A`.

## L597 (e) Dependencies

The sanctioned filing-time read,
`git show main.collatz.g1:math/lemmas.md`, was made at judged-branch commit
`50899090312dc8f9b7c58a5a8370ece59bca76c8` and is preserved in
`harness/logs/L598_L597_live_ledger_filing.txt`; the compact relevant-row
read is beside it as `L598_L597_live_ledger_filing_summary.txt`.

- L379 supplies the anchor convention and THEOREM U. Its live row is proved,
  non-stale, and clears clause (e); L597 additionally verifies the needed
  identity directly.
- L428 is listed in `depends_on` and the significance paragraph says its
  cofactor-law machinery is consumed. Its live row is open, so on that
  declared-dependency reading clause (e) fails. On the narrower mathematical
  reading, L428 is redundant rather than load-bearing: L597 proves the
  stronger equality \(\gcd(m,m')=2^g-1\) directly from Bézout's identity.
- No cited row supplies the missing transport from one saturated local hop
  at each \(d\) to the universal finite-coset wall. The door's separate
  finite-proxy data cannot silently become such a theorem inside L597.

No batch-internal citation is used by L597.

## L597 Verdict

**refuted-as-stated.**

The five local construction bullets, both payment-one factors,
unbounded-reset identity, strict bank drop, and loud local/no-chaining scope
survived independent exact re-derivation. The full statement nevertheless
contains a false universal wall consequence: the explicit
\(d=1,g=2,m\equiv7\pmod{24}\) adaptive-coset family forces novelty \(3\) at
unbounded landing depth. The author evidence cannot detect this failure, and
the declared L428 dependency independently fails clause (e) if treated as
substantive. No finding forces any repair to L577(C)'s max entries or
L577(D)'s hop form.

## Batch ordering

The binding order is L591, then L592, then the mutually independent rows
L593, L598, and L597. L591 is adjudicated before L592 because L592's
\(u\ne1\) face cites L591 C1 batch-internally. Under the commissioned
batch rule, that citation does **not** clear clause (e), because L591's
preceding verdict is `refuted-as-stated`; under the separately recorded
localized-interface reading, C1 itself survived the L591 audit, but L592
still fails clause (e) on other dependencies. L593, L598, and L597 use no
batch-internal citation and were adjudicated after L592 in the stated order.

The docket is fully discharged, with verdicts:

- L591 — **refuted-as-stated**;
- L592 — **refuted-as-stated**;
- L593 — **refuted-as-stated**;
- L598 — **refuted-as-stated**;
- L597 — **refuted-as-stated**.

No row was silently dropped, and no finding triggered the L577(C)/(D)
tripwire.

***
